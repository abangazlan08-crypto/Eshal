"""HyperFrames project for video 20 (Masih relevan simpan emas?). Look: "Scrapbook" (new, unlike videos 1-19).

Asked to feel natural / human-edited, not templated: no panels, grids or glow. Paper notes stuck on the wall with
masking tape, handwritten (Caveat) annotations drawn on with a pen stroke, a rubber stamp, real photos as taped prints.
  * FULL   - talking head fills the frame; notes sit on the wall above the head (y 176-380).
  * SHRINK - the camera becomes a taped photo of itself (face whole, x 300-780, y 185-737) on a sage paper desk, and the
             chart / photos / checklist sit on the desk below (y 790-1205). Captions turn ink-coloured there.
Captions: plain Plus Jakarta Sans, phrase by phrase, a few key words tinted -- what a person would do in CapCut.
TikTok + Reels safe zones: nothing above y 168, words above y 1335, nothing at x > 940 for y 760-1520.
"""
import importlib.util, json, os, shutil, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('hf13', os.path.join(HERE, '..', '13_assets', 'hf_project.py'))
H13 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(H13)
Words, blur_in, blur_out, sfx_len = H13.Words, H13.blur_in, H13.blur_out, H13.sfx_len

W, H = 1080, 1920
OUTRO = 3.2
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
SFX_DIR = os.path.join(REPO, 'work', '13', 'hf', 'node_modules', 'hyperframes', 'dist', 'skills', 'media-use', 'audio', 'assets', 'sfx')
MUSIC_SRC = os.path.join(REPO, 'work', '13', 'music', 'acoustic.m4a')     # approved "Positive Hopeful Acoustic"
INK, GOLD, RED, GREEN = '#1F2A24', '#A8761A', '#B23A2E', '#2F6B4F'
# SHRINK: source window x 170-970, y 340-1260 shown at 0.6 -> card x 300-780, y 185-737
SW = dict(x0=170, y0=340, x1=970, y1=1260, s=0.6, left=300, top=185)

FONTS = """
    @import url('https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=block');"""

CSS = FONTS + f"""
    .paper {{ position: absolute; background: #FFFDF7; border-radius: 3px;
             box-shadow: 0 14px 30px rgba(30,40,30,.20), 0 2px 5px rgba(30,40,30,.12); }}
    .tape {{ position: absolute; width: 118px; height: 34px; background: rgba(236,224,186,.82);
            box-shadow: 0 1px 2px rgba(0,0,0,.08); }}
    .hand {{ font-family: 'Caveat', cursive; font-weight: 700; color: {INK}; }}
    .sans {{ font-family: 'Plus Jakarta Sans', sans-serif; color: {INK}; }}
    .gold {{ color: {GOLD}; }} .red {{ color: {RED}; }} .green {{ color: {GREEN}; }}
    .stamp {{ position: absolute; padding: 8px 26px; border: 6px solid {RED}; border-radius: 12px; color: {RED};
             font: 800 64px/1 'Plus Jakarta Sans', sans-serif; letter-spacing: 3px; opacity: .9; mix-blend-mode: multiply; }}
    svg.pen {{ position: absolute; overflow: visible; }}
    svg.pen path {{ fill: none; stroke-linecap: round; stroke-linejoin: round; }}
"""


def scene(cid, css, html, js):
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; overflow: visible; }}
{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
{html}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""


def hide(*sels):
    return f"    tl.set({json.dumps(list(sels))}, {{opacity: 0}}, 0);\n"


def drop(sel, t, rot=0.0, d=0.55):
    """a note / print being placed: slight overshoot, settles at its rotation"""
    return (f"    tl.fromTo('{sel}', {{opacity: 0, y: -26, scale: 1.05, rotation: {rot - 3}}}, "
            f"{{opacity: 1, y: 0, scale: 1, rotation: {rot}, duration: {d}, ease: 'back.out(1.3)'}}, {t:.3f});\n")


def lift(sel, t, d=0.3):
    return f"    tl.to('{sel}', {{opacity: 0, y: -18, duration: {d}, ease: 'power2.in'}}, {t:.3f});\n"


def write_in(sel, t, d=0.5):
    """handwriting appears left to right"""
    return (f"    tl.fromTo('{sel}', {{opacity: 1, clipPath: 'inset(-20% 100% -20% 0%)'}}, "
            f"{{opacity: 1, clipPath: 'inset(-20% -5% -20% 0%)', duration: {d}, ease: 'power1.inOut'}}, {t:.3f});\n")


def draw(sel, t, d=0.45):
    return (f"    tl.fromTo('{sel}', {{strokeDashoffset: 1}}, {{strokeDashoffset: 0, duration: {d}, ease: 'power2.inOut'}}, {t:.3f});\n")


def pen(pid, d, color, w=7, box='left:0;top:0;width:10px;height:10px'):
    return (f"<svg class='pen' style='{box}'><path id='{pid}' d='{d}' pathLength='1' stroke='{color}' stroke-width='{w}' "
            f"stroke-dasharray='1' stroke-dashoffset='1'/></svg>")


def stamp(sel, t, rot=-6):
    return (f"    tl.fromTo('{sel}', {{opacity: 0, scale: 1.7, rotation: {rot - 6}}}, "
            f"{{opacity: .9, scale: 1, rotation: {rot}, duration: .2, ease: 'power4.in'}}, {t:.3f});\n")


def count(sel, a, b, t, d, suffix=''):
    return (f"    (() => {{ const o = {{v: {a}}}; tl.to(o, {{v: {b}, duration: {d}, ease: 'power2.out', onUpdate: () => "
            f"{{ document.querySelector('{sel}').textContent = Math.round(o.v) + '{suffix}'; }}}}, {t:.3f}); }})();\n")


def build(T, total):
    S, shrink = [], []
    c = T.cue

    # A FULL: hook -- the question, the answer stamp, "faham tujuan" ------------------------------------
    t0, t1 = 0.0, c(5) - 0.4
    zig = 'M0 60 L70 20 L130 70 L200 10 L260 80 L330 30 L400 90 L470 25 L540 70'
    html = f"""
      <div id="a-z" style="position:absolute;left:250px;top:190px;width:600px;height:150px">
        <div class="hand gold" style="position:absolute;left:0;top:-6px;font-size:44px">harga emas&hellip;</div>
        {pen('a-zp', zig, GOLD, 8, 'left:30px;top:56px;width:540px;height:100px')}</div>
      <div id="a-q" class="paper" style="left:150px;top:200px;width:780px;height:150px">
        <div class="tape" style="left:-30px;top:-12px;transform:rotate(-28deg)"></div><div class="tape" style="right:-30px;top:-12px;transform:rotate(26deg)"></div>
        <div class="sans" style="position:absolute;left:0;right:0;top:30px;text-align:center;font-weight:800;font-size:58px;line-height:1.0">Masih <span class="gold">relevan</span> ke<br><span style="font-size:46px;font-weight:700">nak simpan emas?</span></div></div>
      <div id="a-s" class="stamp" style="left:300px;top:220px">MASIH RELEVAN</div>
      <div id="a-t" style="position:absolute;left:170px;top:192px;width:740px;text-align:center">
        <div id="a-tw" class="hand" style="font-size:66px">&hellip;tapi faham <span class="gold">tujuan</span> dulu</div>
        {pen('a-tu', 'M0 8 C80 0 160 14 250 4', GOLD, 7, 'left:440px;top:84px;width:260px;height:20px')}</div>"""
    js = (hide('#a-q', '#a-s', '#a-t') + "    tl.set('#a-z', {opacity: 1}, 0);\n"
          + draw('#a-zp', T.t(1, 'turun') - 0.3, 1.4) + lift('#a-z', T.t(2, 'masih') - 0.5)
          + drop('#a-q', T.t(2, 'masih') - 0.25, -1.5) + lift('#a-q', c(3) + 0.05, 0.25) + stamp('#a-s', c(3) + 0.35, -7)
          + lift('#a-s', c(4) - 0.35)
          + "    tl.set('#a-t', {opacity: 1}, 0.001);\n    tl.set('#a-tw', {clipPath: 'inset(-20% 100% -20% 0%)'}, 0);\n"
          + write_in('#a-tw', c(4) - 0.1, 0.9) + draw('#a-tu', T.t(4, 'tujuan'), 0.4) + lift('#a-t', t1 - t0 - 0.35))
    S.append(('sa', t0, t1 - t0, scene('sa', CSS, html, js)))

    # B SHRINK: WGC chart 863 vs 473 -> vault print + three reasons ---------------------------------------
    t0, t1 = c(5) - 0.4, c(14) - 0.3
    shrink.append((t0, t1))
    html = f"""
      <div id="b-n" class="hand" style="position:absolute;left:800px;top:250px;width:230px;font-size:46px;line-height:1.0;transform:rotate(4deg)">cuba tengok<br><span class="gold">fakta ni</span> &darr;</div>
      <div id="b-c" class="paper" style="left:70px;top:800px;width:850px;height:400px">
        <div class="tape" style="left:360px;top:-16px;transform:rotate(-3deg)"></div>
        <div class="sans" style="position:absolute;left:40px;top:34px;font-size:40px;font-weight:800">Belian emas bank pusat dunia</div>
        <div class="sans" style="position:absolute;left:40px;top:86px;font-size:28px;font-weight:600;color:#6b726c">tan setahun</div>
        <div class="sans lab" style="top:150px">2025</div>
        <div class="trk" style="top:146px"><div id="b-b1" class="bar" style="width:520px;background:{GOLD}"></div></div>
        <div id="b-v1" class="sans val" style="top:146px;left:{230 + 520 + 14}px">0</div>
        <div class="sans lab" style="top:250px;line-height:1.05">2010&ndash;2021<br><span style="font-size:24px;color:#6b726c">purata</span></div>
        <div class="trk" style="top:246px"><div id="b-b2" class="bar" style="width:{round(520 * 473 / 863)}px;background:#9BA79C"></div></div>
        <div id="b-v2" class="sans val" style="top:246px;left:{230 + round(520 * 473 / 863) + 14}px">0</div>
        <div id="b-x" class="hand red" style="position:absolute;left:560px;top:236px;font-size:52px;transform:rotate(-4deg)">hampir 2&times; ganda!</div>
        <div class="sans" style="position:absolute;right:30px;bottom:16px;font-size:24px;color:#8a908b;font-weight:600">Sumber: World Gold Council</div></div>
      <div id="b-p" class="paper" style="left:70px;top:792px;width:352px;height:420px;padding:12px;box-sizing:border-box">
        <img src="assets/vault_clip.jpg" style="width:328px;display:block">
        <div class="tape" style="left:118px;top:-16px;transform:rotate(4deg)"></div></div>
      <div id="b-r" style="position:absolute;left:460px;top:800px;width:460px">
        <div class="hand" style="font-size:50px;line-height:1.0">Kenapa bank pusat<br>simpan <span class="gold">emas?</span></div>
        <div id="b-r1" class="rs sans"><b class="green hand">&#10003;</b>Kepelbagaian aset</div>
        <div id="b-r2" class="rs sans"><b class="green hand">&#10003;</b>Lindung risiko ekonomi</div>
        <div id="b-r3" class="rs sans"><b class="green hand">&#10003;</b>Simpan nilai jangka panjang</div></div>
      <div id="b-k" class="hand" style="position:absolute;left:800px;top:260px;width:230px;font-size:42px;line-height:1.0;transform:rotate(4deg)">Bundesbank,<br>Frankfurt</div>"""
    css = CSS + f"""
    .lab {{ position: absolute; left: 40px; width: 180px; font-size: 36px; font-weight: 800; }}
    .trk {{ position: absolute; left: 230px; width: 540px; height: 64px; }}
    .bar {{ height: 64px; border-radius: 4px; transform-origin: 0 50%; }}
    .val {{ position: absolute; font-size: 54px; font-weight: 800; line-height: 64px; }}
    .rs {{ display: flex; align-items: center; gap: 14px; margin-top: 18px; font-size: 34px; font-weight: 700; }}
    .rs b {{ font-size: 54px; line-height: 1; }}"""
    v1, v2 = T.t(7, '863') - t0, T.t(9, '473') - t0
    js = (hide('#b-v1', '#b-v2', '#b-n', '#b-c', '#b-x', '#b-p', '#b-r', '#b-r1', '#b-r2', '#b-r3', '#b-k')
          + "    tl.set(['#b-b1','#b-b2'], {scaleX: 0}, 0);\n"
          + write_in('#b-n', 0.6, 0.6) + "    tl.set('#b-n', {opacity: 1}, 0.6);\n"
          + drop('#b-c', T.t(6, 'menurut') - t0 - 0.3, -1)
          + f"    tl.to('#b-b1', {{scaleX: 1, duration: 1.1, ease: 'power3.out'}}, {v1 - 0.5:.3f});\n" + count('#b-v1', 0, 863, v1 - 0.5, 1.1) + f"    tl.to('#b-v1', {{opacity: 1, duration: .2}}, {v1 - 0.5:.3f});\n"
          + lift('#b-n', T.t(8, 'perbandingan') - t0)
          + f"    tl.to('#b-b2', {{scaleX: 1, duration: 1.0, ease: 'power3.out'}}, {v2 - 0.5:.3f});\n" + count('#b-v2', 0, 473, v2 - 0.5, 1.0) + f"    tl.to('#b-v2', {{opacity: 1, duration: .2}}, {v2 - 0.5:.3f});\n"
          + "    tl.set('#b-x', {opacity: 1}, 0);\n    tl.set('#b-x', {clipPath: 'inset(-20% 100% -20% 0%)'}, 0);\n"
          + write_in('#b-x', v2 + 1.0, 0.7)
          + lift('#b-c', c(11) - t0 - 0.45)
          + drop('#b-p', c(11) - t0 - 0.1, -3) + "    tl.set('#b-k', {opacity: 1}, 0);\n    tl.set('#b-k', {clipPath: 'inset(-20% 100% -20% 0%)'}, 0);\n"
          + write_in('#b-k', c(11) - t0 + 0.5, 0.6)
          + blur_in('#b-r', T.t(11, 'rizab') - t0 - 0.6, 0.4, 10))
    for i, w in enumerate(['kepelbagaian', 'perlindungan', 'simpanan'], 1):
        js += (f"    tl.fromTo('#b-r{i}', {{opacity: 0, x: -20}}, {{opacity: 1, x: 0, duration: .35, ease: 'power2.out'}}, "
               f"{T.t(12 if i < 3 else 13, w) - t0 - 0.15:.3f});\n")
    js += lift('#b-p', t1 - t0 - 0.35) + lift('#b-r', t1 - t0 - 0.35) + lift('#b-k', t1 - t0 - 0.35)
    S.append(('sb', t0, t1 - t0, scene('sb', css, html, js)))

    # C FULL: yes, gold has price risk -> look from another angle ----------------------------------------
    t0, t1 = c(14) - 0.3, c(16) - 0.4
    html = f"""
      <div id="c-a" class="paper" style="left:250px;top:210px;width:580px;height:120px">
        <div class="tape" style="left:230px;top:-16px;transform:rotate(-4deg)"></div>
        <div class="sans" style="position:absolute;left:0;right:0;top:30px;text-align:center;font-size:48px;font-weight:800">Risiko <span class="red">turun naik</span> harga</div></div>
      <div id="c-b" class="hand" style="position:absolute;left:180px;top:200px;width:720px;text-align:center;font-size:72px">tapi lihat dari <span class="gold">sudut berbeza</span>&hellip;</div>"""
    js = (hide('#c-a', '#c-b') + drop('#c-a', T.t(14, 'risiko') - t0 - 0.35, 1.5) + lift('#c-a', c(15) - t0 - 0.3)
          + "    tl.set('#c-b', {opacity: 1}, 0.001);\n    tl.set('#c-b', {clipPath: 'inset(-20% 100% -20% 0%)'}, 0);\n"
          + write_in('#c-b', c(15) - t0 + 0.2, 1.0) + lift('#c-b', t1 - t0 - 0.3))
    S.append(('sc', t0, t1 - t0, scene('sc', CSS, html, js)))

    # D SHRINK: Puan Rinawati -- 6 years, 100 g, a house; then the 6-year strip ----------------------------
    t0, t1 = c(16) - 0.4, c(22) - 0.3
    shrink.append((t0, t1))
    yrs = ''.join(f"<div class='yr'><div id='d-y{i}' class='yf'></div><span class='sans'>Thn {i}</span></div>" for i in range(1, 7))
    house = 'M10 70 L70 18 L130 70 M24 58 L24 120 L116 120 L116 58 M58 120 L58 86 L82 86 L82 120'
    html = f"""
      <div id="d-n" class="hand" style="position:absolute;left:800px;top:250px;width:230px;font-size:46px;line-height:1.0;transform:rotate(4deg)">kisah<br><span class="gold">Puan Rinawati</span></div>
      <div id="d-p" class="paper" style="left:70px;top:786px;width:350px;height:430px;padding:12px;box-sizing:border-box">
        <img src="assets/rinawati.jpg" style="width:326px;display:block">
        <div class="tape" style="left:-24px;top:-6px;transform:rotate(-38deg)"></div><div class="tape" style="right:-24px;bottom:-4px;transform:rotate(-38deg)"></div></div>
      <div id="d-r" style="position:absolute;left:470px;top:800px;width:450px">
        <div id="d-6" class="sans" style="font-size:88px;font-weight:800;line-height:1"><span id="d-6n">0</span> <span style="font-size:48px">tahun</span></div>
        <div id="d-g" style="margin-top:22px">
          <div class="sans" style="font-size:34px;font-weight:700;display:flex;justify-content:space-between;width:430px"><span>kumpul emas</span><span><span id="d-gn">0</span> g</span></div>
          <div style="margin-top:10px;width:430px;height:28px;border-radius:14px;background:#E4E1D6;overflow:hidden"><div id="d-gb" style="width:430px;height:28px;background:{GOLD};transform-origin:0 50%"></div></div>
          <div class="hand" style="font-size:38px;color:#6b726c;margin-top:4px">sedikit demi sedikit</div></div>
        <div id="d-h" style="margin-top:14px;display:flex;align-items:center;gap:18px">
          {pen('d-hp', house, INK, 6, 'position:relative;width:140px;height:124px;flex:none')}
          <div class="sans" style="font-size:36px;font-weight:800;line-height:1.1">bantu bina<br><span class="green">rumah sendiri</span></div></div></div>
      <div id="d-s" style="position:absolute;left:470px;top:820px;width:450px">
        <div class="hand" style="font-size:54px;line-height:1">Bayangkan <span class="gold">6 tahun</span>&hellip;</div>
        <div style="display:flex;gap:10px;margin-top:26px">{yrs}</div>
        <div id="d-no" class="sans" style="position:relative;display:inline-block;margin-top:34px;font-size:40px;font-weight:700;color:#6b726c">beli terus 100 g
          {pen('d-nx', 'M-6 4 L300 4', RED, 6, 'left:0;top:24px;width:300px;height:8px')}</div></div>"""
    css = CSS + f"""
    .yr {{ width: 64px; text-align: center; }}
    .yf {{ width: 64px; height: 64px; border-radius: 8px; border: 3px solid {GOLD}; box-sizing: border-box; background: {GOLD}; }}
    .yr span {{ font-size: 22px; font-weight: 700; color: #6b726c; }}"""
    y6, g100 = T.t(17, '6') - t0, T.t(17, '100') - t0
    js = (hide('#d-n', '#d-p', '#d-r', '#d-6', '#d-g', '#d-h', '#d-s') + "    tl.set('#d-gb', {scaleX: 0}, 0);\n"
          + hide(*[f'#d-y{i}' for i in range(1, 7)])
          + "    tl.set('#d-n', {opacity: 1}, 0.5);\n    tl.set('#d-n', {clipPath: 'inset(-20% 100% -20% 0%)'}, 0);\n"
          + write_in('#d-n', 0.5, 0.7)
          + drop('#d-p', T.t(16, 'rinawati') - t0 - 0.2, -3) + "    tl.set('#d-r', {opacity: 1}, 0);\n"
          + blur_in('#d-6', y6 - 0.4, 0.4, 12) + count('#d-6n', 0, 6, y6 - 0.3, 0.6)
          + blur_in('#d-g', g100 - 0.5, 0.4, 12)
          + f"    tl.to('#d-gb', {{scaleX: 1, duration: {T.t(18, 'sedikit', 1, end=True) - g100 + 0.4:.2f}, ease: 'steps(10)'}}, {g100 - 0.3:.3f});\n"
          + count('#d-gn', 0, 100, g100 - 0.3, T.t(18, 'sedikit', 1, end=True) - g100 + 0.4)
          + blur_in('#d-h', c(19) - t0, 0.4, 12) + draw('#d-hp', T.t(20, 'membina') - t0 - 0.2, 0.9)
          + lift('#d-r', c(21) - t0 - 0.4) + lift('#d-n', c(21) - t0 - 0.4)
          + blur_in('#d-s', c(21) - t0 - 0.1, 0.4, 12))
    yb = T.t(21, '6') - t0
    for i in range(1, 7):
        js += f"    tl.to('#d-y{i}', {{opacity: 1, duration: .12}}, {yb + (i - 1) * 0.22:.3f});\n"
    js += draw('#d-nx', T.t(21, 'terus') - t0, 0.35) + lift('#d-p', t1 - t0 - 0.35) + lift('#d-s', t1 - t0 - 0.35)
    S.append(('sd', t0, t1 - t0, scene('sd', css, html, js)))

    # E FULL: the goal is not guessing tomorrow's price ----------------------------------------------------
    t0, t1 = c(22) - 0.3, c(25) - 0.4
    html = f"""
      <div id="e-a" class="hand" style="position:absolute;left:170px;top:186px;width:740px;text-align:center;font-size:60px;line-height:1.0">
        <span style="position:relative;display:inline-block;color:#6b726c">meneka harga esok
          {pen('e-ax', 'M-10 10 C120 -2 300 18 450 6', RED, 7, 'left:0;top:34px;width:450px;height:20px')}</span><br>
        <span id="e-b" style="display:inline-block">&#10003; bina aset <span class="gold">berdisiplin</span></span></div>"""
    js = (hide('#e-a', '#e-b') + blur_in('#e-a', T.t(23, 'meneka') - t0 - 0.4, 0.4, 10) + draw('#e-ax', T.t(23, 'bukan') - t0 + 0.9, 0.4)
          + "    tl.set('#e-b', {clipPath: 'inset(-20% 100% -20% 0%)'}, 0);\n" + "    tl.set('#e-b', {opacity: 1}, 0.001);\n"
          + write_in('#e-b', T.t(24, 'membina') - t0, 0.8) + lift('#e-a', t1 - t0 - 0.3))
    S.append(('se', t0, t1 - t0, scene('se', CSS, html, js)))

    # F SHRINK: before you keep gold -- notebook checklist -----------------------------------------------
    t0, t1 = c(25) - 0.4, c(29) - 0.3
    shrink.append((t0, t1))
    rows = [('f-1', RED, '&#10007;', 'Guna duit kecemasan', (25, 'kecemasan')),
            ('f-2', RED, '&#10007;', 'Berhutang nak beli emas', (26, 'berhutang')),
            ('f-3', GREEN, '&#10003;', 'Ikut kemampuan sendiri', (27, 'kemampuan')),
            ('f-4', GREEN, '&#10003;', 'Faham spread &amp; risiko', (27, 'spread')),
            ('f-5', GREEN, '&#10003;', 'Simpan emas dengan ilmu', (28, 'ilmu'))]
    items = ''.join(f"<div id='{i}' class='li'><b class='hand' style='color:{col}'>{m}</b><span class='sans'>{txt}</span></div>"
                    for i, col, m, txt, _ in rows)
    html = f"""
      <div id="f-n" class="hand" style="position:absolute;left:800px;top:250px;width:230px;font-size:46px;line-height:1.0;transform:rotate(4deg)">sebelum<br><span class="gold">simpan emas</span></div>
      <div id="f-p" class="paper" style="left:70px;top:790px;width:850px;height:420px;
           background-image:repeating-linear-gradient(#FFFDF7 0 69px, #D9E3EC 69px 71px);background-position:0 26px">
        <div style="position:absolute;left:84px;top:0;bottom:0;width:2px;background:rgba(178,58,46,.35)"></div>
        <div class="tape" style="left:370px;top:-16px;transform:rotate(3deg)"></div>
        <div style="position:absolute;left:30px;top:40px">{items}</div></div>"""
    css = CSS + """
    .li { height: 70px; display: flex; align-items: center; gap: 30px; }
    .li b { width: 40px; font-size: 60px; line-height: 1; text-align: center; }
    .li .sans { font-size: 40px; font-weight: 700; }"""
    js = (hide('#f-n', '#f-p', *[r[0] for r in rows]) + "    tl.set('#f-n', {opacity: 1}, 0.5);\n"
          + "    tl.set('#f-n', {clipPath: 'inset(-20% 100% -20% 0%)'}, 0);\n" + write_in('#f-n', 0.5, 0.7)
          + drop('#f-p', 0.25, -0.8))
    for i, _, _, _, (cu, w) in rows:
        js += f"    tl.fromTo('#{i}', {{opacity: 0, x: -16}}, {{opacity: 1, x: 0, duration: .3, ease: 'power2.out'}}, {T.t(cu, w) - t0 - 0.35:.3f});\n"
    js += lift('#f-p', t1 - t0 - 0.35) + lift('#f-n', t1 - t0 - 0.35)
    S.append(('sf', t0, t1 - t0, scene('sf', css, html, js)))

    # G FULL: out of our control vs in our control ---------------------------------------------------------
    t0, t1 = c(29) - 0.3, c(32) - 0.4
    html = f"""
      <div id="g-a" class="paper" style="left:70px;top:196px;width:330px;height:170px">
        <div class="tape" style="left:100px;top:-16px;transform:rotate(-5deg)"></div>
        <div class="hand" style="position:absolute;left:0;right:0;top:14px;text-align:center;font-size:40px;color:#6b726c">luar kawalan</div>
        <div class="sans" style="position:absolute;left:0;right:0;top:72px;text-align:center;font-size:48px;font-weight:800" >Harga <span class="red">emas</span></div></div>
      <div id="g-b" class="paper" style="left:430px;top:196px;width:500px;height:170px">
        <div class="tape" style="left:190px;top:-16px;transform:rotate(4deg)"></div>
        <div class="hand" style="position:absolute;left:0;right:0;top:14px;text-align:center;font-size:40px;color:{GREEN}">dalam kawalan kita</div>
        <div style="position:absolute;left:0;right:0;top:74px;text-align:center;font-size:36px;font-weight:800" class="sans">
          <span id="g-1">Disiplin</span> <span id="g-2">&middot; Perancangan</span> <span id="g-3">&middot; Matlamat</span></div></div>"""
    js = (hide('#g-a', '#g-b', '#g-1', '#g-2', '#g-3') + drop('#g-a', T.t(29, 'harga') - t0 - 0.3, -2)
          + drop('#g-b', T.t(30, 'disiplin') - t0 - 0.45, 1.5))
    for i, (cu, w) in enumerate([(30, 'disiplin'), (30, 'perancangan'), (31, 'matlamat')], 1):
        js += f"    tl.fromTo('#g-{i}', {{opacity: 0, y: 8}}, {{opacity: 1, y: 0, duration: .25}}, {T.t(cu, w) - t0 - 0.1:.3f});\n"
    js += lift('#g-a', t1 - t0 - 0.3) + lift('#g-b', t1 - t0 - 0.3)
    S.append(('sg', t0, t1 - t0, scene('sg', CSS, html, js)))

    # H FULL: so -- still relevant? stamp again + "asalkan tahu apa yang kita buat" --------------------------
    t0, t1 = c(32) - 0.4, total
    html = f"""
      <div id="h-q" class="paper" style="left:150px;top:200px;width:780px;height:120px">
        <div class="tape" style="left:-30px;top:-12px;transform:rotate(-28deg)"></div><div class="tape" style="right:-30px;top:-12px;transform:rotate(26deg)"></div>
        <div class="sans" style="position:absolute;left:0;right:0;top:30px;text-align:center;font-weight:800;font-size:54px">Masih <span class="gold">relevan?</span></div></div>
      <div id="h-s" class="stamp" style="left:300px;top:200px">MASIH RELEVAN</div>
      <div id="h-j" class="hand" style="position:absolute;left:140px;top:330px;font-size:50px;transform:rotate(-3deg)">aset <span class="gold">jangka panjang</span></div>
      <div id="h-t" class="hand" style="position:absolute;left:110px;top:196px;width:860px;text-align:center;font-size:60px;white-space:nowrap">
        <span id="h-tw">asalkan kita <span class="gold">tahu</span> apa yang kita buat</span>
        {pen('h-tu', 'M0 8 C120 0 240 14 360 4', GOLD, 7, 'left:250px;top:80px;width:360px;height:20px')}</div>"""
    js = (hide('#h-q', '#h-s', '#h-j', '#h-t') + drop('#h-q', 0.3, -1.5)
          + lift('#h-q', T.t(33, 'relevan') - t0 - 0.3, 0.25) + stamp('#h-s', T.t(33, 'relevan') - t0, -7)
          + "    tl.set('#h-j', {opacity: 1}, 0);\n    tl.set('#h-j', {clipPath: 'inset(-20% 100% -20% 0%)'}, 0);\n"
          + write_in('#h-j', T.t(34, 'jangka') - t0 - 0.2, 0.7)
          + lift('#h-s', c(35) - t0 - 0.35) + lift('#h-j', c(35) - t0 - 0.35)
          + "    tl.set('#h-t', {opacity: 1}, 0.001);\n    tl.set('#h-tw', {clipPath: 'inset(-20% 100% -20% 0%)'}, 0);\n"
          + write_in('#h-tw', c(35) - t0 - 0.05, 1.1) + draw('#h-tu', T.t(35, 'tahu') - t0 + 0.6, 0.5))
    S.append(('sh', t0, t1 - t0, scene('sh', CSS, html, js)))
    return S, shrink


KEYWORDS = {'relevan', 'relevan?', 'relevankah', 'tujuan', '2025', '863', '473', 'world', 'gold', 'council', 'rizab', 'risiko',
            'rinawati', '6', '100', 'rumah', 'berdisiplin', 'kecemasan', 'berhutang', 'kemampuan', 'spread', 'ilmu',
            'disiplin', 'perancangan', 'matlamat', 'kawalan', 'jangka', 'panjang', 'tahu'}


def caption_scene(words, total):
    groups, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        if (len(cur) >= 5 or nxt is None or nxt['cue'] != w['cue'] or w['w'][-1] in '.,?!' or nxt['os'] - w['oe'] > 0.25):
            groups.append(cur); cur = []
    html, js = [], []
    for gi, g in enumerate(groups):
        spans = ' '.join(f"<span class='{'kw' if w['w'].strip('.,?!').lower() in KEYWORDS else ''}'>{w['w']}</span>" for w in g)
        html.append(f"    <div id='cg{gi}' class='cg'><div class='cin'>{spans}</div></div>")
        a = max(0.0, g[0]['os'] - 0.08)
        b = min(g[-1]['oe'] + 0.35, groups[gi + 1][0]['os'] - 0.08 if gi + 1 < len(groups) else total)
        js.append(f"    tl.set('#cg{gi}', {{opacity: 1, visibility: 'visible'}}, {a:.3f});")
        js.append(f"    tl.fromTo('#cg{gi} .cin', {{opacity: 0, y: 6}}, {{opacity: 1, y: 0, duration: .15, ease: 'power2.out'}}, {a:.3f});")
        js.append(f"    tl.set('#cg{gi}', {{opacity: 0, visibility: 'hidden'}}, {b:.3f});")
    css = FONTS + """
    .cg { position: absolute; left: 60px; width: 860px; top: 1236px; text-align: center; opacity: 0; visibility: hidden; }
    .cin { display: inline-block; font: 700 46px/1.25 'Plus Jakarta Sans', sans-serif; color: var(--capc, #FFFFFF);
           text-shadow: var(--caps, 0 2px 3px rgba(0,0,0,.55), 0 0 14px rgba(0,0,0,.35)); }
    .cin .kw { color: var(--capk, #FFE08A); }"""
    return scene('captions', css, '\n'.join(html), '\n'.join(js))


def outro_scene():
    css = FONTS + """
    #o-bg { position: absolute; inset: 0; background: #DFE4D8; }
    #o-card { position: absolute; left: 290px; top: 600px; width: 500px; height: 560px; background: #FFFDF7; border-radius: 3px;
              box-shadow: 0 14px 30px rgba(30,40,30,.2); }
    #o-logo { position: absolute; left: 90px; top: 70px; width: 320px; }
    #o-t { position: absolute; left: 0; right: 0; top: 420px; text-align: center; font: 700 64px 'Caveat', cursive; color: #1F2A24; }
    .tape { position: absolute; width: 118px; height: 34px; background: rgba(236,224,186,.82); }"""
    html = """<div id="o-bg"></div><div id="o-card"><div class="tape" style="left:190px;top:-16px;transform:rotate(-3deg)"></div>
      <img id="o-logo" src="assets/logo.png"><div id="o-t">Azlan &amp; Eza</div></div>"""
    js = ("    tl.fromTo('#o-bg', {opacity: 0}, {opacity: 1, duration: .35}, 0);\n"
          + drop('#o-card', 0.25, -2, 0.6) + write_in('#o-t', 0.8, 0.7)
          + f"    tl.to('#root', {{opacity: 0, duration: .45, ease: 'power2.in'}}, {OUTRO - 0.5:.2f});\n")
    return scene('outro', css, html, js)


def css_initial(src):
    import re
    rules = []
    for m in re.finditer(r'tl\.set\((\[[^\]]*\]), \{opacity: 0\}, 0\);', src):
        sels = json.loads(m.group(1))
        rules.append(f"    {', '.join(sels)} {{ opacity: 0; }}")
    return src.replace('  </style>', '\n'.join(rules) + '\n  </style>', 1)


def write_project(proj, words, total):
    T = Words(words)
    a = os.path.join(proj, 'assets'); comp = os.path.join(proj, 'compositions')
    os.makedirs(comp, exist_ok=True)
    for src in (('13', 'proj', 'assets', 'gsap.min.js'), ('19', 'proj', 'assets', 'logo.png'),
                ('20', 'img', 'vault_clip.jpg'), ('20', 'img', 'rinawati.jpg')):
        shutil.copy(os.path.join(REPO, 'work', *src), a)
    for f in ('whoosh-short', 'whoosh', 'pop', 'click-soft', 'impact-bass-1', 'chime', 'sparkle'):
        shutil.copy(os.path.join(SFX_DIR, f + '.mp3'), os.path.join(a, f'sfx-{f}.mp3'))
    dur = round(total + OUTRO, 3)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', MUSIC_SRC, '-ss', '20', '-i', MUSIC_SRC, '-filter_complex',
                    '[0:a][1:a]acrossfade=d=4:c1=tri:c2=tri[m]', '-map', '[m]', '-t', str(dur + 1), '-c:a', 'aac', '-b:a', '192k',
                    os.path.join(a, 'music-bed.m4a')], check=True)
    scenes, shrink = build(T, total)
    for sid, st, du, src in scenes:
        open(os.path.join(comp, f'{sid}.html'), 'w').write(css_initial(src))
    open(os.path.join(comp, 'captions.html'), 'w').write(caption_scene(words, total))
    open(os.path.join(comp, 'outro.html'), 'w').write(outro_scene())

    speech, cur = [], None
    for w in words:
        if cur and w['os'] - cur[1] < 0.6:
            cur[1] = w['oe']
        else:
            if cur: speech.append(tuple(cur))
            cur = [w['os'], w['oe']]
    speech.append(tuple(cur))
    pts, t = [{'t': 0, 'v': 0.28}], 0
    for a0, b0 in speech:
        pts += [{'t': round(max(0, a0 - 0.25), 3), 'v': 0.28 if a0 - t > 0.9 else 0.12}, {'t': round(a0, 3), 'v': 0.12}, {'t': round(b0, 3), 'v': 0.12}]
        t = b0
    pts += [{'t': round(total, 3), 'v': 0.12}, {'t': round(total + 0.6, 3), 'v': 0.45}]
    lane = []
    for p in sorted(pts, key=lambda p: p['t']):
        if lane and p['t'] - lane[-1]['t'] < 0.05:
            lane[-1] = p
        else:
            lane.append(p)

    c = T.cue
    sfx = [('pop', T.t(2, 'masih') - 0.2, .3), ('impact-bass-1', c(3) + 0.38, .35), ('pop', T.t(14, 'risiko') - 0.3, .25),
           ('chime', T.t(7, '863') - 0.4, .25), ('click-soft', T.t(9, '473') - 0.4, .5), ('pop', c(11) - 0.05, .3),
           ('pop', T.t(16, 'rinawati') - 0.15, .3), ('sparkle', T.t(20, 'rumah') - 0.2, .25), ('click-soft', T.t(21, 'terus'), .5),
           ('pop', T.t(29, 'harga') - 0.25, .25), ('pop', T.t(30, 'disiplin') - 0.4, .25), ('pop', c(32) - 0.1, .25),
           ('impact-bass-1', T.t(33, 'relevan') + 0.03, .35), ('whoosh', total - 0.15, .35)]
    for cu, w in [(12, 'kepelbagaian'), (12, 'perlindungan'), (13, 'simpanan'), (25, 'kecemasan'), (26, 'berhutang'),
                  (27, 'kemampuan'), (27, 'spread'), (28, 'ilmu')]:
        sfx.append(('click-soft', T.t(cu, w) - 0.35, .45))
    for a0, b0 in shrink:
        sfx += [('whoosh-short', a0, .3), ('whoosh-short', b0, .25)]
    tags, lanes_end = [], []
    for i, (n, t, v) in enumerate(sorted(sfx, key=lambda s: s[1])):
        t = max(0.0, t)
        d = round(min(sfx_len(os.path.join(a, f'sfx-{n}.mp3')), dur - t - 0.01), 3)
        k = next((j for j, e in enumerate(lanes_end) if e <= t), None)
        if k is None:
            lanes_end.append(0); k = len(lanes_end) - 1
        lanes_end[k] = t + d
        tags.append(f'    <audio id="sfx{i}" class="clip" src="assets/sfx-{n}.mp3" data-start="{t:.3f}" data-duration="{d:.3f}" '
                    f'data-track-index="{10 + k}" data-volume="{v}"></audio>')

    # gentle punch-ins in FULL mode only (on the point being made)
    cam = [f"    tl.set('#punch', {{scale: {s}}}, {t:.3f});" for t, s in
           [(0.0, 1.0), (c(3) - 0.03, 1.07), (c(4) - 0.03, 1.0), (c(15) - 0.03, 1.05), (c(23) - 0.03, 1.0),
            (T.t(24, 'membina') - 0.03, 1.05), (c(29) - 0.03, 1.0), (c(30) - 0.03, 1.05), (c(33) - 0.03, 1.08), (c(35) - 0.03, 1.0)]]
    clip_on = f"inset({SW['y0']}px {W - SW['x1']}px {H - SW['y1']}px {SW['x0']}px round 40px)"
    tx, ty = SW['left'] - SW['x0'] * SW['s'], SW['top'] - SW['y0'] * SW['s']
    for a0, b0 in shrink:
        cam += [f"    tl.to('#cam', {{x: {tx:.1f}, y: {ty:.1f}, scale: {SW['s']}, rotation: -1.5, duration: .7, ease: 'power3.inOut'}}, {a0:.3f});",
                f"    tl.to('#camclip', {{clipPath: '{clip_on}', duration: .7, ease: 'power3.inOut'}}, {a0:.3f});",
                f"    tl.set('#punch', {{scale: 1}}, {a0:.3f});",
                f"    tl.to('#tbg', {{opacity: 1, duration: .4}}, {a0:.3f});",
                f"    tl.to('#ctape', {{opacity: 1, duration: .2}}, {a0 + 0.6:.3f});",
                f"    tl.set('#capwrap', {{'--capc': '{INK}', '--caps': 'none', '--capk': '{GOLD}'}}, {a0 + 0.3:.3f});",
                f"    tl.to('#ctape', {{opacity: 0, duration: .15}}, {b0 - 0.05:.3f});",
                f"    tl.to('#cam', {{x: 0, y: 0, scale: 1, rotation: 0, duration: .6, ease: 'power3.inOut'}}, {b0:.3f});",
                f"    tl.to('#camclip', {{clipPath: 'inset(0px 0px 0px 0px round 0px)', duration: .6, ease: 'power3.inOut'}}, {b0:.3f});",
                f"    tl.set('#capwrap', {{'--capc': '#FFFFFF', '--caps': '0 2px 3px rgba(0,0,0,.55), 0 0 14px rgba(0,0,0,.35)', '--capk': '#FFE08A'}}, {b0 + 0.3:.3f});",
                f"    tl.to('#tbg', {{opacity: 0, duration: .3}}, {b0 + 0.35:.3f});"]
    hosts = [f'    <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{st:.3f}" '
             f'data-duration="{du:.3f}" data-track-index="{2 + i % 2}" data-track-kind="graphics" data-width="{W}" data-height="{H}" '
             f'style="z-index: 20"></div>' for i, (sid, st, du, _) in enumerate(scenes)]
    lane_json = json.dumps({'version': 1, 'lanes': [{'target': 'volume', 'points': lane[:500]}]}).replace('"', '&quot;')
    grain = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'>"
             "<feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/>"
             "<feColorMatrix values='0 0 0 0 0.2 0 0 0 0 0.25 0 0 0 0 0.2 0 0 0 .09 0'/></filter>"
             "<rect width='240' height='240' filter='url(%23n)'/></svg>")
    index = f"""<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <script src="assets/gsap.min.js"></script>
  <style>
    html, body {{ margin: 0; padding: 0; background: #DFE4D8; }}
    #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #DFE4D8; }}
    #tbg {{ position: absolute; inset: 0; opacity: 0; z-index: 1; background: #DFE4D8 url("{grain}"); }}
    #cam {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 5; transform-origin: 0 0;
           filter: drop-shadow(0 18px 28px rgba(30,40,30,.28)); }}
    #camclip {{ position: absolute; inset: 0; clip-path: inset(0px 0px 0px 0px round 0px); overflow: hidden; }}
    #punch {{ position: absolute; inset: 0; transform-origin: 560px 800px; }}
    #base {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
    #ctape {{ position: absolute; left: {SW['left'] + 180}px; top: {SW['top'] - 18}px; width: 130px; height: 38px; z-index: 6; opacity: 0;
             background: rgba(236,224,186,.85); transform: rotate(-4deg); box-shadow: 0 1px 2px rgba(0,0,0,.08); }}
    #capwrap {{ position: absolute; inset: 0; z-index: 30; }}
  </style>
</head>
<body>
  <div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="{W}" data-height="{H}">
    <div id="tbg"></div>
    <div id="cam"><div id="camclip"><div id="punch">
      <video id="base" class="clip" src="assets/base.mp4" data-start="0" data-duration="{total:.3f}" data-track-index="0"
             data-has-audio="true" data-volume="1" playsinline></video>
    </div></div></div>
    <div id="ctape"></div>
{chr(10).join(hosts)}
    <div id="capwrap"><div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0"
         data-duration="{total:.3f}" data-track-index="4" data-track-kind="captions" data-width="{W}" data-height="{H}"></div></div>
    <div id="outro" data-composition-id="outro" data-composition-src="compositions/outro.html" data-start="{total:.3f}"
         data-duration="{OUTRO}" data-track-index="5" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: 40"></div>
    <audio id="music" class="clip" src="assets/music-bed.m4a" data-start="0" data-duration="{dur}" data-track-index="8"
           data-volume="1" data-fade-in="0.4" data-fade-out="1.5" data-automation="{lane_json}"></audio>
{chr(10).join(tags)}
  </div>
  <script>
    window.__timelines = window.__timelines || {{}};
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(cam)}
    tl.set({{}}, {{}}, {dur});
    window.__timelines["main"] = tl;
  </script>
</body>
</html>
"""
    open(os.path.join(proj, 'index.html'), 'w').write(index)
    return scenes, shrink
