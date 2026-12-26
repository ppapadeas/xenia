"""Σμικρύνει τις φωτογραφίες του photos/ για το site: photos/m (1400 px) και photos/s (480 px). Θέλει Pillow.
Εκτέλεση: python3 photos.py [φάκελος με τα πρωτότυπα]. Μετά τρέχει το build.py."""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
from PIL import Image, ImageCms, ImageOps
H = pathlib.Path(__file__).resolve().parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else H / 'photos'
for d in 'ms': (H / 'photos' / d).mkdir(parents=True, exist_ok=True)

def one(p):
    n = pathlib.Path(p['file']).name
    im = ImageOps.exif_transpose(Image.open(SRC / n))
    icc = im.info.get('icc_profile')
    if icc and im.mode in ('RGB', 'L', 'CMYK'):
        try: im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(BytesIO(icc)), ImageCms.createProfile('sRGB'), outputMode='RGB')
        except ImageCms.PyCMSError: pass
    im = im.convert('RGB')
    for d, w, q in (('m', 1400, 78), ('s', 480, 72)):
        t = im.copy(); t.thumbnail((w, w), Image.LANCZOS)
        t.save(H / 'photos' / d / (n.rsplit('.', 1)[0] + '.webp'), quality=q)
    return n, im.size

L = [p for v in json.loads((H / 'photos.json').read_text()).values() for p in v]
with ThreadPoolExecutor(4) as ex: R = list(ex.map(one, L))
print(len(R), 'φωτογραφίες, μικρότερη', min(R, key=lambda r: r[1][0]))
