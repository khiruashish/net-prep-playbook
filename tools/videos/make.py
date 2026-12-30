"""Makes the video of each given unit: python3 make.py WORK_FOLDER unit unit ...  Run voice.py first. Needs ffmpeg, Node.js and Playwright."""
import hashlib, json, os, subprocess, sys, wave, re
import script
W = os.path.abspath(sys.argv[1]); OUT = os.path.join(script.R, 'videos'); os.makedirs(OUT, exist_ok=True)
def stamp(t): return f'{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{t % 60:06.3f}'
for n in map(int, sys.argv[2:]):
    d = script.unit(n); F = f'{W}/unit{n}'; os.makedirs(F, exist_ok=True); json.dump(d, open(F + '/unit.json', 'w'))
    subprocess.run(['node', os.path.join(script.H, 'slides.js'), F + '/unit.json', F + '/png'], check=True)
    pcm, rows, vtt, at = [], [], ['WEBVTT', ''], 0; FPS = 5
    for i, s in enumerate(d['segs']):
        with wave.open(f"{W}/audio/{hashlib.sha1(('bf_emma0.95' + script.sound(s['say'])).encode()).hexdigest()}.wav") as w: a = w.readframes(w.getnframes())
        size = -(-(len(a) // 2 + int(s['gap'] * 24000)) // 4800) * 4800      # whole video frames, so picture and voice never drift
        s['at'] = at / 24000; vtt += [f"{stamp(at / 24000)} --> {stamp((at + len(a) // 2) / 24000)}", script.caption(s['say']), '']
        pcm.append(a + bytes(size * 2 - len(a))); at += size
        rows += [f"file '{F}/png/{i:05d}.png'", f'duration {size / 24000}']
    with wave.open(F + '/voice.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(b''.join(pcm))
    open(F + '/list.txt', 'w').write('\n'.join(rows + [rows[-2]]))
    for t in d['topics']: t['at'] = round(d['segs'][t.pop('seg')]['at'], 1)
    ends = [t['at'] for t in d['topics'][1:]] + [at / 24000]
    open(F + '/meta.txt', 'w').write(f";FFMETADATA1\ntitle=UGC NET Paper 2, Unit {n}: {d['name']}\n" + ''.join(f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(t['at'] * 1000)}\nEND={int(e * 1000)}\ntitle={t['t']}\n" for t, e in zip(d['topics'], ends)))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', F + '/list.txt', '-i', F + '/voice.wav', '-i', F + '/meta.txt', '-map', '0:v', '-map', '1:a', '-map_metadata', '2', '-vf', f'fps={FPS},format=yuv420p',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-tune', 'stillimage', '-crf', '27', '-g', '50', '-c:a', 'aac', '-b:a', '56k', '-ar', '44100', '-af', 'loudnorm=I=-17:TP=-2', '-t', str(at / 24000), '-movflags', '+faststart', f'{OUT}/unit-{n:02d}.mp4'], check=True)
    open(f'{OUT}/unit-{n:02d}.vtt', 'w', encoding='utf-8').write('\n'.join(vtt))
    json.dump({'n': n, 'name': d['name'], 'len': round(at / 24000), 'topics': d['topics']}, open(f'{OUT}/unit-{n:02d}.json', 'w'), ensure_ascii=False, indent=0)
    print('unit', n, round(at / 24000 / 60, 1), 'minutes', os.path.getsize(f'{OUT}/unit-{n:02d}.mp4') >> 20, 'MB', flush=True)
