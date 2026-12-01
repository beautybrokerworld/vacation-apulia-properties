from pathlib import Path
from PIL import Image, ImageOps
import json

root = Path(__file__).resolve().parents[1]
captures = json.loads((root / 'sources/wix-content.json').read_text())
photos = {}
for source in captures.values():
    if not isinstance(source.get('images'), list):
        continue
    for url in source['images']:
        name = url.rsplit('/', 1)[1]
        key = name.split('_')[1].split('~')[0]
        if key in photos:
            continue
        original = root / 'sources/original-images' / name
        image = ImageOps.exif_transpose(Image.open(original)).convert('RGB')
        sizes = []
        for width in sorted({min(640, image.width), min(1280, image.width), min(1920, image.width)}):
            resized = image.copy()
            resized.thumbnail((min(width, image.width), 19200))
            output = root / f'public/images/{key}-{width}.webp'
            resized.save(output, 'WEBP', quality=82, method=6)
            sizes.append({'src': f'/images/{output.name}', 'width': resized.width, 'height': resized.height})
        default = sizes[min(1, len(sizes)-1)]
        photos[key] = {**default, 'srcset': ', '.join(f"{s['src']} {s['width']}w" for s in sizes), 'source': url}
(root / 'src/data/photos.json').write_text(json.dumps(photos, indent=2) + '\n')
print(f'Prepared {len(photos)} responsive photographs.')
