# Plateau HD (hors carte) : mêmes positions que table_v3_32 (repère 5600 × 4133), rendu à 8000 px.
INK = '#2A2418'; PAR = '#F2EAD3'; EDGE = '#B7A675'; BG = '#E6DAB6'; BROWN = '#8B5A14'; MUT = '#6B5F45'
SC = "font-family: 'IM Fell English SC', serif"; SANS = "font-family: 'Alegreya Sans', sans-serif"; IT = "font-family: 'IM Fell English', serif; font-style: italic"
H = []
def box(x, y, w, h, st='', inner=''):
    H.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;{st}">{inner}</div>')
def text(x, y, s, st, anchor='left', w=None):
    if anchor == 'center':
        H.append(f'<div style="position:absolute;left:{x - 400}px;top:{y}px;width:800px;text-align:center;transform:translateY(-50%);white-space:nowrap;{st}">{s}</div>')
    else:
        H.append(f'<div style="position:absolute;left:{x}px;top:{y}px;transform:translateY(-50%);white-space:nowrap;{st}">{s}</div>')
# fond (v3.64 : plateau agrandi de 84 px vers le bas, HT = 4217 ; le haut ne bouge pas)
HT = 4217
box(0, 0, 5600, HT, 'background:#22332F')
box(0, 0, 657, HT, 'background:#22332F')   # v3.53 : un seul ton sombre (vert de la case Hiver)
box(678, 20, 5100, HT - 39, f'background:{BG};border-radius:50px')
# ---------- Rivière
text(36, 527, 'Rivière', f'{SC};font-size:62px;color:#EFE6D0')
DASH = ""
H.append('<svg style="position:absolute;left:46px;top:625px;width:329px;height:456px;overflow:visible"><rect x="1.3" y="1.3" width="326.4" height="453.4" rx="22" fill="none" stroke="#8C7D5F" stroke-width="2.6" stroke-dasharray="22 12"/></svg>')
for k, (y0, n) in enumerate(((1208, 3), (1780, 2), (2353, 1))):
    box(46, y0, 329, 456, f'background:{PAR};border:2.6px solid #B7A675;border-radius:20px')
    yl = y0 + 456 + 61
    H.append(f'<div style="position:absolute;left:{195 - 20}px;top:{yl - 20}px;width:40px;height:40px;box-sizing:border-box;border:2.2px solid #EFE6D0;border-radius:50%;'
             f'display:flex;align-items:center;justify-content:center;font-family:\'IM Fell English\',serif;font-size:38px;line-height:1;color:#EFE6D0;padding-bottom:4px">{n}</div>')
    text(226, yl - 8, '₶', f"font-family:'IM Fell English',serif;font-size:46px;color:#EFE6D0")
H.append('<svg style="position:absolute;left:46px;top:2925px;width:329px;height:456px;overflow:visible"><rect x="1.3" y="1.3" width="326.4" height="453.4" rx="22" fill="none" stroke="#8C7D5F" stroke-width="2.6" stroke-dasharray="22 12"/></svg>'); box(46, 2925, 329, 456, '', f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;{SANS};font-size:34px;color:#B5A684">Défausse</div>')
# ---------- calendrier
text(753, 118, 'Calendrier', f'{SC};font-size:66px;color:{INK}')
text(1196, 116, 'Tour', f'{SANS};font-weight:500;font-size:41px;color:{INK}')
for i, r in enumerate(['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII']):
    box(1352 + i * 123.4, 60, 106, 103, f'background:{PAR};border:3px solid #C0B081;border-radius:14px',
        f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;{SANS};font-weight:700;font-size:42px;color:{INK}">{r}</div>')
HATCH = 'background:repeating-linear-gradient(45deg,#D2DFE9 0 16px,#A8BCD2 16px 19px,#D2DFE9 19px 29px,#F5F8FA 29px 32px)'
MONTHS = [('Printemps', [], None, 'background:#E3EBD6;border:4px solid #88A275'),
          ('Avril', [], None, HATCH + ';border:5px solid #5D8E98'),
          ('Mai', [], None, ''), ('Juin', [], None, ''), ('Juillet', [], None, ''),
          ('Août', [], None, ''), ('Septembre', [], None, ''), ('Octobre', [], None, ''),
          ('Novembre', [], None, HATCH + ';border:5px solid #5D8E98'), ('Hiver', [], None, 'background:#22332F;border:none')]
# v3.71 : filigranes (navire, congés, rivière) et dé des congés à la place des textes
def fil(n, x0, y0, w0, h0, o, f=''):
    return f'<img src="img/{n}.png" alt="" style="position:absolute;left:{x0}px;top:{y0}px;width:{w0}px;height:{h0}px;object-fit:contain;opacity:{o};{f}">'
def de(n, x0, y0, t=60):
    P = {2: ((6, 6), (18, 18)), 3: ((6, 6), (12, 12), (18, 18))}[n]
    return (f'<svg style="position:absolute;left:{x0}px;top:{y0}px" width="{t}" height="{t}" viewBox="0 0 24 24"><rect x="0.5" y="0.5" width="23" height="23" rx="4.5" fill="#1E1A14"/>'
            + ''.join(f'<circle cx="{a}" cy="{b}" r="2.5" fill="#F1E7C9"/>' for a, b in P) + '</svg>'
            f'<div style="position:absolute;left:{x0 + t + 4}px;top:{y0 + t / 2 - 32}px;{SANS};font-weight:800;font-size:56px;line-height:60px;color:#1E1A14">+</div>')
GRIS = 'filter:grayscale(1) sepia(0.25)'
FIL = {'Printemps': fil('navire_gravure', 42, 62, 376, 336, 0.32), 'Octobre': fil('navire_gravure', 8, 208, 440, 198, 0.42, 'transform:scaleX(-1)'),
       'Avril': '<div style="position:absolute;left:196px;top:6px;width:184px;height:192px;background:radial-gradient(closest-side,#EDF2F4 0 74%,rgba(237,242,244,0) 100%)"></div>' + fil('embleme_conges', 206, 8, 164, 188, 0.34, GRIS) + de(3, 366, 16, 50), 'Mai': fil('embleme_conges', 206, 8, 164, 188, 0.26, GRIS)}   # v3.79 : congés sur 3+ en avril, d'office en mai ; la Rivière n'avance plus en juillet
for i, (nm, sub, low, st) in enumerate(MONTHS):
    x = 731 + 482.6 * i; w = 464
    base = f'background:{PAR};border:4px solid {EDGE};border-radius:22px;' + st
    inner = FIL.get(nm, '')
    col = '#EFE6D0' if nm == 'Hiver' else INK
    halo = 'text-shadow:0 0 6px #D2DFE9,0 0 3px #D2DFE9;' if 'repeating' in st else ''
    inner += f'<div style="position:absolute;left:34px;top:44px;{SC};font-size:66px;line-height:1;color:{col};{halo}">{nm}</div>'
    for j, s in enumerate(sub):
        inner += f'<div style="position:absolute;left:34px;top:{133 + j * 58}px;{SANS};font-weight:700;font-size:43px;line-height:1.1;color:{BROWN};{halo}">{s}</div>'
    if nm not in ('Printemps', 'Hiver'):
        inner += f'<div style="position:absolute;left:16px;right:16px;top:203px;height:3px;background:repeating-linear-gradient(90deg,#A99668 0 11px,transparent 11px 20px)"></div>'
    for j, s in enumerate(low or []):
        y0 = 280 if len(low) == 1 else 250
        inner += f'<div style="position:absolute;left:34px;top:{y0 + j * 57}px;{SANS};font-weight:700;font-size:43px;line-height:1.1;color:{BROWN}">{s}</div>'
    box(x, 195, w, 418, base, inner)
# v3.85 : Prix du castor de 1 à 4.
# ---------- pistes Rivière calme / Ravages / Prix du castor (v3.79 : chacune large de 2 mois)
MX = lambda i: 731 + 482.6 * i   # bord gauche du mois i
LP = 482.6 + 464
def track(x0, x1, title, cxs, labels, special, fond='#F3EFE2'):
    w = x1 - x0; inner = ''
    inner += (f'<div style="position:absolute;left:0;right:0;top:30px;display:flex;align-items:center;justify-content:center;gap:34px">'
              f'<div style="width:{(w - 420) / 2 - 40}px;border-top:2px solid {EDGE}"></div>'
              f'<div style="{IT};font-size:60px;line-height:1;color:{INK}">{title}</div>'
              f'<div style="width:{(w - 420) / 2 - 40}px;border-top:2px solid {EDGE}"></div></div>')
    for cx, lab in zip(cxs, labels):
        ring, wd, tc = special.get(lab, ('#C8B98F', 4, MUT))
        inner += (f'<div style="position:absolute;left:{cx - x0 - 50.5}px;top:{785 - 622 - 50.5}px;width:101px;height:101px;box-sizing:border-box;border-radius:50%;'
                  f'background:{PAR};border:{wd}px solid {ring};box-shadow:inset 0 0 0 5px {PAR},inset 0 0 0 6.5px #D8CBA6"></div>'
                  f'<div style="position:absolute;left:{cx - x0 - 40}px;top:{867 - 622 - 20}px;width:80px;text-align:center;{SANS};font-weight:700;font-size:30px;line-height:40px;color:{tc}">{lab}</div>')
    box(x0, 622, w, 276, f'background:{fond};border:3px solid #968C78;border-radius:18px', inner)
box(MX(0), 622, LP, 276, 'background:#F3EFE2;border:3px solid #968C78;border-radius:18px',   # Rivière calme : 4 cases pour les tuiles cachées
    f'<div style="position:absolute;left:0;right:0;top:9px;display:flex;align-items:center;justify-content:center;gap:34px"><div style="width:210px;border-top:2px solid {EDGE}"></div>'
    f'<div style="{IT};font-size:52px;line-height:1;color:{INK}">Rivière calme</div><div style="width:210px;border-top:2px solid {EDGE}"></div></div>'
    + ''.join(f'<div style="position:absolute;left:{30 + 228.2 * i}px;top:66px;width:196px;height:196px;box-sizing:border-box;border:3px solid #C8B98F;border-radius:16px;background:{PAR}"></div>' for i in range(4)))
RX, PX = MX(4) + LP / 2 - 3 * 108.7, MX(8) + LP / 2 - 1.5 * 108.6   # 1er cercle de chaque piste
track(MX(4), MX(4) + LP, 'Ravages', [RX + 108.7 * i for i in range(7)], [str(i) for i in range(7)], {}, '#E3AFA5')   # rouge des cases 6 à 8 du Crédit
for lab in (2, 4):   # v3.71 : à 2 et à 4, une tuile rouge (Épidémie ou Lac épuisé) entre dans le sac
    box(RX + 108.7 * lab - 31, 785 - 31, 62, 62, 'opacity:0.34;border:4px solid #8E2F25;border-radius:10px;overflow:hidden',
        f'<div style="position:absolute;left:0;right:0;top:0;height:13px;background:#8E2F25"></div><div style="position:absolute;left:0;right:0;top:13px;text-align:center;{SANS};font-weight:800;font-size:36px;line-height:40px;color:#8E2F25">+1</div>')
track(MX(8), MX(8) + LP, 'Prix du castor', [PX + 108.6 * i for i in range(4)], [str(i) for i in range(1, 5)], {})
# ---------- Livres / Crédit
text(753, 3726, 'Livres (₶)', f'{SC};font-size:58px;color:{INK}')
text(752, 3805, 'capital', f'{SANS};font-style:italic;font-size:34px;color:#8B704A')
V = [0, 1, 2, 3, 4, 5, 6, 7, 7, 8, 9, 10, 10, 11, 11, 12, 12, 13, 13, 14, 14, 14, 14, 15, 15, 15, 15, 15, 15, 15, 15]
pas = (4399 - 1046) / 31
for i in range(31):
    x = 1046 + pas * i + 3.6; w = pas - 7.2
    big = i % 5 == 0
    lab = '30+' if i == 30 else str(i)
    st = f'background:{PAR};border:{5 if big else 3}px solid {"#7A5434" if big else "#C0B081"};border-radius:12px'
    fs = 34 if i == 30 else 40
    box(x, 3676, w, 100, st, f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;{SANS};font-weight:{700 if big else 400};font-size:{fs}px;color:{MUT}">{lab}</div>')
    cx = 1046 + pas * (i + 0.5)
    if i == 0 or V[i] != V[i - 1]:
        H.append(f'<div style="position:absolute;left:{cx - 40}px;top:3786px;width:80px;text-align:center;{SANS};font-weight:500;font-size:34px;line-height:40px;color:#8B704A">{V[i]}</div>')
    else:
        H.append(f'<div style="position:absolute;left:{cx - 2.5}px;top:3800px;width:5px;height:4px;background:#BEAC86"></div>')
text(753, 3910, 'Crédit', f'{SC};font-size:58px;color:{INK}')
CR = {10: ('#7A1F18', '#7A1F18', '#FFFFFF'), 9: ('#7A1F18', '#7A1F18', '#FFFFFF'),
      8: ('#E3AFA5', '#A3352A', '#7A1F18'), 7: ('#E3AFA5', '#A3352A', '#7A1F18'), 6: ('#E3AFA5', '#A3352A', '#7A1F18'),
      5: ('H', '#A3352A', '#7A1F18'), 4: ('H', '#A3352A', '#7A1F18'), 3: ('H', '#A3352A', '#7A1F18'),
      2: (PAR, '#C0B081', INK), 1: (PAR, '#C0B081', INK), 0: (PAR, '#C0B081', INK)}
for i, v in enumerate(range(10, -1, -1)):
    x = 1046 + pas * i + 3.6; w = pas - 7.2
    bgc, bd, tc = CR[v]
    bgs = 'background:repeating-linear-gradient(-45deg,#F2E3D6 0 11px,#D88F80 11px 13.5px)' if bgc == 'H' else f'background:{bgc}'
    box(x, 3860, w, 100, f'{bgs};border:3px solid {bd};border-radius:12px',
        f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;{SANS};font-weight:700;font-size:38px;color:{tc}">{v}</div>')
# v3.64 : ligne « capital » (dette), charges par case, remboursement, encart des intérêts
text(752, 3982, 'capital', f'{SANS};font-style:italic;font-size:34px;color:#8B704A')
CAPD = ['—', '—', '−17', '−14', '−11', '−8', '−6', '−4', '−2', '−1', '0']
for i, d in enumerate(CAPD):
    cx = 1046 + pas * (i + 0.5)
    H.append(f'<div style="position:absolute;left:{cx - 50}px;top:3964px;width:100px;text-align:center;{SANS};font-weight:500;font-size:32px;line-height:38px;color:#8B704A">{d}</div>')
ARW = ('<svg viewBox="0 0 40 24" style="width:38px;height:23px"><path d="M2 12 H32" stroke="currentColor" stroke-width="4" fill="none" stroke-linecap="round"/>'
       '<path d="M24 4 L34 12 L24 20" stroke="currentColor" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
ARWL = ARW.replace('<svg ', '<svg style="transform:scaleX(-1);margin-right:4px" ', 1).replace('style="width:38px;height:23px"', '')
ARWL = ARWL.replace('<svg style="transform:scaleX(-1);margin-right:4px" viewBox="0 0 40 24" ', '<svg viewBox="0 0 40 24" style="width:38px;height:23px;transform:scaleX(-1);margin-right:4px"')
PW = 236
def brace(i0, i1, n, col, tc):
    xa = 1046 + pas * i0 + 12; xb = 1046 + pas * (i1 + 1) - 12; xm = (xa + xb) / 2
    y0 = 4006; y1 = 4024
    H.append(f'<svg style="position:absolute;left:0;top:0;width:5600px;height:4133px;overflow:visible" viewBox="0 0 5600 4133">'
             f'<path d="M{xa} {y0} Q{xa} {y1} {xa + 16} {y1} L{xb - 16} {y1} Q{xb} {y1} {xb} {y0}" '
             f'fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>'
             f'<path d="M{xm} {y1} L{xm} {y1 + 10}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/></svg>')
    if n is None:
        inner = f'<div style="border:3px solid {col};border-radius:12px;background:#EDE2C6;padding:0 16px;height:54px;display:flex;align-items:center;{SANS};font-weight:700;font-size:34px;color:{tc}">—</div>'
    else:
        inner = (f'<div style="border:3px solid {col};border-radius:12px;background:#EDE2C6;width:{PW}px;height:54px;box-sizing:border-box;display:flex;align-items:center;justify-content:center;gap:3px;{SANS};font-weight:700;font-size:32px;color:{tc}">'
                 f'{ARWL}<img src="img/tok_caisse_t.png" style="height:38px">/<img src="img/tok_bouteille_t.png" style="height:38px"><span>×{n}</span></div>'
                 f'<div style="border:2.5px dashed {col};border-radius:30px;width:{PW}px;justify-content:center;height:46px;box-sizing:border-box;display:flex;align-items:center;gap:6px;{SANS};font-weight:700;font-size:30px;color:{tc}">'
                 f'{ARW}<span>{n}&nbsp;₶</span></div>')
    H.append(f'<div style="position:absolute;left:{xm - 300}px;top:4036px;width:600px;display:flex;flex-direction:column;align-items:center;gap:8px">{inner}</div>')
brace(0, 1, None, '#A3352A', '#7A1F18'); brace(2, 4, 2, '#A3352A', '#7A1F18'); brace(5, 7, 4, '#A3352A', '#7A1F18'); brace(8, 10, 6, INK, INK)
# encart « Intérêts par case »
SOUP = ("<svg viewBox='0 0 70 44' style='width:84px;height:53px'><path d='M4 22 Q35 -6 66 22 Q35 50 4 22 Z' fill='#F7F0DC' stroke='#2A2418' stroke-width='4'/>"
        "<circle cx='35' cy='22' r='10' fill='#2A2418'/></svg>")
SEP = '<div style="width:2px;align-self:stretch;background:#B7A675;margin:0 4px"></div>'
CAPT = f'{SANS};font-style:italic;font-size:26px;color:#4A3F2C;white-space:nowrap'
def col_(top, val, valc, cap):
    return (f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:4px;min-width:150px">'
            f'<div style="height:96px;display:flex;align-items:center">{top}</div>'
            f'<div style="{SANS};font-weight:700;font-size:36px;line-height:42px;color:{valc}">{val}</div><div style="{CAPT}">{cap}</div></div>')
c1 = col_(f'<div style="{SANS};font-weight:700;font-size:62px;color:#7A1F18">+2&nbsp;₶</div>', '', '#7A1F18', 'chaque case')
c2 = col_(f'<div style="display:flex;align-items:center;gap:8px"><span style="{SC};font-size:34px;color:{INK}">Capital</span>'
          f'<div style="width:78px;height:84px;box-sizing:border-box;border:3px dashed #6B5B3E;border-radius:50%;display:flex;align-items:center;justify-content:center;'
          f'font-family:\'IM Fell English\',serif;font-size:36px;color:{INK};background:#F2EAD3">I<sup style="font-size:22px">er</sup></div></div>', '−1&nbsp;₶', '#3E5E2A', '&nbsp;')
c3 = col_(SOUP, '+1&nbsp;₶', '#7A1F18', 'plus soupçonné')
box(2330, 3858, 640, 280, f'border:3px solid {INK};border-radius:16px;background:#EDE2C6',
    f'<div style="position:absolute;left:24px;top:12px;display:flex;align-items:center;gap:10px;{SC};font-size:38px;color:{INK}">{ARW}<span>Intérêts par case</span></div>'
    f'<div style="position:absolute;left:14px;right:14px;top:62px;bottom:12px;display:flex;align-items:stretch;justify-content:space-around">{c1}{SEP}{c2}{SEP}{c3}</div>')
open('board.html', 'w').write('<!doctype html><html lang="fr"><head><meta charset="utf-8"><link rel="stylesheet" href="fonts.css"><style>html,body{margin:0}'
                              '.r{position:relative;width:5600px;height:' + str(HT) + 'px;overflow:hidden}</style></head><body><div class="r">' + '\n'.join(H) + '</div></body></html>')
print('ok', len(H))
