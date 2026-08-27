from PIL import Image

from medical_document_automation.preprocessing import (
    binarize_image,
    convert_to_grayscale,
    enhance_contrast,
    preprocess_image,
)

def test_convert_to_grayscale():
    image = Image.new("RGB", (10, 10), color="red")

    result = convert_to_grayscale(image)

    assert result.mode == "L"
    assert result.size == image.size


def test_enhance_contrast_preserves_image_size():
    image = Image.new("L", (10, 10), color=128)

    result = enhance_contrast(image)

    assert result.size == image.size
    assert result.mode == image.mode


def test_binarize_image_uses_threshold():
    image = Image.new("L", (2, 1))
    image.putdata([100, 200])

    result = binarize_image(image, threshold=128)

    assert list(result.get_flattened_data()) == [0, 255]
    

def test_preprocess_image_returns_binary_image():
    image = Image.new("RGB", (10, 10), color="gray")

    result = preprocess_image(image)

    assert result.mode == "L"
    assert result.size == image.size
