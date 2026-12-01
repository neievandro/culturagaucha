from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).parent
source = Path(r"C:\Users\neiev\Downloads\Chimarrão entre pampas e cidade.png")
image = Image.open(source).convert("RGB").resize((1200, 1200), Image.Resampling.LANCZOS)
draw = ImageDraw.Draw(image)
green = "#0a4f32"
bold = r"C:\Windows\Fonts\arialbd.ttf"
draw.text((215, 70), "CULTURA GAÚCHA", font=ImageFont.truetype(bold, 24), fill=green)
draw.multiline_text((215, 175), "O que faz\nalguém gaúcho?", font=ImageFont.truetype(bold, 74), fill=green, spacing=9)
out = root / "cultura_gaucha_estreia_01_corrigida.png"
image.save(out, optimize=True)
preview = image.crop((150, 0, 1050, 1200)).resize((450, 600), Image.Resampling.LANCZOS)
preview.save(root / "preview_grade_corrigida.png")
print(out)
