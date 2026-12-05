# RetailPulse
**Real-Time Retail Order Processing & Analytics**

RetailPulse is a Python-based retail application built to process customer orders, store transactions and monitor sales activity in real time.

## Overview

The application uses FastAPI to receive orders, PostgreSQL to store transaction records and WebSockets to broadcast new order events. A separate Python module generates sales summaries from the stored data.

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- pg8000
- WebSockets
- SQL

## Features

- Create and retrieve orders through REST APIs
- Store transactions in PostgreSQL
- Broadcast new orders through WebSockets
- Calculate total orders and revenue
- Generate daily sales reports

## Architecture

```text
Client
  |
  v
FastAPI REST API
  |
  v
PostgreSQL Database
  |
  +------> WebSocket Notifications
  |
  +------> Python Analytics
                  |
                  v
             Sales Reports
```

## Project Structure

```text
RetailPulse/
├── app/
│   ├── main.py
│   └── database.py
├── analytics/
│   ├── reports/
│   └── sales_analysis.py
├── ws_test.py
├── requirements.txt
├── README.md
└── .gitignore
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/health` | Health check |
| POST | `/orders` | Create order |
| GET | `/orders` | Retrieve orders |
| WebSocket | `/ws/orders` | Live order events |

## Sample Analytics

```text
Total Orders: 2
Total Revenue: 3001.0
Total Quantity Sold: 3
```

## Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/Pratikmore75/retail-pulse.git
cd retail-pulse
```

**2. Create and activate a virtual environment**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure PostgreSQL**

Create a database named `retail_db` and configure your `.env` file:

```text
DB_PASSWORD=your_local_database_password
```

**5. Start the application**

```bash
python -m uvicorn app.main:app --reload
```

API documentation: http://127.0.0.1:8000/docs

**6. Run analytics**

```bash
python analytics/sales_analysis.py
```

## Future Improvements

- Apache Kafka integration
- ETL pipeline development
- Data warehouse implementation
- Power BI dashboard
- Docker deployment

## Author

**Pratik More**

GitHub: https://github.com/Pratikmore75

