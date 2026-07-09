"""
Secure Google Cloud Storage Usage — Hackathon Starter
======================================================
This example demonstrates the CORRECT way to use Google Cloud Storage
using Application Default Credentials (ADC) — zero keys in code.

Setup (choose one):
  Option A — Local development:
    1. gcloud auth application-default login
    2. python samples/secure_cloud_storage.py

  Option B — Service account key file:
    1. Copy .env.example to .env
    2. Set GOOGLE_APPLICATION_CREDENTIALS=/path/to/your/key.json
    3. Set GCS_BUCKET_NAME=your-bucket-name
    4. pip install google-cloud-storage python-dotenv
    5. python samples/secure_cloud_storage.py

  Option C — Running on GCP (Compute Engine, Cloud Run, Cloud Functions):
    No setup needed! The SDK automatically uses the attached service account.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from google.cloud import storage


def upload_file(source_path: str, destination_blob: str) -> str:
    """Upload a file to Google Cloud Storage."""

    bucket_name = os.environ.get("GCS_BUCKET_NAME")
    if not bucket_name:
        raise ValueError(
            "GCS_BUCKET_NAME not set! Copy .env.example to .env and add your bucket name."
        )

    # ✅ SECURE: No keys in code!
    # The SDK automatically picks up credentials from:
    # 1. Attached service account (on Compute Engine, Cloud Run, Cloud Functions)
    # 2. GOOGLE_APPLICATION_CREDENTIALS environment variable
    # 3. gcloud auth application-default login (local dev)
    client = storage.Client()

    bucket = client.bucket(bucket_name)
    blob = bucket.blob(destination_blob)
    blob.upload_from_filename(source_path)

    return f"gs://{bucket_name}/{destination_blob}"


if __name__ == "__main__":
    try:
        url = upload_file("test.txt", "uploads/test.txt")
        print(f"✅ Uploaded to: {url}")
    except ValueError as e:
        print(f"⚠️  {e}")
    except Exception as e:
        print(f"❌ Error: {e}")
