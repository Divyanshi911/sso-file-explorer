# AI Design Document

## 1. Problem Statement
The project is an **SSO-enabled File Explorer** that allows users to securely upload, manage, and retrieve files.  
It also provides **AI-powered text summarization** so users can quickly understand the content of uploaded documents.  
The challenge is to integrate AI features seamlessly without compromising authentication, scalability, or user experience.

---

## 2. AI Use Cases
- **Text Summarization**
  - Generate concise summaries from uploaded files.
  - Helps users save time by avoiding full document reads.
- **Future Extensions**
  - Semantic search across files.
  - Automatic tagging and categorization of documents.
  - Document similarity detection.

---

## 3. Model Selection
- **Model Used:** `facebook/bart-large-cnn` (via Hugging Face Transformers).  
- **Why This Model?**
  - Pretrained for summarization tasks.
  - Strong balance between accuracy and performance.
  - Easy integration with PyTorch and FastAPI.

---

## 4. Data Flow
1. User uploads file → stored in AWS S3.
2. User requests summarization → backend fetches file content.
3. AI model pipeline (Hugging Face + Torch) generates summary.
4. Backend returns summary to frontend via API.

---

## 5. Architecture
- **Frontend:** Next.js with NextAuth (Google SSO).
- **Backend:** FastAPI (Python).
- **Storage:** AWS S3.
- **AI Inference:** Hugging Face `transformers` + PyTorch.
- **Deployment:** Dockerized microservices (`frontend`, `backend`).

---

## 6. Constraints & Considerations
- **Performance:** Large models like BART increase build size and inference time.
- **Resource Usage:** Running on CPU is slower but cost-effective.
- **Scalability:** Possible to switch to smaller models like `distilbart-cnn-12-6` or run AI in a separate service.
- **Fallback:** If summarization is disabled (due to build constraints), the core SSO File Explorer remains functional.

---

## 7. Future Improvements
- Serve AI in a **dedicated microservice**.
- Optimize with `onnxruntime` or `distilbart` for faster inference.
- Add **semantic search** with embeddings + FAISS/Pinecone.
- Implement caching for repeated summarization requests.
