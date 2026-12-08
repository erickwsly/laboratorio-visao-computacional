
from pathlib import Path

import cv2
import numpy as np
import pytest

from src import main


@pytest.fixture
def sample_image():
    """Create a synthetic BGR image for testing."""
    image = np.zeros((100, 150, 3), dtype=np.uint8)
    image[20:80, 30:120] = (255, 255, 255)
    return image


def test_load_image_success(tmp_path, sample_image):
    """Test loading a valid image."""
    image_path = tmp_path / "sample.jpg"
    cv2.imwrite(str(image_path), sample_image)

    loaded_image = main.load_image(image_path)

    assert loaded_image is not None
    assert loaded_image.shape[:2] == (100, 150)


def test_load_image_invalid_path():
    """Test loading an image that does not exist."""
    invalid_path = Path("nonexistent_image.jpg")

    with pytest.raises(ValueError):
        main.load_image(invalid_path)


def test_get_image_information(sample_image):
    """Test image dimensions and channels."""
    information = main.get_image_information(sample_image)

    assert information["width"] == 150
    assert information["height"] == 100
    assert information["channels"] == 3


def test_convert_to_grayscale(sample_image):
    """Test grayscale conversion."""
    grayscale = main.convert_to_grayscale(sample_image)

    assert len(grayscale.shape) == 2
    assert grayscale.shape == (100, 150)


def test_apply_gaussian_blur(sample_image):
    """Test Gaussian Blur output dimensions."""
    blurred = main.apply_gaussian_blur(sample_image)

    assert blurred.shape == sample_image.shape
    assert blurred.dtype == np.uint8


def test_gaussian_blur_invalid_kernel(sample_image):
    """Test rejection of an invalid Gaussian kernel."""
    with pytest.raises(ValueError):
        main.apply_gaussian_blur(sample_image, kernel_size=4)


def test_detect_edges(sample_image):
    """Test Canny edge detection."""
    edges = main.detect_edges(sample_image)

    assert edges.shape == (100, 150)
    assert edges.dtype == np.uint8
    assert set(np.unique(edges)).issubset({0, 255})


def test_save_image(tmp_path, monkeypatch, sample_image):
    """Test saving an image."""
    monkeypatch.setattr(main, "OUTPUT_DIR", tmp_path)

    main.save_image(sample_image, "test_output.jpg")

    output_path = tmp_path / "test_output.jpg"

    assert output_path.exists()

    saved_image = cv2.imread(str(output_path))
    assert saved_image is not None


def test_main_pipeline(tmp_path, monkeypatch, sample_image):
    """Test the complete image processing pipeline."""
    input_dir = tmp_path / "input"
    output_dir = tmp_path / "output"

    input_dir.mkdir()
    image_path = input_dir / "sample.png"
    cv2.imwrite(str(image_path), sample_image)

    monkeypatch.setattr(main, "INPUT_DIR", input_dir)
    monkeypatch.setattr(main, "OUTPUT_DIR", output_dir)

    main.main()

    expected_files = {
        "original.jpg",
        "grayscale.jpg",
        "gaussian_blur.jpg",
        "canny_edges.jpg",
    }

    generated_files = {path.name for path in output_dir.iterdir()}

    assert generated_files == expected_files
