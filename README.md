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
