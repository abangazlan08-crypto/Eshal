#!/usr/bin/env python3
"""Video 20: Masih relevan simpan emas? (Eza), edited with HyperFrames. Same pipeline as video 13.

Stage 1 (this file, Python + ffmpeg): cut list from the Descript SRT + speech energy, retakes removed,
pauses tightened, graded base video with exact frame counts (A/V sync), word timings in output time.
Stage 2 (this file): writes the HyperFrames project (index.html + scene sub-compositions + captions),
music bed with a ducking lane, and bundled Pixabay SFX. HyperFrames renders the final MP4.

python3 20_masih_relevan.py edl       -> print the cut list / kept text
python3 20_masih_relevan.py base      -> render work/13/proj/assets/base.mp4
python3 20_masih_relevan.py project   -> (re)write the HyperFrames project
"""
import json, os, re, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
WORK = os.path.join(REPO, 'work', '20')
RAW = os.path.join(WORK, 'raw', 'raw.mov')
WAV16 = os.path.join(WORK, 'raw', 'audio16k.wav')
PROJ = os.path.join(WORK, 'proj')
SRT = os.path.join(HERE, '20_assets', 'transcript.srt')
FPS = 30

# ------------------------------------------------------------------ edit decisions (Descript cue numbers)
# Dropped: 10 (stumble "...sebagai- kenapa"; its last "Kenapa" starts the clean take in 11), the retake halves of
# 28-30 (kept 27 + the new ending "dan simpan emas dengan ilmu"; "Harga emas kita tak boleh kawal" + the clean
# "tetapi disiplin menyimpan..." take), and the first "Bagi saya" of 33.
KEEP = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31,
        32, 33, 34, 35]
OVERRIDE = {11: dict(s=56.1, text='Kenapa institusi besar masih menjadikan emas sebahagian daripada rizab mereka?'),
            7: dict(text='dunia membeli sebanyak 863 tan emas.'),
            9: dict(text='2010 hingga 2021 hanyalah sekitar 473 tan.'),
            17: dict(text='Beliau mengambil masa 6 tahun untuk kumpul 100'),
            21: dict(text='Bayangkan 6 tahun menyimpan bukan sehari dua, bukan beli terus 100 gram.'),
            28: dict(s=143.6, text='dan simpan emas dengan ilmu.'),
            29: dict(e=148.4, text='Harga emas kita tak boleh kawal,'),
            30: dict(s=154.85, text='tetapi disiplin menyimpan, perancangan kewangan dan'),
            33: dict(s=171.6, text='Bagi saya, masih relevan sebagai salah satu'),
            35: dict(text='asalkan kita tahu apa yang kita buat.')}
SKIP = []
MAX_GAP = 0.30     # pauses longer than this are cut
PAD = 0.08         # speech padding kept on each side of a cut


def parse_srt(path):
    cues = {}
    for blk in open(path, encoding='utf-8').read().strip().split('\n\n'):
        ln = blk.strip().split('\n')
        n = int(ln[0])
        a, b = ln[1].split(' --> ')
        ts = lambda s: sum(float(x) * m for x, m in zip(s.replace(',', '.').split(':'), (3600, 60, 1)))
        cues[n] = dict(n=n, s=ts(a), e=ts(b), text=' '.join(ln[2:]))
    return cues


def speech_regions():
    w = wave.open(WAV16)
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    hop = 160
    n = len(x) // hop
    e = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1))
    db = 20 * np.log10(e + 1e-6)
    floor = np.percentile(db, 10)
    thr, thr_low = floor + 14, floor + 7
    sp = db > thr
    regs, i = [], 0
    while i < n:
        if sp[i]:
            j = i
            while j < n and (sp[j] or sp[j:j + 15].any()):
                j += 1
            if j - i >= 8:
                # follow a soft word ending (e.g. the trailing "-rah" of "murah") down to near-silence, but stop
                # at a new onset (energy rising back over the speech threshold); likewise for soft onsets
                e = j
                while e < min(n - 10, j + 45) and db[e:e + 6].max() > thr_low and db[e] <= thr:
                    e += 1
                s0 = i
                while s0 > max(10, i - 15) and db[s0 - 6:s0].max() > thr_low and db[s0 - 1] <= thr:
                    s0 -= 1
                regs.append((i * 0.01, j * 0.01, s0 * 0.01, e * 0.01))
            i = j
        else:
            i += 1
    return regs


SYL = {'863': 8, '473': 8, '2010': 4, '2021': 5, '2025': 5, '100': 3, '6': 2, 'Rinawati': 4, 'World': 1, 'Gold': 1, 'Council': 2, 'Public': 2, 'follow': 2, '2026': 6, '26': 5, '6.3%': 5, '24': 5, '2,435': 10, '5.3%': 5, '675': 8, '17': 3, '6%': 3}


def syl(w):
    w = w.strip('.,?!…-')
    return SYL.get(w, max(1, len(re.findall(r'[aeiouAEIOU]+', w))))


def build():
    cues, regs = parse_srt(SRT), speech_regions()
    pieces, words = [], []          # pieces: source (a, b) with speech; words: per cue
    for n in KEEP:
        c = dict(cues[n]); c.update(OVERRIDE.get(n, {}))
        hit = [g for g in regs if g[1] > c['s'] - 0.06 and g[0] < c['e'] + 0.12]
        hit = [g for g in hit if min(g[1], c['e'] + 0.12) - max(g[0], c['s'] - 0.06) > 0.05]
        cut = []
        for a, b, ae, be in hit:                    # subtract SKIP intervals (may split one region in two)
            parts = [(a, b, ae, be)]
            for x0, x1 in SKIP:
                nxt = []
                for pa, pb, pae, pbe in parts:
                    if pb <= x0 or pa >= x1:
                        nxt.append((pa, pb, pae, pbe)); continue
                    if pa < x0:
                        nxt.append((pa, x0, pae, x0))
                    if pb > x1:
                        nxt.append((x1, pb, x1, pbe))
                parts = nxt
            cut += [q for q in parts if min(q[1], c['e'] + 0.12) - max(q[0], c['s'] - 0.06) > 0.05]
        hit = cut
        r = [(max(a, c['s'] - 0.06), min(b, c['e'] + 0.12)) for a, b, _, _ in hit]
        ext = [(max(ae, c['s'] - 0.25), min(be, c['e'] + 0.45)) for _, _, ae, be in hit]
        if not r:
            raise SystemExit(f'no speech in cue {n}')
        pieces.append(dict(n=n, regs=r, ext=ext, text=c['text']))
        toks = c['text'].split()
        wts = np.array([syl(t) for t in toks], float)
        tot = sum(b - a for a, b in r)
        cum = np.concatenate([[0], np.cumsum(wts)]) / wts.sum() * tot

        def sp2t(x):
            for a, b in r:
                if x <= b - a + 1e-9:
                    return a + x
                x -= b - a
            return r[-1][1]
        for i, t in enumerate(toks):
            words.append(dict(cue=n, w=t, s=sp2t(cum[i] + 1e-4), e=sp2t(cum[i + 1])))
    # flatten speech regions -> keep ranges, merging short gaps
    # merge on the core speech regions; then let each cut point follow the word's soft tail/onset
    allr = [(a, b, ae, be) for p in pieces for (a, b), (ae, be) in zip(p['regs'], p['ext'])]
    segs = []
    for a, b, ae, be in allr:
        lo, hi = min(a - PAD, ae - 0.03), max(b + PAD, be + 0.08)
        if segs and a - (segs[-1][2] + PAD) <= MAX_GAP and a > segs[-1][0]:
            segs[-1][1] = max(segs[-1][1], hi)
            segs[-1][2] = max(segs[-1][2], b)
        else:
            segs.append([lo, hi, b])
    segs = [s_[:2] for s_ in segs]
    for k in range(len(segs) - 1):        # tails must never run into the next kept piece
        if segs[k][1] > segs[k + 1][0] and segs[k][0] < segs[k + 1][0]:
            mid = (segs[k][1] + segs[k + 1][0]) / 2
            segs[k][1], segs[k + 1][0] = mid, mid
    # snap to the frame grid
    segs = [(round(a * FPS) / FPS, round(b * FPS) / FPS) for a, b in segs]
    offs, t = [], 0.0
    for a, b in segs:
        offs.append(t); t += b - a

    def s2o(x):
        for (a, b), o in zip(segs, offs):          # containment first: kept pieces may be out of source order
            if a - 1e-6 <= x <= b + 1e-6:
                return o + x - a
        near = min(zip(segs, offs), key=lambda so: min(abs(x - so[0][0]), abs(x - so[0][1])))
        (a, b), o = near
        return o if x < a else o + b - a
    for w in words:
        w['os'], w['oe'] = round(s2o(w['s']), 3), round(s2o(w['e']), 3)
    return segs, words, t, pieces


def _clean(buf):
    from clean_hijab import clean
    return clean(np.frombuffer(buf, np.uint8).reshape(1920, 1080, 3)).tobytes()


def clean_pass(src, dst):
    import multiprocessing as mp
    sys.path.insert(0, os.path.join(HERE, '20_assets'))
    fsz = 1920 * 1080 * 3
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                           stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920',
                            '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast',
                            '-pix_fmt', 'yuv420p', dst], stdin=subprocess.PIPE)

    def frames():
        while True:
            b = dec.stdout.read(fsz)
            if len(b) < fsz:
                return
            yield b
    with mp.Pool(4) as pool:
        for i, out in enumerate(pool.imap(_clean, frames(), chunksize=4)):
            enc.stdin.write(out)
    enc.stdin.close(); enc.wait(); dec.wait()
    print('cleaned frames', i + 1)


def render_base(segs):
    os.makedirs(os.path.join(PROJ, 'assets'), exist_ok=True)
    tmp = os.path.join(WORK, 'segs'); os.makedirs(tmp, exist_ok=True)
    grade = ("eq=contrast=1.05:saturation=1.06:gamma=0.98,"
             "colorbalance=rm=0.02:gm=0.005:bm=-0.02:rh=0.01:bh=-0.01,unsharp=5:5:0.3")
    parts = []
    for i, (a, b) in enumerate(segs):
        n = int(round((b - a) * FPS))
        p = os.path.join(tmp, f's{i:03d}.mov')
        af = (f"aresample=48000,apad,atrim=end_sample={int(round(n / FPS * 48000))},"
              f"afade=t=in:d=0.025,afade=t=out:st={n / FPS - 0.025:.3f}:d=0.025")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.4f}', '-t', f'{b - a + 0.3:.4f}', '-i', RAW,
                        '-filter_complex', f"[0:v]fps={FPS},{grade},format=yuv420p,trim=end_frame={n},"
                        f"setpts=PTS-STARTPTS[v];[0:a]{af}[au]", '-map', '[v]', '-map', '[au]',
                        '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-c:a', 'pcm_s16le', '-ac', '2',
                        '-video_track_timescale', '30000', p], check=True)
        parts.append(p)
    lst = os.path.join(tmp, 'list.txt')
    open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    cat = os.path.join(tmp, 'cat.mov')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', cat], check=True)
    # hijab cleanup (light smudges on the black hijab) on every frame, in parallel
    clean_mov = os.path.join(tmp, 'clean.mov')
    clean_pass(cat, clean_mov)
    # voice polish: rumble cut, gentle presence, level; keyframe every second so seeking never freezes
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', clean_mov, '-i', cat, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium',
                    '-g', str(FPS), '-pix_fmt', 'yuv420p',
                    '-af', 'highpass=f=80,equalizer=f=3000:t=q:w=1:g=2,loudnorm=I=-16:TP=-1.5:LRA=9',
                    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart',
                    os.path.join(PROJ, 'assets', 'base.mp4')], check=True)


if __name__ == '__main__':
    segs, words, total, pieces = build()
    os.makedirs(PROJ, exist_ok=True)
    json.dump(dict(segs=segs, words=words, total=total), open(os.path.join(WORK, 'edl.json'), 'w'), indent=1)
    if 'regions' in sys.argv:
        for a, b, ae, be in speech_regions():
            print(f'{a:7.2f} {b:7.2f}  ext {ae:7.2f} {be:7.2f}')
    if 'edl' in sys.argv:
        for p in pieces:
            ws = [w for w in words if w['cue'] == p['n']]
            print(f"{ws[0]['os']:7.2f}  [{p['n']:2d}] {p['text']}")
        print(f'segments {len(segs)}, total {total:.2f}s')
    if 'base' in sys.argv:
        render_base(segs)
    if 'project' in sys.argv:
        import importlib.util
        spec = importlib.util.spec_from_file_location('hf13', os.path.join(HERE, '20_assets', 'hf_project.py'))
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        m.write_project(PROJ, words, total)
