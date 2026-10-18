from pathlib import Path
from PIL import Image


MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5 MB

ALLOWED_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
}


def validate_image(uploaded_file):

    filename = uploaded_file.name.lower()
    extension = Path(filename).suffix

    if extension not in ALLOWED_EXTENSIONS:
        raise ValueError(
            "Only JPG, JPEG, PNG and WEBP images are supported."
        )

    if uploaded_file.size > MAX_IMAGE_SIZE:
        raise ValueError(
            "Image must be 5 MB or smaller."
        )

    uploaded_file.seek(0)

    try:
        image = Image.open(uploaded_file)
        image.verify()
    except Exception:
        raise ValueError(
            "The uploaded file is not a valid image."
        )

    uploaded_file.seek(0)

    return extension