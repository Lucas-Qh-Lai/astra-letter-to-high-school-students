from pathlib import Path
import json, csv
base = Path(__file__).resolve().parent
out = base / 'build'
out.mkdir(exist_ok=True)
def load(name):
    return json.loads((base / 'project' / name).read_text(encoding='utf-8'))
def stamp(t):
    seconds, ms = divmod(round(t * 1000), 1000)
    return f'{seconds//3600:02d}:{seconds//60%60:02d}:{seconds%60:02d},{ms:03d}'
shots = load('shots.json')
captions = load('captions.json')
end = 0
for s in shots:
    if abs(s['at']-end)>0.0001 or s['dur']<=0:
        raise ValueError('Invalid shot timing')
    for p in ('', 'second_'):
        image = base/'illustrations'/(s[p+'image']+'.jpg')
        if not image.is_file() or s[p+'panel'] not in range(5):
            raise ValueError(image.name)
    end = s['at'] + s['dur']
last = 0
rows = []
for i, c in enumerate(captions,1):
    if not last <= c['start'] < c['end'] <= end:
        raise ValueError(f'Invalid caption {i}')
    rows.append(f"{i}\n{stamp(c['start'])} --> {stamp(c['end'])}\n{c['text']}")
    last = c['end']
data = ('\n\n'.join(rows)+'\n').encode('utf-8')
if data != (base/'docs/letter.srt').read_bytes():
    raise ValueError('Subtitle mismatch')
(out/'letter.srt').write_bytes(data)
with (out/'shots.csv').open('w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f,fieldnames=list(shots[0]))
    w.writeheader()
    w.writerows(shots)
print(len(shots),len(captions),round(end,3))
