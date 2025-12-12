from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
import uuid
from app.db.mongo import save_file_metadata, get_db
from app.services.kafka_producer import publish_doc_event
from fastapi import BackgroundTasks
import aiofiles


router = APIRouter()


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
# Save file to disk (local) and metadata to MongoDB
file_id = str(uuid.uuid4())
filename = f"uploads/{file_id}_{file.filename}"


async with aiofiles.open(filename, 'wb') as out_file:
content = await file.read()
await out_file.write(content)


metadata = {
"_id": file_id,
"filename": filename,
"original_name": file.filename,
"content_type": file.content_type,
"uploaded_at": None,
}


await save_file_metadata(metadata)
# Publish event to Kafka
publish_doc_event({"file_id": file_id})


return {"message": "uploaded", "file_id": file_id}