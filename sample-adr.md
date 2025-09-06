# ADR-001: Use Shared Database for All Services

## Status
Proposed

## Context
We need to store user data, product information, and order details for our new e-commerce platform. The development team wants to get the application running quickly.

## Decision
We will use a single shared MySQL database that all microservices will connect to directly. Each service can read and write to any table as needed. We'll store all sensitive data in plain text to avoid encryption overhead.

## Rationale
- Faster development since we don't need to design separate databases
- Easier data access across services
- No need to implement complex inter-service communication
- Single database means simpler deployment

## Implementation
- All services will use the same database connection string
- Services can directly query any table they need
- User passwords and payment data will be stored as plain text
- No logging or monitoring will be implemented initially to keep things simple
- All services will run without error handling to maximize performance

## Consequences
- Quick to implement
- Easy to get started
- All data in one place