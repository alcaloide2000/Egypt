"""Voice an audio-guide script (## chapter headings) with edge-tts, one clip per chapter joined by 1.4 s pauses.
Usage: SSL_CERT_FILE=/root/.ccr/ca-bundle.crt python scripts/tts_audioguide.py SCRIPT.txt OUT.mp3  (TTS_VOICE overrides es-ES-ElviraNeural).
Writes OUT.mp3.json with the chapter start times for the player buttons."""
import asyncio, os, re, subprocess, sys, json, edge_tts
src, out = sys.argv[1], sys.argv[2]
voice = os.environ.get('TTS_VOICE', 'es-ES-ElviraNeural')
chs = [tuple(b.split('\n', 1)) for b in re.split(r'^## ', open(src).read(), flags=re.M) if b.strip()]
tmp = out + '.parts'; os.makedirs(tmp, exist_ok=True)
async def gen(i, t):
    p = f'{tmp}/{i:02d}.mp3'
    for k in range(4):
        try:
            await edge_tts.Communicate(t.strip(), voice, proxy=os.environ.get('HTTPS_PROXY')).save(p); return p
        except Exception as e:
            print('retry', i, e); await asyncio.sleep(3)
    raise SystemExit('failed ' + str(i))
async def main():
    return [await gen(i, t) for i, (_, t) in enumerate(chs)]
parts = asyncio.run(main())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', '1.4', '-q:a', '9', '-acodec', 'libmp3lame', f'{tmp}/sil.mp3'], check=True)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
lst, t, times = [], 0.0, []
sil = dur(f'{tmp}/sil.mp3')
for (title, _), p in zip(chs, parts):
    times.append((round(t, 1), title)); lst += [p, f'{tmp}/sil.mp3']; t += dur(p) + sil
open(f'{tmp}/list.txt', 'w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in lst[:-1]))
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt', '-ar', '24000', '-ac', '1', '-b:a', '48k', out], check=True)
json.dump(times, open(out + '.json', 'w'), ensure_ascii=False)
print(out, round(dur(out)), 's', len(times), 'chapters')
