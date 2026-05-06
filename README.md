# Data Ingestion Service

## Overview

This is a simple FastAPI service used to receive sensor readings and store them in a database.

The service act as entry point for multiple sensors sending environmental data.

---

## Endpoint

### POST /ingest

This endpoint is used to send sensor data.

### Request body example:

```json
{
  "sensor_id": "sensor_001",
  "timestamp": "2026-05-05T10:00:00Z",
  "reading": 25.5
}
```

### Fields:

* sensor_id: string (sensor name or id)
* timestamp: ISO 8601 datetime
* reading: float value (must be > 0)

---

## Storage

I used SQLite database for simplicity.

Data stored in two tables:

### sensors

* id
* name
* location (optional)

### sensor_readings

* id
* sensor_id (foreign key)
* timestamp
* reading

Each reading is linked to a sensor using foreign key.

Also I added unique constraint on:
(sensor_id, timestamp)

to prevent duplicate readings.

---

## How to run locally

### 1. install dependencies

```bash
pip install -r requirements.txt
```

### 2. run the server

```bash
uvicorn app.main:app --reload
```

### 3. open docs

Go to:
http://127.0.0.1:8000/docs

---

## System Design (Scaling)

If we want to scale from 10 sensors to 10000 sensors sending data every second, I will change few things:

* replace SQLite with PostgreSQL or time-series database
* use message queue like Kafka or RabbitMQ between API and database
* add batching instead of writing every request directly
* run multiple API instances behind load balancer
* make API async to handle more concurrent requests

This will help handle high traffic and improve performance.

---

## Reliability

* used database transactions with commit and rollback
* handled duplicate data using unique constraint
* added error handling in API layer
* logging for unexpected errors

---

## Assumptions

* sensor_id coming from request is trusted
* sensors can be created automatically if not exist
* no authentication needed for this task
* each sensor send independent readings

---

## Notes

This is a simple implementation for the task.
In real production system, more improvements can be added like authentication, monitoring, and better database optimization.
