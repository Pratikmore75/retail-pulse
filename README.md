\# Real-Time Retail Sales Analytics Platform



A real-time retail order management and sales analytics project built using Python, FastAPI, PostgreSQL, SQLAlchemy, and WebSockets.



\## Project Overview



This project captures retail orders through REST APIs, stores them in PostgreSQL, broadcasts new orders through WebSockets, and generates sales analytics using SQL.



\## Technologies Used



\- Python

\- FastAPI

\- PostgreSQL

\- SQLAlchemy

\- pg8000

\- WebSockets

\- SQL

\- PowerShell



\## Features



\- Create retail orders using REST APIs

\- Store orders in PostgreSQL

\- Retrieve all orders

\- Broadcast new orders in real time using WebSockets

\- Calculate total orders, revenue, and quantity sold

\- Generate daily sales reports



\## Project Structure



```text

realtime-retail-backend/

│

├── app/

│   ├── main.py

│   └── database.py

│

├── analytics/

│   ├── reports/

│   └── sales\_analysis.py

│

├── venv/

├── .env

├── .gitignore

├── README.md

└── ws\_test.py

```



\## How to Run



\### 1. Activate the virtual environment



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### 2. Start the FastAPI server



```powershell

python -m uvicorn app.main:app --reload

```



\### 3. Open API documentation



http://127.0.0.1:8000/docs



\### 4. Run sales analytics



```powershell

python analytics\\sales\_analysis.py

```



\## Analytics



The analytics module calculates:



\- Total orders

\- Total revenue

\- Total quantity sold

\- Daily revenue

\- Daily order count

\- Daily quantity sold



\## Database



PostgreSQL database: `retail\_db`



Main table: `orders`



\## Future Enhancements



\- Apache Kafka integration

\- Redis caching

\- Docker containerization

\- Advanced sales dashboards

\- Automated data pipelines

\- Cloud deployment



\## Author



Pratik More



\## Project Status



Core backend, PostgreSQL integration, WebSocket notifications, and initial sales analytics implemented.



