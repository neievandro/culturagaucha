from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).parent
DOWNLOADS = Path(r"C:\Users\neiev\Downloads")
FILES = [
    "Chimarrão entre pampas e cidade.png",
    "Texturas, música e campos gaúchos.png",
    "Chimarrão, sabores e histórias.png",
    "Caminho dourado pelo pampa gaúcho.png",
]
TEXT = [
    ("O que faz\nalguém gaúcho?", None),
    ("Uma cultura com\nmuitas histórias.", "Campo, cidade, diferentes povos\ne modos de viver."),
    ("Ela também vive\nnos encontros.", "Na comida, na música,\nnas conversas e nas memórias."),
    ("Bem-vindo ao\nCultura Gaúcha.", "O que representa o Rio Grande\ndo Sul para você?"),
]
GREEN = "#0a4f32"
FONT_BOLD = r"C:\Windows\Fonts\arialbd.ttf"
FONT_REG = r"C:\Windows\Fonts\arial.ttf"

for number, (filename, (heading, subheading)) in enumerate(zip(FILES, TEXT), 1):
    image = Image.open(DOWNLOADS / filename).convert("RGB")
    image = image.resize((1200, 1200), Image.Resampling.LANCZOS)
    draw = ImageDraw.Draw(image)
    title_size = 88 if number == 1 else 72
    title_font = ImageFont.truetype(FONT_BOLD, title_size)
    body_font = ImageFont.truetype(FONT_REG, 39)
    x, y = (74, 158) if number == 1 else (74, 112)
    draw.multiline_text((x, y), heading, font=title_font, fill=GREEN, spacing=10, stroke_width=0)
    if subheading:
        bbox = draw.multiline_textbbox((x, y), heading, font=title_font, spacing=10)
        draw.multiline_text((x, bbox[3] + 28), subheading, font=body_font, fill=GREEN, spacing=7)
    draw.text((77, 44), "CULTURA GAÚCHA", font=ImageFont.truetype(FONT_BOLD, 23), fill=GREEN)
    out = ROOT / f"cultura_gaucha_estreia_{number:02}.png"
    image.save(out, optimize=True)
    print(out)

thumbs = []
for number in range(1, 5):
    img = Image.open(ROOT / f"cultura_gaucha_estreia_{number:02}.png")
    thumbs.append(img.resize((480, 480), Image.Resampling.LANCZOS))
sheet = Image.new("RGB", (960, 960), "white")
for i, img in enumerate(thumbs):
    sheet.paste(img, ((i % 2) * 480, (i // 2) * 480))
sheet.save(ROOT / "preview.png")
