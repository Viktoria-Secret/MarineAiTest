# MarineAI

MarineAI is a web-based system designed to help maritime professionals quickly access information from vessel-specific manuals. It provides a chat interface for querying manuals, analyzing images of malfunctions, and searching the web for additional information.

This repository contains the source code for the MarineAI project, including a Next.js frontend and a FastAPI backend.

## Project Structure

- `frontend/`: Contains the Next.js web application.
- `backend/`: Contains the FastAPI backend API.
- `docs/`: Contains the project's Product Requirements Document (PRD) and Architecture Decision Records (ADR).
- `docker-compose.yml`: Defines the services for local development.

## Getting Started

### Prerequisites

- Docker
- Docker Compose

### Running the Application

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd marine-ai
   ```

2. **Start the services using Docker Compose:**
   ```bash
   docker-compose up -d --build
   ```

   This command will build the Docker images for the backend and start all the necessary services:
   - **`backend`**: The FastAPI application, available at `http://localhost:8000`.
   - **`db`**: The PostgreSQL database, available on port `5432`.
   - **`storage`**: The MinIO S3-compatible storage, with its web interface available at `http://localhost:9001`.

3. **Access the application:**
   - The **frontend** application (once developed) will be served on a port (e.g., 3000) and will communicate with the backend.
   - The **backend** API is accessible at `http://localhost:8000`.
   - The **MinIO** console is at `http://localhost:9001` (login with `minioadmin`/`minioadmin`).

### Environment Variables

The `docker-compose.yml` file sets the following environment variables for the `backend` service:

- `DATABASE_URL`: `postgresql://user:password@db:5432/marineaidb`
- `S3_ENDPOINT_URL`: `http://storage:9000`
- `S3_ACCESS_KEY_ID`: `minioadmin`
- `S3_SECRET_ACCESS_KEY`: `minioadmin`
- `S3_BUCKET_NAME`: `manuals`

These can be modified in the `docker-compose.yml` file if needed.

## Development

To develop the application, you can run the services with Docker Compose and edit the files in the `frontend` and `backend` directories. The volumes in `docker-compose.yml` ensure that your local changes are reflected in the running containers.
