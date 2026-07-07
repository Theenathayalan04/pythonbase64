from fastapi import FastAPI, UploadFile, File
import base64

app = FastAPI()


@app.get("/")
def health():
    return {
        "status": "running"
    }


@app.post("/pdf-to-base64")
async def pdf_to_base64(
    file: UploadFile = File(...)
):
    pdf_bytes = await file.read()

    pdf_base64 = base64.b64encode(
        pdf_bytes
    ).decode("utf-8")

    return {
        "base64": pdf_base64
    }