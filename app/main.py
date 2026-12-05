
from fastapi import FastAPI, Depends, WebSocket, WebSocketDisconnect
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from datetime import datetime, timezone
from uuid import uuid4

from app.database import SessionLocal, OrderDB

app = FastAPI(
    title="Real-Time Retail Backend",
    description="Real-time retail order processing system",
    version="1.0.0"
)


# WebSocket connection manager
class ConnectionManager:

    def __init__(self):
        self.active_connections = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        print("New WebSocket client connected!")

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        print("WebSocket client disconnected!")

    async def broadcast(self, message: dict):
        for connection in self.active_connections.copy():
            try:
                await connection.send_json(message)
            except Exception:
                self.disconnect(connection)


manager = ConnectionManager()


# Database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Order request model
class Order(BaseModel):
    customer_id: int
    product_id: int
    quantity: int = Field(gt=0)
    price: float = Field(gt=0)


@app.get("/")
def home():
    return {
        "message": "Retail Backend is running!",
        "status": "success"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "retail-backend"
    }


# WebSocket endpoint
@app.websocket("/ws/orders")
async def order_websocket(websocket: WebSocket):

    await manager.connect(websocket)

    try:
        while True:
            message = await websocket.receive_text()
            await websocket.send_json({
                "message": "Connected to retail order stream",
                "received": message
            })

    except WebSocketDisconnect:
        manager.disconnect(websocket)


# Create order and save in PostgreSQL
@app.post("/orders", status_code=201)
async def create_order(order: Order, db: Session = Depends(get_db)):

    total_amount = order.quantity * order.price

    new_order = OrderDB(
        order_id=str(uuid4()),
        customer_id=order.customer_id,
        product_id=order.product_id,
        quantity=order.quantity,
        price=order.price,
        total_amount=total_amount,
        status="Order Created",
        created_at=datetime.now(timezone.utc)
    )

    try:
        db.add(new_order)
        db.commit()
        db.refresh(new_order)

        response = {
            "order_id": new_order.order_id,
            "customer_id": new_order.customer_id,
            "product_id": new_order.product_id,
            "quantity": new_order.quantity,
            "price": new_order.price,
            "total_amount": new_order.total_amount,
            "status": new_order.status,
            "created_at": new_order.created_at.isoformat()
        }

        # Send real-time notification
        await manager.broadcast({
            "event": "new_order",
            "data": response
        })

        return response

    except Exception:
        db.rollback()
        raise


# Retrieve all orders
@app.get("/orders")
def get_orders(db: Session = Depends(get_db)):

    orders = db.query(OrderDB).order_by(
        OrderDB.id.desc()
    ).all()

    return orders
