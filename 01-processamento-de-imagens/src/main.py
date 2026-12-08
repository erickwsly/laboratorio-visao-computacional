
from pathlib import Path

import cv2


BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"


def load_image(image_path: Path):
    """Load an image and validate its existence."""
    image = cv2.imread(str(image_path))

    if image is None:
        raise ValueError(f"Could not load image: {image_path}")

    return image


def get_image_information(image):
    """Return basic image information."""
    height, width = image.shape[:2]
    channels = 1 if image.ndim == 2 else image.shape[2]

    return {
        "width": width,
        "height": height,
        "channels": channels,
    }


def convert_to_grayscale(image):
    """Convert a BGR image to grayscale."""
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


def apply_gaussian_blur(image, kernel_size=5):
    """Apply Gaussian Blur."""
    if kernel_size <= 0 or kernel_size % 2 == 0:
        raise ValueError("Kernel size must be a positive odd number.")

    return cv2.GaussianBlur(
        image,
        (kernel_size, kernel_size),
        0
    )


def detect_edges(image, threshold1=100, threshold2=200):
    """Detect image edges using Canny."""
    return cv2.Canny(image, threshold1, threshold2)


def save_image(image, filename):
    """Save processed image."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = OUTPUT_DIR / filename

    if not cv2.imwrite(str(output_path), image):
        raise IOError(f"Could not save image: {output_path}")


def main():
    image_files = [
        path for path in INPUT_DIR.iterdir()
        if path.is_file() and path.suffix.lower() in {".jpg", ".jpeg", ".png"}
    ]

    if not image_files:
        raise FileNotFoundError(
            "No JPG or PNG images found in the input directory."
        )

    image = load_image(image_files[0])
    information = get_image_information(image)

    print("Original image information:")
    for key, value in information.items():
        print(f"{key}: {value}")

    grayscale = convert_to_grayscale(image)
    blurred = apply_gaussian_blur(grayscale)
    edges = detect_edges(blurred)

    save_image(image, "original.jpg")
    save_image(grayscale, "grayscale.jpg")
    save_image(blurred, "gaussian_blur.jpg")
    save_image(edges, "canny_edges.jpg")

    print("\nProcessing completed successfully.")


if __name__ == "__main__":
    main()
