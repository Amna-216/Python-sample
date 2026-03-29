# Migrations

This folder contains Alembic migration scripts for the database schema. Use Alembic to generate and apply migrations.

## Usage

- To create a new migration:
  ```sh
  alembic revision --autogenerate -m "Migration message"
  ```
- To apply migrations:
  ```sh
  alembic upgrade head
  ```
