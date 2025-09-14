# SSO-Enabled File Explorer

## Overview
A full-stack file explorer with Single Sign-On (SSO) login via Google, folder/file management, and S3-compatible storage (MinIO). Fully Dockerized for easy setup.

## Features
- Google SSO login
- Upload, view, delete files (txt, pdf, docx, ppt, images)
- Folder tree navigation
- Storage in S3-compatible backend (MinIO)
- REST API with Swagger documentation
- Docker Compose deployment

## Tech Stack
- **Frontend:** Next.js
- **Backend:** FastAPI
- **Storage:** MinIO (S3-compatible)
- **Authentication:** NextAuth.js (Google SSO)
- **Containerization:** Docker & Docker Compose

---

## Setup Instructions

### Prerequisites
- Docker & Docker Compose installed
- Python 3.10+ (optional if running outside Docker)
- Node.js 18+

### Environment Variables

**frontend/.env**

NEXTAUTH_URL=http://localhost:3000
GOOGLE_CLIENT_ID=<your-google-client-id>
GOOGLE_CLIENT_SECRET=<your-google-client-secret>
NEXTAUTH_SECRET=<random-secret>

**backend/.env**

MINIO_ENDPOINT=http://minio:9000
MINIO_ACCESS_KEY=admin
MINIO_SECRET_KEY=password123
BUCKET_NAME=user-files

### Running the Application

#### From project root
docker-compose up --build
Frontend: http://localhost:3000

Backend API: http://localhost:8000

MinIO Console: http://localhost:9001
(Username: admin, Password: password123)

### API Documentation

Swagger UI: http://localhost:8000/docs
Redoc: http://localhost:8000/redoc

### Usage

Open http://localhost:3000
Login using Google SSO
Upload or delete files, browse folders
Optional: Use AI summarization button to generate summaries for files (if implemented)


### Docker Notes

Backend: Exposes port 8000
Frontend: Exposes port 3000
MinIO: Exposes ports 9000 (API) & 9001 (Console)
No credentials are hardcoded; all configs use environment variables