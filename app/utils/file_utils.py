import os
import uuid
from pathlib import Path
from typing import Optional

from flask import current_app
from werkzeug.datastructures import FileStorage
from werkzeug.utils import secure_filename


def allowed_file(filename: str) -> bool:
    extension = os.path.splitext(filename)[1].lower().lstrip('.')
    return extension in current_app.config.get("ALLOWED_IMAGE_EXTENSIONS", set())


def save_uploaded_file(file_storage: FileStorage, subfolder: str) -> Optional[str]:
    if not file_storage or file_storage.filename == "":
        return None

    if not allowed_file(file_storage.filename):
        return None

    upload_folder = Path(current_app.config["UPLOAD_FOLDER"]) / subfolder
    upload_folder.mkdir(parents=True, exist_ok=True)
    filename = secure_filename(file_storage.filename)
    unique_filename = f"{uuid.uuid4().hex}_{filename}"
    destination = upload_folder / unique_filename
    file_storage.save(destination)
    return str(Path(subfolder) / unique_filename)
