from PIL import Image, ImageOps


def convert_to_grayscale(image: Image.Image) -> Image.Image:
    return image.convert("L")


def enhance_contrast(image: Image.Image) -> Image.Image:
    return ImageOps.autocontrast(image)


def binarize_image(image: Image.Image, threshold: int = 128) -> Image.Image:
    grayscale = convert_to_grayscale(image)

    return grayscale.point(
        lambda pixel: 255 if pixel > threshold else 0
    )


def preprocess_image(image: Image.Image, threshold: int = 128) -> Image.Image:
    grayscale = convert_to_grayscale(image)
    contrasted = enhance_contrast(grayscale)
    return binarize_image(contrasted, threshold=threshold)
