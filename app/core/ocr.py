import base64
import os
from dotenv import load_dotenv

from mistralai.client import Mistral

_client: Mistral | None = None

load_dotenv()

api_key = os.getenv("MISTRAL_API_KEY")

# Initialize the Mistral client once (if API key is available) and reuse it.
if api_key:
    _client = Mistral(api_key=api_key)


def extract_text(file_bytes: bytes, content_type: str) -> str:
    """Extract text from a document using Mistral OCR.

    Returns extracted markdown text.
    """
    global _client
    if _client is None:
        if not api_key:
            raise RuntimeError("MISTRAL_API_KEY is not set")
        _client = Mistral(api_key=api_key)

    encoded = base64.standard_b64encode(file_bytes).decode("utf-8")
    source = {
        "type": "document_url",
        "document_url": f"data:{content_type};base64,{encoded}",
    }

    response = _client.ocr.process(
        model="mistral-ocr-latest",
        document=source,
    )

    return "\n\n".join(page.markdown for page in response.pages)