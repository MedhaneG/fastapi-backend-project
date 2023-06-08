"""File upload utilities."""
import os
import uuid
from pathlib import Path
from typing import Optional
from fastapi import UploadFile, HTTPException

UPLOAD_DIR = Path("uploads")
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".pdf"}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB


async def save_upload(file: UploadFile, subfolder: str = "") -> str:
    """Save uploaded file and return path."""
    # Validate extension
    ext = Path(file.filename or "").suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(400, f"File type {ext} not allowed")

    # Validate size
    content = await file.read()
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(400, "File too large (max 5MB)")

    # Generate unique filename
    filename = f"{uuid.uuid4().hex}{ext}"
    upload_path = UPLOAD_DIR / subfolder
    upload_path.mkdir(parents=True, exist_ok=True)
    filepath = upload_path / filename

    with open(filepath, "wb") as f:
        f.write(content)

    return str(filepath)


async def delete_upload(filepath: str) -> bool:
    """Delete an uploaded file."""
    path = Path(filepath)
    if path.exists() and str(path).startswith(str(UPLOAD_DIR)):
        path.unlink()
        return True
    return False
