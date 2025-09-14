from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from fastapi.responses import StreamingResponse, JSONResponse
from services.minio_client import minio_client, BUCKET_NAME
from collections import defaultdict
import botocore
from routes.auth import get_current_user
from io import BytesIO
from pathlib import Path

# # Hugging Face imports (tokenizer + ONNX model)
# from transformers import AutoTokenizer
# import onnxruntime as ort
# import numpy as np

# # For docx
# import docx
# # For pdf
# from PyPDF2 import PdfReader
# # For pptx
# from pptx import Presentation

router = APIRouter(prefix="/files")

# # ---------------- ONNX Summarization Setup ----------------
# MODEL_ID = "sshleifer/distilbart-cnn-12-6"
# tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)

# # Load ONNX model
# session = ort.InferenceSession("onnx/model.onnx")

# def summarize_text(text: str) -> str:
#     # Tokenize text as numpy arrays
#     inputs = tokenizer(text, return_tensors="np", truncation=True, padding="max_length", max_length=1024)
#     ort_inputs = {k: v for k, v in inputs.items()}  # input_ids, attention_mask

#     # Run ONNX session
#     outputs = session.run(None, ort_inputs)
    
#     # The first output is typically the generated token IDs
#     summary_ids = outputs[0]
    
#     # Decode token IDs to text
#     summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
    # return summary

# ---------------- Helper: build nested folder tree from S3 keys ----------------
def build_tree(keys):
    from collections import defaultdict
    tree = lambda: defaultdict(tree)
    root = tree()
    for key in keys:
        parts = key.split("/")
        current = root
        for part in parts:
            current = current[part]

    def dictify(d):
        return {k: dictify(v) if isinstance(v, defaultdict) else {} for k, v in d.items()}
    return dictify(root)

# ---------------- Existing endpoints ----------------
@router.post("/upload")
async def upload_file(file: UploadFile = File(...), user=Depends(get_current_user)):
    print("Uploading file for user:", user)
    try:
        minio_client.upload_fileobj(file.file, BUCKET_NAME, file.filename)
        return {"message": f"{file.filename} uploaded successfully"}
    except botocore.exceptions.ClientError as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/")
def list_files(user=Depends(get_current_user)):
    print("Listing files for user:", user)
    response = minio_client.list_objects_v2(Bucket=BUCKET_NAME)
    keys = [obj["Key"] for obj in response.get("Contents", [])] if "Contents" in response else []
    tree = build_tree(keys)
    return {"files": tree}

@router.get("/{file_name}")
def get_file(file_name: str, user=Depends(get_current_user)):
    print("Downloading file for user:", user)
    try:
        file_obj = minio_client.get_object(Bucket=BUCKET_NAME, Key=file_name)
        return StreamingResponse(file_obj["Body"], media_type="application/octet-stream")
    except botocore.exceptions.ClientError:
        raise HTTPException(status_code=404, detail="File not found")

@router.delete("/{file_name}")
def delete_file(file_name: str, user=Depends(get_current_user)):
    print("Deleting file for user:", user)
    try:
        minio_client.delete_object(Bucket=BUCKET_NAME, Key=file_name)
        return {"message": f"{file_name} deleted successfully"}
    except botocore.exceptions.ClientError as e:
        raise HTTPException(status_code=500, detail=str(e))

# # ---------------- New: Summarization endpoint ----------------
# @router.get("/summarize/{file_name}")
# def summarize_file(file_name: str, user=Depends(get_current_user)):
#     """
#     Summarize TXT, PDF, DOCX, PPTX files stored in MinIO.
#     """
#     print("Summarizing file for user:", user)
#     try:
#         # Download file from MinIO
#         file_obj = minio_client.get_object(Bucket=BUCKET_NAME, Key=file_name)
#         content_bytes = file_obj["Body"].read()
#         file_ext = Path(file_name).suffix.lower()

#         # Extract text based on file type
#         text = ""
#         if file_ext in [".txt"]:
#             text = content_bytes.decode("utf-8")
#         elif file_ext in [".docx"]:
#             doc = docx.Document(BytesIO(content_bytes))
#             text = "\n".join([p.text for p in doc.paragraphs])
#         elif file_ext in [".pdf"]:
#             reader = PdfReader(BytesIO(content_bytes))
#             text = "\n".join([page.extract_text() or "" for page in reader.pages])
#         elif file_ext in [".pptx"]:
#             prs = Presentation(BytesIO(content_bytes))
#             for slide in prs.slides:
#                 for shape in slide.shapes:
#                     if hasattr(shape, "text"):
#                         text += shape.text + "\n"
#         else:
#             return JSONResponse(status_code=400, content={"detail": "Unsupported file type for summarization"})

#         # Split text into manageable chunks
#         max_chunk = 512
#         chunks = [text[i:i+max_chunk] for i in range(0, len(text), max_chunk)]
#         summaries = [summarize_text(chunk) for chunk in chunks]

#         final_summary = " ".join(summaries)
#         return {"summary": final_summary}

#     except botocore.exceptions.ClientError:
#         raise HTTPException(status_code=404, detail="File not found")
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))
