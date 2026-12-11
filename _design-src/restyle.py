import re, os
O = '/home/claude/orig/'; D = '/home/claude/shura-demo/'
CSS = open('/home/claude/v2/common.css').read()
TPL = open('/home/claude/v2/home_tpl.html').read()
HEADER = TPL[TPL.index('<div class="ubar">'):TPL.index('</header>') + len('</header>')]
FOOTER = TPL[TPL.index('<footer class="ft">'):TPL.index('</footer>') + len('</footer>')]
CURVES = '<svg class="curves" viewBox="0 0 1440 400" preserveAspectRatio="none" aria-hidden="true"><path d="M-40 300 C 260 200, 420 420, 760 320 S 1240 140, 1500 240" fill="none" stroke="#FFFFFF" stroke-opacity=".7" stroke-width="2"></path><path d="M980 -20 C 1080 80, 1320 60, 1460 150" fill="none" stroke="#FFFFFF" stroke-opacity=".6" stroke-width="2"></path></svg>'

# page key -> (nav item, breadcrumb trail, banner mode, static title)
PAGES = {
  'about.html':          ('about.html', [('About us', None)], 'static', 'About us'),
  'services.html':       ('svc', [('Services', None)], 'move', None),
  'therapists.html':     ('therapists.html', [('Therapists', None)], 'move', None),
  'shura-hub.html':      ('res', [('Resources', ''), ('Shura Hub', None)], 'move', None),
  'calm-corner.html':    ('res', [('Resources', ''), ('Calm Corner', None)], 'move', None),
  'help.html':           ('help.html', [('Help', None)], 'move', None),
  'newsletter.html':     ('res', [('Resources', ''), ('Newsletter', None)], 'move', None),
  'get-started.html':    ('svc', [('Get started', None)], 'move', None),
  'welcome.html':        ('svc', [('Get started', 'get-started.html'), ('Welcome', None)], 'move', None),
  'for-therapists.html': ('res', [('For therapists', None)], 'move', None),
  'book-a-session.html': ('therapists.html', [('Therapists', 'therapists.html'), ('Book a session', None)], 'static', 'Book a session'),
}
STAFF = {'admin.html', 'admin-team.html', 'staff-sign-in.html', 'therapist-portal.html'}

COLORS = {
  '#1E2522': '#143C9E', '#2F5D50': '#143C9E', '#EDB766': '#8F485C', '#C98B2F': '#8F485C', '#7A5520': '#143C9E',
  '#86602F': '#143C9E', '#A57D50': '#3758B9', '#F4EFE8': '#F7F9FE', '#FAF7F2': '#F7F9FE', '#FBF8F3': '#F7F9FE',
  '#D3C9B8': '#C4C5D4', '#E5DCCB': '#C4C5D4', '#EFE8DC': '#F1F4F9', '#E9E2D6': '#F1F4F9', '#ECE4D7': '#C4C5D4',
  '#E2D9CA': '#C4C5D4', '#E7E0D4': '#E0E2E7', '#F3EEE4': '#FFFFFF', '#1F2522': '#181C20', '#3E4642': '#444652',
  '#5F6662': '#444652', '#DCE8DF': '#E3E7FF', '#F3E6CF': '#FFECEF', '#E6E0F3': '#EEEAF6', '#F7DECF': '#FFECEF',
  '#E4EDE6': '#F1F4F9', '#C9C2B5': '#C4C5D4', '#13201F': '#002677', '#0A1315': '#002677',
  'rgba(237,183,102,': 'rgba(143,72,92,', 'rgba(47,93,80,': 'rgba(20,60,158,', 'rgba(40,30,10,': 'rgba(0,38,119,',
  '#EAF1EC': '#F1F4F9', '#A9C3B4': '#C4C5D4', '#F1ECE3': '#F1F4F9', '#7A5A20': '#571B2F', '#5A4520': '#571B2F', '#9A7134': '#143C9E',
  '#F7E3B5': '#DCE1FF', '#DDA65C': '#DCE1FF', '#E2B26B': '#FFD9E0', '#3A2A1E': '#181C20',
  'rgba(31,37,34,': 'rgba(25,25,25,', 'rgba(120,70,20,': 'rgba(0,38,119,',
}
CRX = re.compile('|'.join(re.escape(k) for k in sorted(COLORS, key=len, reverse=True)), re.I)
def recolor(s):
    up = {k.upper(): v for k, v in COLORS.items()}
    return CRX.sub(lambda m: up[m.group(0).upper()], s)

LIGHT = """{
      page: '#FFFFFF', page2: '#FFFFFF', ink: '#181C20', ink2: '#444652', muted: '#444652', line2: '#C4C5D4', accent: '#143C9E', gold: '#143C9E', logo: '#143C9E', lineInk: 'rgba(25,25,25,.7)',
      btn: '#143C9E', btnInk: '#FFFFFF', btnShadow: '0 10px 24px rgba(20,60,158,.18)',
      seg: '#F1F4F9', segS: '#FFFFFF', segSInk: '#181C20', segN: 'transparent', segNInk: '#444652',
      chipBg: '#F1F4F9', arch: '#E3E7FF', glow: 'rgba(255,255,255,.6)', ecg: 'rgba(20,60,158,.28)', heart: '#8F485C',
      verseBg: 'linear-gradient(120deg,#E3E7FF,#FFECEF)', surface: '#FFFFFF', surfaceSolid: '#FFFFFF', shadow: '0 14px 34px rgba(0,38,119,.10)',
      video: 'linear-gradient(140deg,#143C9E,#3758B9)', calmBg: '#FFECEF', track: '#E0E2E7', input: '#F7F9FE',
      c1: '#E3E7FF', c2: '#FFECEF',
      trustBg: 'linear-gradient(120deg,#143C9E 0%,#3758B9 55%,#8F485C 100%)', trustInk: '#FFFFFF', helpBg: '#FFECEF', heroShadow: '0 30px 60px rgba(0,38,119,.22)', heroDrop: '0 24px 36px rgba(0,38,119,.2)', starBack: 'rgba(20,60,158,.08)', heroRadius: '0px', heroBg1: '#E3E7FF', heroBg2: '#FFECEF', artMain: '#143C9E', artAccent: '#8F485C', artFaint: '#C4C5D4', artText: '#181C20', artSub: '#444652', heroInk: '#181C20', heroSub: '#444652', heroBtn: '#143C9E', heroBtnInk: '#FFFFFF', heroBtnLine: '#143C9E', heroGhost: 'rgba(255,255,255,.6)', heroMask: 'linear-gradient(to right, transparent, #000 4%, #000 96%, transparent)', av1: '#E3E7FF', av2: '#FFECEF',
      pal: ['#FFECEF','#E3E7FF','#FFECEF','#E3E7FF','#EEEAF6','#ECEEF3','#FFE4EA','#E3E7FF']
    };"""

HDRVALS = '''    const DD = S.dd || null;
    const ddMk = (k) => ({ cls: DD === k ? 'open' : (S.ddShut === k ? 'shut' : ''), exp: DD === k ? 'true' : 'false', toggle: () => this.setState({ dd: DD === k ? null : k, ddShut: null }) });
    const v2 = { ddSvc: ddMk('svc'), ddRes: ddMk('res'), ddKey: (e) => { if (!e) return; if (e.key === 'Escape') { const t = e.target && e.target.closest ? e.target.closest('.dd') : null; const k = DD || (t ? (t.querySelector('#dd-svc') ? 'svc' : 'res') : null); if (k) { this.setState({ dd: null, ddShut: k }); const btn = t && t.querySelector('button'); if (btn) btn.focus(); } } else if (S.ddShut) this.setState({ ddShut: null }); }, mOpen: !!S.menu };
'''

def header_for(nav, dynamic):
    h = HEADER
    # active item
    h = h.replace(' aria-current="page" class="nl on"', ' class="nl"').replace('<a href="index.html" aria-current="page">Home</a>', '<a href="index.html">Home</a>')
    if nav.endswith('.html'):
        h = h.replace(f'<a href="{nav}" class="nl">', f'<a href="{nav}" aria-current="page" class="nl on">', 1)
    elif nav in ('svc', 'res'):
        h = h.replace(f'<div class="dd {{{{dd{"Svc" if nav=="svc" else "Res"}.cls}}}}">', f'<div class="dd here {{{{dd{"Svc" if nav=="svc" else "Res"}.cls}}}}">')
    if not dynamic:
        h = h.replace(' {{ddSvc.cls}}', '').replace(' {{ddRes.cls}}', '').replace(' onKeyDown="{{ddKey}}"', '')
        h = h.replace(' aria-expanded="{{ddSvc.exp}}"', '').replace(' aria-expanded="{{ddRes.exp}}"', '').replace(' onClick="{{ddSvc.toggle}}"', '').replace(' onClick="{{ddRes.toggle}}"', '')
        # header actions: static version
        a0 = h.index('<div class="hdact">') + len('<div class="hdact">'); a1 = h.index('<button type="button" class="burger"')
        h = h[:a0] + '\n      <a href="my-space.html" class="btn outline sm login">My space</a><a href="book-a-session.html" class="btn navy sm">Book a session</a>\n      ' + h[a1:]
        h = re.sub(r'<sc-if value="\{\{notSignedIn\}\}"[^>]*>.*?</sc-if>', '', h, flags=re.S)
        h = re.sub(r'<sc-if value="\{\{signedIn\}\}"[^>]*>.*?</sc-if>', '<a href="my-space.html">My space</a>', h, flags=re.S)
        # mobile: native details instead of state
        burger = re.search(r'<button type="button" class="burger".*?</button>', h, re.S).group(0)
        h = h.replace(burger, '')
        mn = re.search(r'<sc-if value="\{\{mOpen\}\}"[^>]*>\s*(<nav id="mnav".*?</nav>)\s*</sc-if>', h, re.S)
        h = h.replace(mn.group(0), '')
        det = '<details class="mdet"><summary class="burger" aria-label="Menu"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"></path></svg></summary>' + mn.group(1) + '</details>'
        h = h.replace('<a href="book-a-session.html" class="btn navy sm">Book a session</a>\n', '<a href="book-a-session.html" class="btn navy sm">Book a session</a>\n      ' + det + '\n', 1)
    return h

def banner(trail, title_html):
    lis = '<li><a href="index.html">Home</a></li>'
    for name, href in trail:
        if href is None: lis += f'<li><span aria-current="page">{name}</span></li>'
        elif href == '': lis += f'<li><span>{name}</span></li>'
        else: lis += f'<li><a href="{href}">{name}</a></li>'
    return f'\n<section class="pbanner">{CURVES}<div class="wrap"><nav aria-label="Breadcrumb"><ol class="crumbs">{lis}</ol></nav>{title_html}</div></section>\n'

SAKINA = [('#1E2522', '#143C9E'), ('#2F5D50', '#8F485C'), ('stroke="#EDB766"', 'stroke="#FFFFFF"'), ('#F4EFE8', '#FFFFFF'), ('#FBF8F3', '#F7F9FE'), ('#E2D9CA', '#C4C5D4'), ('#D3C9B8', '#C4C5D4')]

def head_fix(s):
    s = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com/css2[^"]*">', '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Amiri+Quran&amp;family=Wix+Madefor+Display:wght@500;600;700;800&amp;family=Instrument+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&amp;display=swap">', s, count=1)
    s = re.sub(r'@media \(max-width:760px\)\{header\{[^\n]*\n', '', s)
    s = s.replace(':focus-visible{outline:3px solid #C98B2F!important;outline-offset:2px}', '')
    s = s.replace('content="#1E2522"', 'content="#143C9E"')
    s = s.replace('</head>', '<style>\n' + CSS + '</style>\n</head>', 1)
    return s

def sakina(s):
    if '<!-- sakina:start -->' not in s: return s
    a = s.index('<!-- sakina:start -->'); b = s.index('<!-- sakina:end -->')
    sk = s[a:b]
    for o, n in SAKINA: sk = sk.replace(o, n)
    return s[:a] + sk + s[b:]

def light_only(s):
    s = s.replace("const N = (this.state.skin || this.props.skin || 'light') === 'dark';", 'const N = false;')
    m = re.search(r"const t = N \? \{.*?\n    \} : \{.*?\n    \};", s, re.S)
    if m:
        dark = m.group(0)[:m.group(0).index('} : {') + 5]
        s = s.replace(m.group(0), dark[:-1] + LIGHT, 1)
    return s


CROP = open('/home/claude/v2/crop_portrait.js').read()
TCARD = '''<article class="tcard"><div class="tphoto"><img src="{{p.img}}" alt="{{p.alt}}" width="600" height="800"></div><div class="tplate"><h2>{{p.name}}</h2><span>{{p.sub}}</span></div><p class="tline">{{p.line}}</p><span class="tmeta">{{p.role}} · <strong>{{p.price}}</strong></span><a href="book-a-session.html" onClick="{{p.book}}" class="btn tbtn">View profile &amp; book</a></article>'''
TSUB = "chips: p.chips, sub: [(p.concern || []).slice(0, 2).join(' & '), (p.lang || []).slice(0, 2).join('/')].filter(Boolean).join(' · '), price:"
def portrait(f, s):
    if 'const SHURA_CROP = (() => {' in s:
        a = s.index('const SHURA_CROP = (() => {'); b = s.index('// ---- Website editor', a)
        s = s[:a] + CROP + s[b:]
    s = s.replace("chips: p.chips, price:", TSUB)
    if f == 'therapists.html':
        s = re.sub(r'<article style="padding: 22px; border-radius: 28px; background: \{\{t\.surface\}\}.*?</article>', lambda m: TCARD, s, count=1, flags=re.S)
        s = s.replace('<div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 20px"> <sc-for list="{{tlist}}"', '<div class="tgrid"> <sc-for list="{{tlist}}"')
        s = re.sub(r'<div style="display: grid; grid-template-columns: repeat\(auto-fill, minmax\(260px, 1fr\)\); gap: 20px">(\s*<sc-for list="\{\{tlist\}\}")', r'<div class="tgrid">\1', s)
    if f == 'admin.html':
        s = s.replace('width="88" height="88" style="width: 88px; height: 88px; border-radius: 18px; object-fit: cover;', 'width="84" height="112" style="width: 84px; height: 112px; border-radius: 14px; object-fit: cover; object-position: center 20%;')
        s = s.replace('JPG, PNG or WebP · you crop it before saving', 'JPG, PNG or WebP · cropped to a 3:4 portrait, like the website cards')
    return s

def do(f):
    s = open(O + f).read()
    s = head_fix(s)
    s = sakina(s)
    if f in PAGES:
        nav, trail, mode, title = PAGES[f]
        a = s.index('<template id="dc">'); tend = s.index('</template>')
        tpl = s[a:tend]
        dynamic = 'toggleMenu' in s
        hs = tpl.index('<header'); he = tpl.index('</header>') + len('</header>')
        body_after = tpl[he:]
        if mode == 'move':
            m = re.search(r'<h1\b[^>]*>(.*?)</h1>', body_after, re.S)
            title_html = '<h1>' + m.group(1).strip() + '</h1>'
            body_after = body_after[:m.start()] + body_after[m.end():]
        else:
            title_html = f'<h1>{title}</h1>'
            body_after = re.sub(r'<h1\b', '<h2', body_after).replace('</h1>', '</h2>')
        if f == 'book-a-session.html':
            title_html += '<p class="bnote">Payments are in test mode until the company is registered</p>'
        tpl = tpl[:hs] + header_for(nav, dynamic) + banner(trail, title_html) + body_after
        tpl = re.sub(r'<footer\b.*?</footer>', FOOTER, tpl, count=1, flags=re.S)
        s = s[:a] + tpl + s[tend:]
        if dynamic:
            anchor = 'return Object.assign(nlVals, calmVals, userVals, {'
            assert s.count(anchor) == 1, f
            s = s.replace(anchor, HDRVALS + '    return Object.assign(v2, nlVals, calmVals, userVals, {')
    s = light_only(s)
    s = recolor(s)
    s = portrait(f, s)
    if f in STAFF:
        s = s.replace('color: #8F485C', 'color: #FFD9E0').replace("ink: on ? '#8F485C'", "ink: on ? '#FFFFFF'").replace("bg: on ? 'rgba(143,72,92,.16)'", "bg: on ? 'rgba(255,255,255,.18)'").replace("bg: on ? 'rgba(143,72,92,.2)'", "bg: on ? 'rgba(255,255,255,.18)'").replace('#9FA79F', '#C4C5D4')
    if f == 'about.html':
        s = s.replace('color: #8F485C', 'color: #FFFFFF')
    s = s.replace('.demo-bar{position:sticky;top:0;z-index:50;background:#143C9E', '.demo-bar{position:sticky;top:0;z-index:50;background:#181C20')  # demo-bar fix
    open(D + f, 'w').write(s)
    return f

for f in sorted(os.listdir(O)):
    if f == 'index.html': continue
    print('restyled', do(f))
