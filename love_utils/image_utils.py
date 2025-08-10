import base64
import io
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(__file__).resolve().parent.parent
print(BASE_DIR)
RESOURCES_DIR = BASE_DIR / "resources"

GAME_VS_IMAGE_MAP = {
    "FLAMES": "flames",
    "CrushWheel": "crush_wheel",
    "Fortune": "fortunes",
    "LovePercentage": "calculator",
}

def load_image(image_path: str) -> Image.Image:
    return Image.open(image_path).convert("RGBA")

def add_centered_text(
    image_path: str,
    text: str,
    font_size: int = 25,
    font_color: tuple = (255, 255, 255),
    font_path: str = None,
    add_shadow: bool = True,
):
    """
    Adds centered text and optional bottom-right text using the SAME font_path.
    If the font can't be loaded, falls back to PIL's default font without raising.
    """

    def load_font_or_default(path, size):
        if path and path.exists():
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
        return ImageFont.load_default()

    # Load fonts (same path, different sizes); fallback to default if needed
    center_font = load_font_or_default(font_path, font_size)

    img = load_image(image_path)
    W, H = img.size
    draw = ImageDraw.Draw(img)

    # Centered text
    x = W // 2
    y = H // 2 + 30
    if add_shadow:
        draw.text(
            (x + 1, y + 1), text, font=center_font, fill=(0, 0, 0, 120), anchor="mm"
        )
    draw.text((x, y), text, font=center_font, fill=font_color, anchor="mm")

    return img

def create_love_percentage_image(score: int) -> Image.Image:
    """
    Creates an image with the love percentage score.
    """
    calculator_dir = RESOURCES_DIR / "calculator"
    img_path = calculator_dir / "template_with_link.png"
    font_path = calculator_dir / "Arial Bold.ttf"
    # Add the score text
    return add_centered_text(
        image_path=str(img_path),
        text=f"{score}%",
        font_size=50,
        font_path=font_path,
    )


def combine_images_2x2(image_list, final_size=(512, 512)):
    """
    Combine 4 images into a single 2x2 grid image.

    Args:
        image_list (list): List of 4 PIL Images or image paths.
        final_size (tuple): Size of the final image (width, height).

    Returns:
        PIL.Image: Combined 2x2 image.
    """
    if len(image_list) != 4:
        raise ValueError("Exactly 4 images are required")

    # Load images if paths are provided
    images = []
    for img in image_list:
        if isinstance(img, str):
            img = Image.open(img).convert("RGBA")
        else:
            img = img.convert("RGBA")
        images.append(img)

    # Calculate size for each cell in the grid
    cell_w = final_size[0] // 2
    cell_h = final_size[1] // 2

    # Resize each image
    images = [img.resize((cell_w, cell_h)) for img in images]

    # Create the final blank image
    final_img = Image.new("RGBA", final_size, (255, 255, 255, 0))

    # Paste into the grid
    positions = [(0, 0), (cell_w, 0), (0, cell_h), (cell_w, cell_h)]
    for img, pos in zip(images, positions):
        final_img.paste(img, pos)

    return final_img


def generate_image_for_game(img_idx_pair: dict, img_size: int) -> Image.Image:
    """
    Generates an image based on the game index pair.
    """
    imgs = []
    for key in ["FLAMES", "CrushWheel", "Fortune"]:
        img_name = GAME_VS_IMAGE_MAP[key]
        img_path = RESOURCES_DIR / img_name / f"{str(img_idx_pair[key]).lower()}.png"
        imgs.append(load_image(str(img_path)))
    imgs.append(create_love_percentage_image(img_idx_pair["LovePercentage"]))
    return combine_images_2x2(imgs, final_size=(img_size, img_size))


def encode_pil_image_to_b64(image: Image.Image, image_size: int = 512) -> str:
    # Resize to requested size if needed
    if image.size != (image_size, image_size):
        image = image.resize((image_size, image_size))
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode("utf-8")
