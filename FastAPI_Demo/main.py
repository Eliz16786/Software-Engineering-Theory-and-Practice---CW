from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
import uuid

app = FastAPI()

#Creates the uploads folder if it doesn't already exist#
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

#allow PDFs and DOCX documents, with a maximum size of 10 MB#
ALLOWED_EXTENSIONS = {".pdf", ".docx"}
MAX_FILE_SIZE = 10 * 1024 * 1024


@app.get("/")
def hello_world():
    return {"message": "Hello World!"}


@app.post("/documents/upload")
def upload_document(file: UploadFile = File(...)):

    extension = Path(file.filename or "").suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type"
        )
    
    #Generates a unique identifier#
    document_id = str(uuid.uuid4())
    filename = document_id + extension
    
    destination = UPLOAD_DIR / filename

    file_size = 0

    #Opens a file in binary write mode#
    with destination.open("wb") as buffer:

        while chunk := file.file.read(1024 * 1024):

            file_size += len(chunk)

            if file_size > MAX_FILE_SIZE:
                destination.unlink(missing_ok=True)

                raise HTTPException(
                    status_code=413,
                    detail="File exceeds maximum size"
                )

            buffer.write(chunk)

    #Returns information about the uploaded document#
    return {
        "document_id": document_id,
        "filename": file.filename,
        "status": "uploaded"
    }

#The {document_id} is a path parameter#
@app.get("/documents/{document_id}")
def download_document(document_id: str):

    try:
        document_id = str(uuid.UUID(document_id))
    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    #Searches the uploads folder for a file matching that UUID#
    matching_files = list(UPLOAD_DIR.glob(document_id + ".*"))

    if not matching_files:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    #FastAPI returns the file as an HTTP response#
    return FileResponse(
        path=matching_files[0],
        filename="downloaded_document" + matching_files[0].suffix,
        media_type="application/octet-stream",
        content_disposition_type="attachment"
    )