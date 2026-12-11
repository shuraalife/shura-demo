import re, os
O = '/home/claude/orig/'; D = '/home/claude/shura-demo/'
CSS = open('/home/claude/v2/common.css').read()
TPL = open('/home/claude/v2/home_tpl.html').read()
HEADER = TPL[TPL.index('<header class="hd">'):TPL.index('</header>') + len('</header>')]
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
  '#1E2522': '#1747A6', '#2F5D50': '#1747A6', '#EDB766': '#F291A3', '#C98B2F': '#F291A3', '#7A5520': '#1747A6',
  '#86602F': '#1747A6', '#A57D50': '#3B67BF', '#F4EFE8': '#F6F8FE', '#FAF7F2': '#F6F8FE', '#FBF8F3': '#F6F8FE',
  '#D3C9B8': '#C9D5F0', '#E5DCCB': '#DCE4F6', '#EFE8DC': '#EEF2FB', '#E9E2D6': '#EEF2FB', '#ECE4D7': '#DCE4F6',
  '#E2D9CA': '#DCE4F6', '#E7E0D4': '#E3E8F4', '#F3EEE4': '#FFFFFF', '#1F2522': '#191919', '#3E4642': '#33384A',
  '#5F6662': '#555A66', '#DCE8DF': '#E6ECFA', '#F3E6CF': '#FBEAED', '#E6E0F3': '#EEE7F7', '#F7DECF': '#FDE7EC',
  '#E4EDE6': '#EEF2FB', '#C9C2B5': '#DCE4F6', '#13201F': '#0F2A63', '#0A1315': '#0F2A63',
  'rgba(237,183,102,': 'rgba(242,145,163,', 'rgba(47,93,80,': 'rgba(23,71,166,', 'rgba(40,30,10,': 'rgba(15,42,99,',
  '#EAF1EC': '#EEF2FB', '#A9C3B4': '#C9D5F0', '#F1ECE3': '#EEF2FB', '#7A5A20': '#7A2238', '#5A4520': '#7A2238', '#9A7134': '#1747A6',
  '#F7E3B5': '#DCE6FB', '#DDA65C': '#8BACEE', '#E2B26B': '#F2BBC5', '#3A2A1E': '#191919',
  'rgba(31,37,34,': 'rgba(25,25,25,', 'rgba(120,70,20,': 'rgba(15,42,99,',
}
CRX = re.compile('|'.join(re.escape(k) for k in sorted(COLORS, key=len, reverse=True)), re.I)
def recolor(s):
    up = {k.upper(): v for k, v in COLORS.items()}
    return CRX.sub(lambda m: up[m.group(0).upper()], s)

LIGHT = """{
      page: '#FFFFFF', page2: '#FFFFFF', ink: '#191919', ink2: '#33384A', muted: '#555A66', line2: '#DCE4F6', accent: '#1747A6', gold: '#1747A6', logo: '#1747A6', lineInk: 'rgba(25,25,25,.7)',
      btn: '#1747A6', btnInk: '#FFFFFF', btnShadow: '0 10px 24px rgba(23,71,166,.18)',
      seg: '#EEF2FB', segS: '#FFFFFF', segSInk: '#191919', segN: 'transparent', segNInk: '#555A66',
      chipBg: '#EEF2FB', arch: '#E6ECFA', glow: 'rgba(255,255,255,.6)', ecg: 'rgba(23,71,166,.28)', heart: '#F291A3',
      verseBg: 'linear-gradient(120deg,#E6ECFA,#FBEAED)', surface: '#FFFFFF', surfaceSolid: '#FFFFFF', shadow: '0 14px 34px rgba(15,42,99,.10)',
      video: 'linear-gradient(140deg,#1747A6,#3B67BF)', calmBg: '#FBEAED', track: '#E3E8F4', input: '#F6F8FE',
      c1: '#E6ECFA', c2: '#FBEAED',
      trustBg: 'linear-gradient(120deg,#1747A6 0%,#3B67BF 55%,#A4506F 100%)', trustInk: '#FFFFFF', helpBg: '#FBEAED', heroShadow: '0 30px 60px rgba(15,42,99,.22)', heroDrop: '0 24px 36px rgba(15,42,99,.2)', starBack: 'rgba(23,71,166,.08)', heroRadius: '0px', heroBg1: '#E6ECFA', heroBg2: '#FBEAED', artMain: '#1747A6', artAccent: '#F291A3', artFaint: '#C9D5F0', artText: '#191919', artSub: '#33384A', heroInk: '#191919', heroSub: '#33384A', heroBtn: '#1747A6', heroBtnInk: '#FFFFFF', heroBtnLine: '#1747A6', heroGhost: 'rgba(255,255,255,.6)', heroMask: 'linear-gradient(to right, transparent, #000 4%, #000 96%, transparent)', av1: '#E6ECFA', av2: '#FBEAED',
      pal: ['#FBEAED','#E6ECFA','#FDE7EC','#E3ECFD','#EEE7F7','#EEF1F6','#FBE0E6','#E1EEFB']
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
        h = re.sub(r'<sc-if value="\{\{notSignedIn\}\}"[^>]*>.*?</sc-if>', '', h, flags=re.S)
        h = re.sub(r'<sc-if value="\{\{signedIn\}\}"[^>]*>(.*?)</sc-if>', lambda m: '<a href="my-space.html" class="nl login">My space</a>' if 'login' in m.group(1) else '<a href="my-space.html">My space</a>', h, flags=re.S)
        # mobile: native details instead of state
        burger = re.search(r'<button type="button" class="burger".*?</button>', h, re.S).group(0)
        h = h.replace(burger, '')
        mn = re.search(r'<sc-if value="\{\{mOpen\}\}"[^>]*>\s*(<nav id="mnav".*?</nav>)\s*</sc-if>', h, re.S)
        h = h.replace(mn.group(0), '')
        det = '<details class="mdet"><summary class="burger" aria-label="Menu"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"></path></svg></summary>' + mn.group(1) + '</details>'
        h = h.replace('<a href="book-a-session.html" class="btn dark">Book a session</a>\n', '<a href="book-a-session.html" class="btn dark">Book a session</a>\n      ' + det + '\n', 1)
    return h

def banner(trail, title_html):
    lis = '<li><a href="index.html">Home</a></li>'
    for name, href in trail:
        if href is None: lis += f'<li><span aria-current="page">{name}</span></li>'
        elif href == '': lis += f'<li><span>{name}</span></li>'
        else: lis += f'<li><a href="{href}">{name}</a></li>'
    return f'\n<section class="pbanner">{CURVES}<div class="wrap"><nav aria-label="Breadcrumb"><ol class="crumbs">{lis}</ol></nav>{title_html}</div></section>\n'

SAKINA = [('#1E2522', '#1747A6'), ('#2F5D50', '#F291A3'), ('stroke="#EDB766"', 'stroke="#FFFFFF"'), ('#F4EFE8', '#FFFFFF'), ('#FBF8F3', '#F6F8FE'), ('#E2D9CA', '#DCE4F6'), ('#D3C9B8', '#C9D5F0')]

def head_fix(s):
    s = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com/css2[^"]*">', '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Amiri+Quran&amp;family=Nunito:wght@600;700;800;900&amp;family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&amp;display=swap">', s, count=1)
    s = re.sub(r'@media \(max-width:760px\)\{header\{[^\n]*\n', '', s)
    s = s.replace(':focus-visible{outline:3px solid #C98B2F!important;outline-offset:2px}', '')
    s = s.replace('content="#1E2522"', 'content="#1747A6"')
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
    if f in STAFF:
        s = s.replace('color: #F291A3', 'color: #FFD0DA').replace("ink: on ? '#F291A3'", "ink: on ? '#FFFFFF'").replace("bg: on ? 'rgba(242,145,163,.16)'", "bg: on ? 'rgba(255,255,255,.18)'").replace("bg: on ? 'rgba(242,145,163,.2)'", "bg: on ? 'rgba(255,255,255,.18)'").replace('#9FA79F', '#DCE4F6')
    if f == 'about.html':
        s = s.replace('color: #F291A3', 'color: #FFFFFF')
    open(D + f, 'w').write(s)
    return f

for f in sorted(os.listdir(O)):
    if f == 'index.html': continue
    print('restyled', do(f))
