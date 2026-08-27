from PIL import Image

from medical_document_automation.preprocessing import convert_to_grayscale


def test_convert_to_grayscale():
    image = Image.new("RGB", (10, 10), color="red")

    result = convert_to_grayscale(image)

    assert result.mode == "L"
    assert result.size == image.size
