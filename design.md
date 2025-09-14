**Purpose:** Architecture, folder structure, API spec.

**Structure:**

# Architecture & Design

## Overview
N-tier architecture with:
1. **Frontend**: Next.js handles UI and authentication.
2. **Backend**: FastAPI REST API for file operations.
3. **Storage**: MinIO for S3-compatible object storage.

## Folder Structure
project/
├─ backend/
│ ├─ main.py
│ ├─ routes/
│ │ ├─ files.py
│ │ └─ auth.py
│ ├─ services/
│ │ └─ minio_client.py
│ └─ Dockerfile
├─ frontend/
│ ├─ app/
│ │ └─ page.js
│ ├─ layout.js
│ └─ Dockerfile
├─ docker-compose.yml
├─ README.md
├─ design.md
└─ ai_usage.md


## Backend API Specification

### 1. **GET /files/**

- **Description:** List all files as a folder tree
- **Auth:** Required (SSO session)
- **Response:**

{
  "files": {
    "folder1": { "file.txt": {} },
    "folder2": {}
  }
}

###  2. **POST /files/upload**

- **Description:** Upload a file
-**Body**: FormData file
-**Query**: folder (optional)
-**Authentication**: Required
-**Response**:

{ "message": "filename uploaded successfully" }


### 3. **GET /files/{file_name}**

-**Description**: Download file
-**Authentication**: Required
-**Response**: File stream

### 4. **DELETE /files/{file_name}**

-**Description**: Delete file
-**Authentication**: Required
-**Response**:

{ "message": "filename deleted successfully" }


### 5. **(Optional) POST /files/summarize**

-**Description**: AI summarization of file content
-**Body**: JSON { "file_name": "example.txt" }
-**Response**:

{ "file": "example.txt", "summary": "..." }


### Dockerized Deployment

**Frontend**: http://localhost:3000
**Backend**: http://localhost:8000
**MinIO Console**: http://localhost:9001
**Single command**: docker-compose up --build