# Step 1a -> Setting up fastAPI endpoint just accepts the audio file and stores the files inside uploads folder
# FastApi is just express for Python used for making rest apis
from fastapi import FastAPI,File,UploadFile
from fastapi.responses import FileResponse
import os
from datetime import datetime



# Intialise fastapi app
app=FastAPI(title="Karaoke Maker Microservice")


# Ensure folders exist
UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "output"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


@app.post("/uploads/")
async def upload_song(file:UploadFile=File(...)):
    # It is just an endpoint to upload a file simple as that no ques asked


    # The following is just a function to generate filename to upload inside uploads folder
    timestamp=datetime.now().strftime("%Y%m%d%H%M%S")
    filename=f"{timestamp}_{file.filename}"
    file_path=os.path.join(UPLOAD_FOLDER, filename)


    # Save uploaded file
    with open(file_path,"wb") as f:
        content=await file.read()
        f.write(content)
    return {"message": "File uploaded successfully", "file_path": file_path}
