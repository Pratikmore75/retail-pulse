# RetailPulse
### Real-Time Retail Order Processing & Analytics

RetailPulse is a backend project I built to explore how retail order data can be captured, stored and monitored in real time.

The application uses FastAPI to receive orders, PostgreSQL to persist transaction data, and WebSockets to notify connected clients when a new order is created.

It also includes a Python-based analytics module that queries the stored transactions and generates basic sales summaries.

**What currently works**
- Create and retrieve retail orders through REST APIs
- Store order transactions in PostgreSQL
- Broadcast new order events through WebSockets
- Calculate total revenue, order count and quantity sold
- Generate daily sales summaries

**Technology:** Python, FastAPI, PostgreSQL, SQLAlchemy, pg8000, WebSockets and SQL.
