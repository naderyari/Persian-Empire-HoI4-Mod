"""Build loading screens, main menu backgrounds and the "Persian Empire"
logo from public domain photographs in tools/loadingscreens/src.

Writes:
  gfx/loadingscreens/load_N.dds and load_N_small.dds (1920x1440, 192x144);
    descriptor.mod uses replace_path="gfx/loadingscreens" so only these
    images are used, and they replace the vanilla load_N main menu entries
  gfx/interface/logo_game.dds (main menu logo, 448x175)
  common/frontend/backgrounds/PER_backgrounds.txt
  interface/PER_loadingscreens.gfx

    python tools/build_loadingscreens.py
"""

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

from build_government import ROOT, write_dds
from check_mod import GAME

SRC = ROOT / "tools" / "loadingscreens" / "src"
OUT = ROOT / "gfx" / "loadingscreens"
FONT_TITLE = r"C:\Windows\Fonts\palab.ttf"
FONT_TEXT = r"C:\Windows\Fonts\palai.ttf"

GOLD = (214, 178, 96)

# name, source, crop box as fractions (left, top, right, bottom), subtitle
SCREENS = [
    ("load_1", "shahrdari.jpg", (0.0, 0.0, 1.0, 1.0),
     "Tehran, Toopkhaneh Square, 1930s"),
    ("load_2", "army20.jpg", (0.03, 0.04, 0.97, 0.93),
     "The Imperial Iranian Army near Tehran, 1935"),
    ("load_3", "kaserne.jpg", (0.0, 0.08, 0.80, 0.90),
     "Barracks of the Imperial Army, 1934"),
    ("load_4", "khaju.jpg", (0.03, 0.04, 0.97, 0.93),
     "Khaju Bridge, Isfahan, 1934"),
    ("load_5", "abadan.jpg", (0.0, 0.0, 1.0, 0.86),
     "Abadan, Shahrivar 1320 (September 1941)"),
]


def cover(image, size):
    """Scale and centre-crop to fill size."""
    return ImageOps.fit(image, size, Image.LANCZOS, centering=(0.5, 0.45))


def sepia(image):
    grey = ImageOps.grayscale(image)
    grey = ImageOps.autocontrast(grey, cutoff=1)
    toned = ImageOps.colorize(grey, black=(22, 16, 10), white=(242, 226, 196), mid=(140, 112, 76))
    return toned


def vignette(size, strength=0.65):
    width, height = size
    mask = Image.new("L", (width // 8, height // 8), 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse([-width // 40, -height // 40, width // 8 + width // 40, height // 8 + height // 40], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(radius=width // 70)).resize(size, Image.LANCZOS)
    return mask.point(lambda value: int(255 - (255 - value) * strength))


def draw_title(image, title_size, subtitle, subtitle_size, y_title):
    draw = ImageDraw.Draw(image)
    width = image.width
    title_font = ImageFont.truetype(FONT_TITLE, title_size)
    text_font = ImageFont.truetype(FONT_TEXT, subtitle_size)
    title = "PERSIAN EMPIRE"
    spaced = " ".join(title)
    box = draw.textbbox((0, 0), spaced, font=title_font)
    x = (width - (box[2] - box[0])) // 2
    for offset in (3, 2):
        draw.text((x + offset, y_title + offset), spaced, font=title_font, fill=(0, 0, 0))
    draw.text((x, y_title), spaced, font=title_font, fill=GOLD)
    line_y = y_title + (box[3] - box[1]) + title_size // 3
    draw.line([(width * 0.30, line_y), (width * 0.70, line_y)], fill=GOLD, width=max(2, title_size // 30))
    if subtitle:
        box = draw.textbbox((0, 0), subtitle, font=text_font)
        x = (width - (box[2] - box[0])) // 2
        draw.text((x + 2, line_y + subtitle_size // 2 + 2), subtitle, font=text_font, fill=(0, 0, 0))
        draw.text((x, line_y + subtitle_size // 2), subtitle, font=text_font, fill=(236, 222, 190))


def build_screen(name, source, crop, subtitle):
    Image.MAX_IMAGE_PIXELS = None
    photo = Image.open(SRC / source).convert("RGB")
    width, height = photo.size
    photo = photo.crop((int(crop[0] * width), int(crop[1] * height),
                        int(crop[2] * width), int(crop[3] * height)))
    size = (1920, 1440)
    image = sepia(cover(photo, size))
    image = ImageEnhance.Contrast(image).enhance(1.08)
    dark = Image.new("RGB", size, (8, 6, 4))
    image = Image.composite(image, dark, vignette(size))
    band = Image.new("L", size, 0)
    ImageDraw.Draw(band).rectangle([0, 0, size[0], 300], fill=150)
    band = band.filter(ImageFilter.GaussianBlur(60))
    image = Image.composite(dark, image, band)
    draw_title(image, 96, subtitle, 40, 70)
    write_dds(OUT / f"{name}.dds", image)
    write_dds(OUT / f"{name}_small.dds", image.resize((192, 144), Image.LANCZOS))


def build_logo():
    """Main menu logo replacing the vanilla HEARTS OF IRON IV artwork."""
    size = (448, 175)
    logo = Image.new("RGBA", size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(logo)
    title_font = ImageFont.truetype(FONT_TITLE, 54)
    small_font = ImageFont.truetype(FONT_TEXT, 22)
    for text, font, y in (("PERSIAN", title_font, 18), ("EMPIRE", title_font, 78)):
        box = draw.textbbox((0, 0), text, font=font)
        x = (size[0] - (box[2] - box[0])) // 2
        draw.text((x + 3, y + 3), text, font=font, fill=(0, 0, 0, 200))
        draw.text((x, y), text, font=font, fill=GOLD + (255,))
    draw.line([(70, 146), (378, 146)], fill=GOLD + (255,), width=2)
    caption = "Hearts of Iron IV  \u2022  1936"
    box = draw.textbbox((0, 0), caption, font=small_font)
    draw.text(((size[0] - (box[2] - box[0])) // 2, 148), caption, font=small_font, fill=(236, 222, 190, 255))
    (ROOT / "gfx" / "interface").mkdir(parents=True, exist_ok=True)
    write_dds(ROOT / "gfx" / "interface" / "logo_game.dds", logo)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for screen in SCREENS:
        build_screen(*screen)
    build_logo()

    backgrounds = [
        "# Persian Empire main menu backgrounds. Overrides the vanilla file because",
        "# descriptor.mod replaces gfx/loadingscreens and only these images exist.",
        "",
    ]
    gfx = ["spriteTypes = {", ""]
    for name, *_ in SCREENS:
        backgrounds += [f"{name} = {{}}", ""]
        gfx += [
            "\tspriteType = {",
            f'\t\tname = "GFX_{name}_small"',
            f'\t\ttexturefile = "gfx/loadingscreens/{name}_small.dds"',
            "\t}",
            "",
        ]
    gfx += [
        "\tspriteType = {",
        '\t\tname = "GFX_frontend_loading_screen_border_small"',
        '\t\ttexturefile = "gfx/loadingscreens/loading_screen_border_small.dds"',
        "\t}",
        "",
    ]
    gfx += ["}", ""]
    (ROOT / "common" / "frontend" / "backgrounds").mkdir(parents=True, exist_ok=True)
    (ROOT / "common" / "frontend" / "backgrounds" / "base_backgrounds.txt").write_text(
        "\n".join(backgrounds), encoding="utf-8", newline="\n")
    (ROOT / "interface" / "small_background.gfx").write_text(
        "\n".join(gfx), encoding="utf-8", newline="\n")
    border = GAME / "gfx" / "loadingscreens" / "loading_screen_border_small.dds"
    (OUT / "loading_screen_border_small.dds").write_bytes(border.read_bytes())
    print(f"{len(SCREENS)} loading screens and the main menu logo written")


if __name__ == "__main__":
    main()
