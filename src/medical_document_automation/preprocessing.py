from PIL import Image


def convert_to_grayscale(image: Image.Image) -> Image.Image:
    return image.convert("L")

