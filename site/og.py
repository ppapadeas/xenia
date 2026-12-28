"""Εικόνες κοινοποίησης 1200x630, μία για κάθε κτίριο: photos/og/<id>.jpg. Θέλει Pillow, Node και Chrome ή Chromium.
Εκτέλεση, μετά το build.py: python3 og.py φάκελος [id ...]. Χωρίς id φτιάχνει όσες λείπουν. Μετά ξανατρέχει το build.py."""
import json,pathlib,shutil,subprocess,sys,tempfile
from PIL import Image
H=pathlib.Path(__file__).resolve().parent;OUT=pathlib.Path(sys.argv[1]).resolve();D=OUT/'photos'/'og';D.mkdir(parents=True,exist_ok=True)
ids=sys.argv[2:] or [b['id'] for b in json.loads((OUT/'buildings.json').read_text()) if not (D/f"{b['id']}.jpg").exists()]
chrome=next(c for c in map(shutil.which,('chromium','google-chrome','chromium-browser')) if c)
order=[b['id'] for b in json.loads((OUT/'buildings.json').read_text()) if b['id'] in ids]
for i in range(0,len(order),12):
    part=order[i:i+12]
    with tempfile.TemporaryDirectory() as t:
        t=pathlib.Path(t);(t/'c.html').write_text(subprocess.run(['node',str(H/'prerender.js'),str(OUT),'--cards',*part],check=True,capture_output=True,text=True).stdout)
        subprocess.run([chrome,'--headless','--no-sandbox','--hide-scrollbars','--allow-file-access-from-files','--virtual-time-budget=8000',f'--window-size=1200,{630*len(part)}',f'--screenshot={t/"c.png"}',(t/'c.html').as_uri()],check=True,capture_output=True)
        im=Image.open(t/'c.png').convert('RGB')
        assert im.size==(1200,630*len(part)),im.size
        for n,b in enumerate(part): im.crop((0,630*n,1200,630*n+630)).save(D/f'{b}.jpg',quality=82,optimize=True,progressive=True)
print(len(order),'εικόνες κοινοποίησης')
