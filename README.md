# \# RetailPulse

# \### Real-Time Retail Order Processing \& Analytics

# 

# RetailPulse is a retail order processing and analytics application built to explore real-time data handling using Python.

# 

# The application accepts customer orders through REST APIs, stores transaction records in PostgreSQL, and broadcasts newly created orders to connected clients using WebSockets.

# 

# A separate analytics module queries the stored order data and generates sales summaries and daily performance reports.

# 

# \## Project Overview

# 

# The application follows a simple data flow:

# 

# 1\. An order is submitted through the FastAPI application.

# 2\. The order is validated and stored in PostgreSQL.

# 3\. A real-time event is broadcast through WebSockets.

# 4\. The analytics module queries transaction data.

# 5\. Sales metrics are calculated and displayed.

# 

# \## Technology Stack

# 

# | Technology | Purpose |

# |---|---|

# | Python | Application development |

# | FastAPI | REST API development |

# | PostgreSQL | Transaction database |

# | SQLAlchemy | Database interaction |

# | pg8000 | PostgreSQL connectivity |

# | WebSockets | Real-time event communication |

# | SQL | Sales analysis |

# 

# \## Implemented Features

# 

# \- Create retail orders through REST APIs

# \- Retrieve stored orders

# \- Persist transactions in PostgreSQL

# \- Broadcast new order events through WebSockets

# \- Calculate total order count

# \- Calculate total sales revenue

# \- Calculate total quantity sold

# \- Generate daily sales summaries

# 

# \## Project Structure

# 

# ```text

# RetailPulse/

# │

# ├── app/

# │   ├── main.py

# │   └── database.py

# │

# ├── analytics/

# │   ├── reports/

# │   └── sales\_analysis.py

# │

# ├── ws\_test.py

# ├── README.md

# └── .gitignore

# ```

# 

# \## Database Design

# 

# The application currently uses an `orders` table.

# 

# Main fields include:

# 

# \- id

# \- order\_id

# \- customer\_id

# \- product\_id

# \- quantity

# \- price

# \- total\_amount

# \- status

# \- created\_at

# 

# \## API Endpoints

# 

# | Method | Endpoint | Description |

# |---|---|---|

# | GET | `/` | Application welcome endpoint |

# | GET | `/health` | Health check |

# | POST | `/orders` | Create a new order |

# | GET | `/orders` | Retrieve orders |

# | WebSocket | `/ws/orders` | Receive real-time order events |

# 

# Interactive API documentation is available at:

# 

# `http://127.0.0.1:8000/docs`

# 

# \## Sales Analytics

# 

# The analytics module connects directly to PostgreSQL and calculates:

# 

# \- Total orders

# \- Total revenue

# \- Total quantity sold

# \- Revenue by day

# \- Daily order count

# \- Daily quantity sold

# 

# Example output from the development database:

# 

# ```text

# ===== RETAIL SALES ANALYTICS =====

# Total Orders: 2

# Total Revenue: 3001.0

# Total Quantity Sold: 3

# 

# ===== DAILY SALES REPORT =====

# Date: 2026-12-05

# Orders: 2

# Revenue: 3001.0

# Quantity: 3

# ```

# 

# \## Run Locally

# 

# \### 1. Clone the repository

# 

# ```bash

# git clone https://github.com/Pratikmore75/retail-pulse.git

# cd retail-pulse

# ```

# 

# \### 2. Create a virtual environment

# 

# ```bash

# python -m venv venv

# ```

# 

# \### 3. Activate the environment

# 

# Windows PowerShell:

# 

# ```powershell

# .\\venv\\Scripts\\Activate.ps1

# ```

# 

# \### 4. Install dependencies

# 

# Install the required packages:

# 

# ```bash

# pip install fastapi uvicorn sqlalchemy pg8000 python-dotenv websockets

# ```

# 

# \### 5. Configure the database

# 

# Create a PostgreSQL database named `retail\_db`.

# 

# Configure your local `.env` file with your PostgreSQL password:

# 

# ```text

# DB\_PASSWORD=your\_local\_database\_password

# ```

# 

# Do not commit `.env` to GitHub.

# 

# \### 6. Start the application

# 

# ```bash

# python -m uvicorn app.main:app --reload

# ```

# 

# \### 7. Run sales analytics

# 

# In another terminal:

# 

# ```bash

# python analytics/sales\_analysis.py

# ```

# 

# \## Planned Improvements

# 

# \- Apache Kafka for event streaming

# \- ETL pipeline for data transformation

# \- Data warehouse with fact and dimension tables

# \- Power BI sales dashboard

# \- Docker-based deployment

# \- Cloud deployment

# 

# \## Author

# 

# \*\*Pratik More\*\*

# 

# GitHub: \[Pratikmore75](https://github.com/Pratikmore75)

# 

# \---

# 

# \*RetailPulse is a hands-on engineering project. Features listed under Planned Improvements are not yet implemented.\*

