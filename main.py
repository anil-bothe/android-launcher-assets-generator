import os
from PIL import Image

# ===== CONFIG =====
INPUT_IMAGE = "logo.png"   # your source image

# Android density sizes (launcher standard)
DENSITIES = {
    "mdpi": 48,
    "hdpi": 72,
    "xhdpi": 96,
    "xxhdpi": 144,
    "xxxhdpi": 192,
}

# Output base folders
DRAWABLE_DIR = "res/drawable"
MIPMAP_DIR = "res/mipmap"

# mipmap file names you want to generate
MIPMAP_FILES = [
    "ic_launcher.webp",
    "ic_launcher_background.webp",
    "ic_launcher_foreground.webp",
    "ic_launcher_monochrome.webp",
    "ic_launcher_round.webp",
]

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def resize_image(img, size):
    return img.resize((size, size), Image.Resampling.LANCZOS)

def save_drawables(img):
    for density, size in DENSITIES.items():
        folder = f"{DRAWABLE_DIR}-{density}"
        ensure_dir(folder)

        out_path = os.path.join(folder, "splashscreen_logo.png")
        resized = resize_image(img, size)
        resized.save(out_path, format="PNG")

        print(f"Saved: {out_path}")

def save_mipmaps(img):
    for density, size in DENSITIES.items():
        folder = f"{MIPMAP_DIR}-{density}"
        ensure_dir(folder)

        resized = resize_image(img, size)

        for filename in MIPMAP_FILES:
            out_path = os.path.join(folder, filename)

            # WebP export (lossless recommended for icons)
            resized.save(out_path, format="WEBP", lossless=True)

            print(f"Saved: {out_path}")

def main():
    if not os.path.exists(INPUT_IMAGE):
        raise FileNotFoundError(f"Input image not found: {INPUT_IMAGE}")

    img = Image.open(INPUT_IMAGE).convert("RGBA")

    save_drawables(img)
    save_mipmaps(img)

    print("\n✅ All assets generated successfully!")

if __name__ == "__main__":
    main()
