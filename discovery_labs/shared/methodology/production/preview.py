"""Synthetic editorial preview only. Never acquires media or authorizes release."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import subprocess as sp
import tempfile
import wave
from array import array

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
FPS = 12
WIDTH, HEIGHT = 720, 1280
BLUE, WHITE, MINT, GOLD = '#102440', '#fff9ed', '#74edd1', '#ffcb6d'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def candidate(asset, used):
    """Classify declared provenance. No URL is dereferenced, no external file mounted."""
    if not asset or asset.get('reachable') is False:
        return 'missing'
    if not isinstance(asset.get('asset_id'),str) or not asset['asset_id'].strip() or asset['asset_id'] in used:
        return 'ambiguous'
    if asset.get('identity') != 'exact':
        return 'contextual' if asset.get('identity') == 'contextual' else 'ambiguous'
    if (asset.get('rights') != 'usable' or not str(asset.get('rights_ref') or '').strip()
            or type(asset.get('cost')) not in (float,int) or asset.get('cost') != 0 or
            any(not isinstance(asset.get(k),str) or not asset[k].strip() for k in ('author','source','rights_ref')) or asset.get('reachable') is not True
            or asset.get('format') != 'RGB 720x1280' or type(asset.get('duration_s')) not in (float,int)
            or not math.isfinite(asset['duration_s']) or asset['duration_s'] <= 0):
        return 'exact_reference'
    return 'exact_candidate'


def assemble(scenes):
    shots = []
    for s in scenes:
        duration = s['end_s'] - s['start_s']
        asset = dict(asset_id=s['id']+'-art', source='preview.py', author='ADL fixture',
                     reachable=True, identity='exact', rights='usable', cost=0,
                     rights_ref='local synthetic geometry only / '+sha(Path(__file__).read_bytes()),
                     format='RGB 720x1280', duration_s=duration, type='illustration',
                     restrictions='review only', fallback='caption card', url=None)
        shots.append(dict(s, beat_id=s['id'], asset=asset, transition='cut',
                          audio='synthetic pulse', pending=['voice', 'human review'],
                          status='draft', caption_y=839))
    return dict(version='0.1.0', synthetic=True, scenes=shots, publish=False,
                storyboard_sha256=sha(json.dumps(scenes, sort_keys=True).encode()))


def inspect(plan, source):
    errors, seen = [], set()
    expected = assemble(source)
    if set(plan)!=set(expected) or plan.get('version')!=expected['version']:
        errors.append('schema')
    if plan.get('synthetic') is not True or plan.get('publish') is not False:
        errors.append('authority')
    if plan.get('storyboard_sha256') != expected['storyboard_sha256']:
        errors.append('version')
    if not source or len(plan['scenes']) != len(source):
        errors.append('coverage')
    end = 0
    for s, ref in zip(plan['scenes'], expected['scenes']):
        key = f"{s['id']}@{s['start_s']} "
        if s['start_s'] != end or s['end_s'] <= s['start_s']:
            errors.append(key+'gap/overlap')
        end = s['end_s']
        if set(s)!=set(ref) or s['timing'] != 'estimated' or not s['claim_ids'] or any(s[k] != ref[k] for k in ref if k not in ('asset','caption_y')):
            errors.append(key+'storyboard/claim')
        if len(s['text']) > 17*(end-s['start_s']) or not 820 <= s['caption_y'] <= 850:
            errors.append(key+'caption')
        asset = s.get('asset')
        if candidate(asset, seen) != 'exact_candidate' or asset != ref['asset']:
            errors.append(key+'asset')
        if asset:
            seen.add(asset['asset_id'])
    return errors


def font(size, bold=False):
    return ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf', size)


def frame(s, i, rows):
    image = Image.new('RGB', (WIDTH, HEIGHT), BLUE)
    d = ImageDraw.Draw(image)

    def title(x, y, text, size, color=WHITE, bold=False, anchor='mm'):
        f = font(size, bold)
        if d.textlength(text, font=f) > 646:
            raise ValueError('horizontal overflow '+s['id'])
        d.text((x, y), text, font=f, fill=color, anchor=anchor)

    title(44, 79, 'ADL   /   MOVILIDAD', 26, MINT, True, 'lm')
    title(676, 79, f'{i+1:02}   /   08', 25, WHITE, False, 'rm')
    d.line((44, 117, 676, 117), '#38506b', 2)
    heading = ['¿Hay bici?', 'Diez estaciones', 'A las ocho', 'Una hora después',
               'Mira cada fila', 'En ambas horas', '¿Y el trayecto?', 'Antes de salir'][i]
    title(360, 202, heading, 53, WHITE, True)
    if i in [0, 6, 7]:
        for x in [203, 517]:
            d.ellipse((x-108, 464, x+108, 680), outline=WHITE, width=11)
            d.ellipse((x-86, 486, x+86, 658), outline='#365476', width=2)
        d.line([(203,572),(286,408),(360,572),(203,572)], MINT, 13)
        d.line([(286,408),(463,408),(360,572)], MINT, 13)
        d.line([(517,572),(432,331),(503,331)], GOLD, 13)
        d.line([(286,408),(263,359)], MINT, 13)
        d.line([(218,359),(299,359)], GOLD, 17)
        title(360, 745, ['TU ESTACIÓN','DESTINO DESCONOCIDO','VERIFICA LA HORA'][[0,6,7].index(i)], 28, GOLD, True)
    else:
        labels = ['08:00','09:00']
        if i in (2,3):
            labels = [f'{label} · {sum(r[j+1] for r in rows)}' for j,label in enumerate(labels)]
        title(166, 292, 'Estación', 28)
        for j, x in enumerate([361, 539]):
            if i >= j+2:
                title(x, 292, labels[j], 29, MINT, True)
        for n, (name, a, b) in enumerate(rows):
            y = 345+n*42
            if i == 5 and a and b:
                d.rounded_rectangle((80,y-19,640,y+19), 12, '#255563')
            title(166,y,name,28)
            if i==1:
                d.ellipse((348,y-13,374,y+13),fill=GOLD)
            for j, x in enumerate([361,539]):
                if i >= j+2:
                    on = [a,b][j]
                    d.ellipse((x-13,y-13,x+13,y+13), fill=MINT if on else None,
                              outline=MINT if on else WHITE, width=3)
        title(360, 785, '●  Con bici      ○  Sin bici' if i >= 2 else 'Una fila por estación', 29, MINT if i >= 2 else GOLD)
    y = s['caption_y']
    lines = ['']
    for word in s['text'].split():
        line = (lines[-1]+' '+word).strip()
        if d.textlength(line,font=font(41)) > 623:
            lines.append(word)
        else:
            lines[-1] = line
    if len(lines)>5:
        raise ValueError('vertical overflow '+s['id'])
    for line in lines:
        title(360, y+26, line, 41)
        y += 51
    title(360, 1144, 'REVISIÓN   /   DATOS SINTÉTICOS', 28, GOLD, True)
    return image


def sound(path, duration):
    with wave.open(str(path), 'wb') as out:
        out.setparams((1,2,24000,0,'NONE',''))
        for beat in range(duration*2):
            hz = [330, 494, 660, 494, 294, 440, 587, 440][beat%8]
            amp = 3000 if beat%4 == 0 else 1150
            out.writeframes(array('h', (int(amp*math.exp(-k/2600)*math.sin(k*math.pi*hz/12000))
                                        for k in range(12000))).tobytes())


def probe(path, seconds, tolerance=0.1):
    meta = json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(path)]))
    streams = {s['codec_type']:s for s in meta['streams']}
    errors = []
    video = streams.get('video', {})
    if (video.get('codec_name'),video.get('width'),video.get('height')) != ('h264',WIDTH,HEIGHT):
        errors.append('video')
    if streams.get('audio',{}).get('codec_name') != 'aac':
        errors.append('audio')
    if any(abs(float(s.get('duration',-1))-seconds)>tolerance for s in streams.values()):
        errors.append('duration')
    pcm = sp.check_output(['ffmpeg','-v','error','-xerror','-i',str(path),'-map','0:v','-f','null','-',
                           '-map','0:a?','-f','s16le','-ac','1','-ar','24000','pipe:1']) if 'audio' in streams else b''
    samples = array('h', pcm)
    if samples and (max(map(abs,samples))>=32760 or any(
            max(map(abs,samples[t:t+24000]))<100 for t in range(0,len(samples)-23999,24000))):
        errors.append('clipping/silence')
    return errors


def render(out, scenes, rows):
    plan = assemble(scenes)
    errors = inspect(plan, scenes)
    if errors or len(scenes)!=8 or len(rows)!=10:
        raise ValueError(errors or 'unsupported layout')
    duration = scenes[-1]['end_s']
    if not all(type(s['end_s']) is int for s in scenes):
        raise ValueError('whole seconds required')
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        listing = []
        for i, s in enumerate(plan['scenes']):
            frame(s,i,rows).save(folder/f'{i}.png')
            listing.extend([f'file {i}.png', f"duration {s['end_s']-s['start_s']}"])
        listing.append('file 7.png')
        (folder/'list.txt').write_text('\n'.join(listing)+'\n')
        sound(folder/'guide.wav',duration)
        sp.run(['ffmpeg','-loglevel','error','-n','-f','concat','-i',str(folder/'list.txt'),
                '-i',str(folder/'guide.wav'),'-vf',f'fps={FPS},drawbox=x=44:y=1200:w=632:h=6:color=gray:t=fill,'
                f"drawtext=text=|:fontsize=22:fontcolor=white:x=41+632*t/{duration}:y=1192",
                '-c:v','libx264','-preset','veryfast','-threads','3','-pix_fmt','yuv420p','-c:a','aac',
                '-movflags','+faststart','-t',str(duration),str(out)],check=True)
    errors = probe(out,duration)
    report = dict(technical_errors=errors, sha256=sha(out.read_bytes()), seconds=duration,
                  editorial='pending', publication=False, listening='pending', cost=None)
    plan.update(qa=report, station_rows=rows)
    out.with_suffix('.json').write_text(json.dumps(plan, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps(report))
    if errors:
        raise ValueError(errors)


def fixture():
    def demo(name):
        return json.loads(sp.check_output(['node','-e',f"console.log(JSON.stringify(require('../{name}/index.cjs').demo()))"],cwd=ROOT))
    source = demo('story')['scenes']
    science = demo('science')
    if (science['review']['decision']!='review' or not science['ledger']['synthetic']
            or any(s['claim_ids'] != [science['ledger']['claim_id']] for s in source)):
        raise ValueError('blocked synthetic ledger')
    data = science['bundle'][0]['payload']['sample']
    rows = [(str(row['station']), row['h8'], row['h9']) for row in data]
    if [(a,b) for _,a,b in rows] != [(int(i<6),int(i>=4)) for i in range(10)]:
        raise ValueError('changed data: review narrative')
    return source, rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    path = args.output.resolve()
    if path.suffix != '.mp4' or path.with_suffix('.json').exists():
        parser.error('provide a fresh MP4 and JSON destination')
    render(path,*fixture())
