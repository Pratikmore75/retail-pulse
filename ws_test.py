import asyncio
import websockets

async def test_websocket():
    uri = "ws://127.0.0.1:8000/ws/orders"

    async with websockets.connect(uri) as websocket:
        print("Connected! Waiting for new orders...")

        while True:
            message = await websocket.recv()
            print("Real-time update:", message)

asyncio.run(test_websocket())