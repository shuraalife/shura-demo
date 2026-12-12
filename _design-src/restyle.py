import re, os, sys
sys.path.insert(0, '/home/claude/v2')
import text_fixes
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


# ---- stock photos (Envato Elements) ----
ALTS = {
  'assets/img/session-brother.webp': 'A man at home on a video call on his laptop, talking calmly with his therapist',
  'assets/img/session-sister.webp': 'A smiling woman in a hijab and headphones in an online session on her laptop',
  'assets/img/signin-door.webp': 'A quiet, sunlit reading corner with an armchair and house plants',
  '{{img.calm}}': 'A woman in a teal hijab raising her open palms in duʿā',
  '{{img.hub}}': 'An open book on a wooden stand, resting on a prayer rug in warm light',
}
def fix_alts(s):
    s = s.replace("alt: 'Illustrated placeholder portrait", "alt: 'Placeholder portrait")
    s = s.replace("alt: 'Illustrated placeholder of a bearded brother counsellor'", "alt: 'Placeholder avatar until a photo is added'")
    s = s.replace("alt: 'Illustrated placeholder of a sister counsellor in hijab'", "alt: 'Placeholder avatar until a photo is added'")
    for src, alt in ALTS.items():
        s = re.sub(r'(<img\b[^>]*src="' + re.escape(src) + r'"[^>]*?alt=")[^"]*"', lambda m: m.group(1) + alt + '"', s)
    return s
BANPH = {
  'about.html': ('assets/img/ban-about.webp', 'Two women in hijab talking warmly on a sofa over tea'),
  'for-therapists.html': ('assets/img/ban-therapists.webp', 'A row of chairs with the words Join our team written across them'),
  'help.html': ('assets/img/ban-help.webp', 'Two people holding hands in quiet support'),
}
SVCIMG = {
  'Individual therapy': ('svc-individual', 'A smiling man on a sofa talking on a video call from his laptop'),
  'Couple therapy': ('svc-couple', 'A husband and wife looking at a laptop together at home'),
  'Family therapy': ('svc-family', 'A mother, father and daughter sitting together with a laptop at home'),
  'Child therapy': ('svc-child', 'A mother gently talking with her young daughter at home'),
}
def services_photos(s):
    for t, (n, alt) in SVCIMG.items():
        old = "{ t: '" + t + "', "
        assert s.count(old) == 1, t
        s = s.replace(old, old + "img: 'assets/img/" + n + ".webp', alt: '" + alt + "', ")
    h3 = '<h3 style="margin: 0; font-family: Lora, serif; font-size: 28px; font-weight: 600">{{svc.t}}</h3>'
    assert s.count(h3) == 1
    s = s.replace(h3, '<img class="svcph" src="{{svc.img}}" alt="{{svc.alt}}" width="800" height="600">\n      ' + h3)
    return s

TH2ART = '<article class="th2"><span class="th2img" data-ph="{{p.ph}}"><img src="{{p.img}}" alt="{{p.alt}}" width="640" height="620" loading="lazy"></span><div class="th2b"><div class="th2top"><div><h2>{{p.name}}</h2><span class="role">{{p.role}}</span></div><span class="th2on"><i aria-hidden="true"></i>{{p.mode}}</span></div><p>{{p.line}}</p><ul class="th2chips" aria-label="Specialities"><sc-for list="{{p.chipList}}" as="c" hint-placeholder-count="2"><li>{{c.c}}</li></sc-for></ul></div><div class="th2f"><a href="book-a-session.html" onClick="{{p.book}}" class="btn navy th2btn"><svg fill="currentColor" viewBox="0 0 24 24" aria-hidden="true" height="20" width="20" xmlns="http://www.w3.org/2000/svg"><path d="M5 10h14v2h2V6c0-1.1-.9-2-2-2h-1V2h-2v2H8V2H6v2H5c-1.11 0-1.99.9-1.99 2L3 20a2 2 0 0 0 2 2h7v-2H5zm0-4h14v2H5zm17.84 10.28-.71.71-2.12-2.12.71-.71a.996.996 0 0 1 1.41 0l.71.71c.39.39.39 1.02 0 1.41m-3.54-.7 2.12 2.12-5.3 5.3H14v-2.12z"></path></svg>Book appointment</a></div></article>'
def therapists_cards(s):
    import re as _re
    grid = '<div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 20px">\n    <sc-for list="{{tlist}}"'
    assert s.count(grid) == 1, 'grid'
    s = s.replace(grid, '<div class="thgrid2">\n    <sc-for list="{{tlist}}"')
    s, n = _re.subn(r'<article style="padding: 22px; border-radius: 28px;.*?</article>', lambda m: TH2ART, s, count=1, flags=_re.S)
    assert n == 1, 'article'
    old = "const tlist = matched.map(p => ({ name: p.name, role: p.role, line: p.line,"
    assert s.count(old) == 1, 'map'
    s = s.replace(old, "const tlist = matched.map(p => ({ name: p.name, role: String(p.role || '').split(' · ')[0], mode: String(p.role || '').split(' · ')[1] || 'Online', ph: /assets\\/img\\/therapist-/.test(String(p.img || '')) ? 'ph' : '', chipList: (p.chips || []).slice(0, 3).map(c => ({ c: c })), line: p.line,")
    return s

GL_ABOUT = {'Confidential & secure': 'lock.svg', 'Faith-integrated': 'scroll.svg', 'Qualified professionals': 'verified-badge.webp', 'Culturally sensitive': 'worldwide-location.webp'}
GL_VALUES = {'Rahmah': 'like', 'Amanah': 'lock', 'Ihsan': 'guarantee', 'Inclusivity': 'worldwide-location'}
GL_PARTNER = {'Purpose-driven practice': 'light', 'Seamless & secure platform': 'security-checked', 'Flexible & autonomous': 'calendar', 'Professional community': 'handshake'}
GL_HELP = {'Contact us': 'speech-bubble', 'Grievances &amp; your data': 'security-checked', 'Cancellations &amp; refunds': 'calendar'}
def glass_icons(f, s):
    import re as _re
    if f == 'about.html':
        for t, ic in GL_VALUES.items():
            k = "{ t: '" + t + "', "
            assert s.count(k) == 1, t
            s = s.replace(k, k + "gi: 'assets/img/icons/" + ic + (".svg" if ic == 'lock' else ".webp") + "', ")
        old = '<strong style="font-family: Lora, serif; font-size: 22px; color: #EDB766">{{v.t}}</strong>'
        assert s.count(old) == 1, 'values'
        s = s.replace(old, '<img class="glimg1 vic" src="{{v.gi}}" alt="" width="56" height="56">' + old)
    if f == 'for-therapists.html':
        for t, ic in GL_PARTNER.items():
            k = "t: '" + t + "', "
            assert s.count(k) == 1, t
            s = s.replace(k, k + "gi: 'assets/img/icons/" + ic + ".webp', ")
        old = '<div style="padding: 22px; border-radius: 22px; background: {{t.surfaceSolid}}; display: flex; flex-direction: column; gap: 6px"><strong style="font-size: 16px">{{b.t}}</strong>'
        assert s.count(old) == 1, 'partner'
        s = s.replace(old, old.replace('<strong', '<img class="glimg1 vic" src="{{b.gi}}" alt="" width="52" height="52"><strong'))
    if f == 'help.html':
        for t, ic in GL_HELP.items():
            k = '<strong style="font-size: 18px">' + t + '</strong>'
            assert s.count(k) == 1, t
            s = s.replace(k, '<img class="glimg1 vic" src="assets/img/icons/' + ic + '.webp" alt="" width="52" height="52">' + k)
    if f == 'calm-corner.html':
        old = "GROW.map(([id, k, tt, d, cta]) => ({ k, t: tt, d,"
        assert s.count(old) == 1, 'grow'
        s = s.replace(old, "GROW.map(([id, k, tt, d, cta]) => ({ k, t: tt, d, gi: 'assets/img/icons/w-' + id + '.webp',")
        old = '<span style="font-size: 12px; font-weight: 700; letter-spacing: .6px; text-transform: uppercase; color: {{t.accent}}">{{w.k}}</span>'
        assert s.count(old) == 1, 'grow tpl'
        s = s.replace(old, '<img class="glimg1 vic" src="{{w.gi}}" alt="" width="56" height="56">' + old)
    if f == 'about.html':
        for t, ic in GL_ABOUT.items():
            k = "{ t: '" + t + "', "
            if s.count(k) == 1: s = s.replace(k, k + "gi: 'assets/img/icons/" + ic + "', ")
        s, n = _re.subn(r'<span style="width: 50px; height: 50px; border-radius: 16px; background: \{\{a\.bg\}\};([^"]*)"><svg[^>]*><path d="\{\{a\.icon\}\}"></path></svg></span>',
                        lambda m: '<span class="glimg" style="width: 54px; height: 54px;' + m.group(1) + '"><img src="{{a.gi}}" alt="" width="54" height="54"></span>', s)
        assert n == 1, 'about icon'
    if f == 'calm-corner.html':
        old = "GAMES.map(g => ({ t: g[1], d: g[2], icon: g[3],"
        assert s.count(old) == 1, 'games map'
        s = s.replace(old, "GAMES.map(g => ({ t: g[1], d: g[2], icon: g[3], gimg: 'assets/img/icons/g-' + g[0] + '.webp',")
        s, n = _re.subn(r'background: \{\{t\.surfaceSolid\}\}; (display: flex; align-items: center; justify-content: center; color: \{\{t\.accent\}\}")><svg[^>]*><path d="\{\{g\.icon\}\}"></path></svg>',
                        lambda m: 'background: transparent; ' + m.group(1) + '><img src="{{g.gimg}}" alt="" width="52" height="52" class="glimg1">', s)
        assert n == 1, 'game icon'
    return s

SAKINA = [('#1E2522', '#143C9E'), ('#2F5D50', '#8F485C'), ('stroke="#EDB766"', 'stroke="#FFFFFF"'), ('#F4EFE8', '#FFFFFF'), ('#FBF8F3', '#F7F9FE'), ('#E2D9CA', '#C4C5D4'), ('#D3C9B8', '#C4C5D4')]

def head_fix(s):
    s = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com/css2[^"]*">', '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Amiri+Quran&amp;family=Wix+Madefor+Display:wght@500;600;700;800&amp;family=Instrument+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&amp;display=swap">', s, count=1)
    s = re.sub(r'@media \(max-width:760px\)\{header\{[^\n]*\n', '', s)
    s = s.replace(':focus-visible{outline:3px solid #C98B2F!important;outline-offset:2px}', '')
    s = s.replace('content="#1E2522"', 'content="#143C9E"')
    s = s.replace('</head>', '<style>\n' + CSS + '</style>\n</head>', 1)
    if 'assets/entry.js' not in s:
        s = s.replace('</head>', '<script src="assets/entry.js"></script>\n</head>', 1)
        s = s.replace('</body>', '<script src="assets/reveal.js" defer></script>\n</body>', 1)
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
        bn = banner(trail, title_html)
        if f in BANPH:
            src, alt = BANPH[f]
            bn = bn.replace('<section class="pbanner">', '<section class="pbanner withph">', 1).replace('</div></section>', f'<img class="banph" src="{src}" alt="{alt}" width="1200" height="900"></div></section>', 1)
        tpl = tpl[:hs] + header_for(nav, dynamic) + bn + body_after
        tpl = re.sub(r'<footer\b.*?</footer>', FOOTER, tpl, count=1, flags=re.S)
        s = s[:a] + tpl + s[tend:]
        if dynamic:
            anchor = 'return Object.assign(nlVals, calmVals, userVals, {'
            assert s.count(anchor) == 1, f
            s = s.replace(anchor, HDRVALS + '    return Object.assign(v2, nlVals, calmVals, userVals, {')
    if f in ('shura-hub.html', 'calm-corner.html'):
        import re as _rh
        key = 'hub' if f == 'shura-hub.html' else 'calm'
        s, nh = _rh.subn(r'\s*<img src="\{\{img\.' + key + r'\}\}"[^>]*>', '', s, count=1)
        assert nh == 1, 'hero img ' + f
        if f == 'calm-corner.html':
            _row = '<div style="display: flex; flex-wrap: wrap; gap: 20px; justify-content: space-between; align-items: flex-end">'
            assert s.count(_row) == 1, 'calm row'
            s = s.replace(_row, _row.replace('align-items: flex-end', 'align-items: center'))
    if f == 'get-started.html':
        import re as _rg
        CK = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
        def head(icon, eyebrow_html):
            return '<div class="gshead"><span class="gsic g3"><img src="assets/img/icons/' + icon + '" alt="" width="64" height="64"></span>' + eyebrow_html + '</div>'
        def lst(items):
            return '<ul class="gsck">' + ''.join('<li>' + CK + '<span>' + t + '</span></li>' for t in items) + '</ul>'
        s, n1 = _rg.subn(r'<div class="herorot"[^>]*>.*?</div>\s*', '', s, count=1, flags=_rg.S)
        s, n2 = _rg.subn(r'<img src="assets/img/empty-c.webp"[^>]*>\s*', '', s, count=1)
        assert n1 == 1 and n2 == 1, 'gs imgs'
        # eyebrows -> icon header
        s, n3 = _rg.subn(r'(<span style="[^"]*text-transform: uppercase[^"]*">For clients</span>)', lambda m: head('like.webp', m.group(1)), s, count=1)
        s, n4 = _rg.subn(r'(<span style="[^"]*text-transform: uppercase[^"]*">For therapists</span>)', lambda m: head('verified-badge.webp', m.group(1)), s, count=1)
        assert n3 == 1 and n4 == 1, 'gs eyebrows'
        s = s.replace(' Your first session is free.</p>', '</p>', 1)
        s, n5 = _rg.subn(r'(<span style="margin-top: auto;[^"]*">Begin as a client →</span>)', lambda m: lst(['Your first session is free', 'Matched with a therapist who fits you', 'Private sessions by video or audio']) + m.group(1), s, count=1)
        s, n6 = _rg.subn(r'(<span style="margin-top: auto;[^"]*">Continue as a therapist →</span>)', lambda m: lst(['For licensed mental health professionals', 'Set your own hours and session fees', 'Secure portal with two-step sign-in']) + m.group(1), s, count=1)
        assert n5 == 1 and n6 == 1, 'gs lists'
        s = s.replace('style="padding: 18px 18px 26px; border-radius: 32px;', 'class="gscard" style="padding: 18px 18px 26px; border-radius: 32px;')
    if f == 'services.html':
        assert s.count("concern: 'Anxiety', svc: 0,") == 1, 'svc state'
        s = s.replace("concern: 'Anxiety', svc: 0,", "concern: 'Anxiety', svc: (() => { try { const m = { individual: 0, couple: 1, family: 2, child: 3 }; const k = new URLSearchParams(location.search).get('type'); return (k in m) ? m[k] : 0; } catch (e) { return 0; } })(),")
        assert s.count('componentDidMount() {') == 1, 'svc mount'
        s = s.replace('componentDidMount() {', "componentDidMount() { try { if (location.hash === '#types') { setTimeout(() => { const el = document.getElementById('types'); if (el) el.scrollIntoView({ block: 'start' }); }, 120); } } catch (e) {}", 1)
        s = services_photos(s)

        # star-shaped hero -> rounded photo card in the current theme
        import re as _re2
        s, n1 = _re2.subn(r'<svg class="starspin".*?</svg>', '', s, count=1, flags=_re2.S)
        old = '<div style="position: absolute; inset: 0; filter: drop-shadow({{t.heroDrop}})"><div style="width: 100%; height: 100%; clip-path: url(#star8); background: linear-gradient(160deg, #F4D9A0, #B98C45); padding: 5px; box-sizing: border-box"><div class="herorot" style="position: relative; width: 100%; height: 100%; clip-path: url(#star8)">'
        n2 = s.count(old)
        s = s.replace(old, '<div class="svhero" style="position: absolute; inset: 0"><span class="svbadge" role="img" aria-label="Private and confidential"><img src="assets/img/icons/lock.svg" alt="" width="64" height="64"></span><div class="svframe"><div class="herorot" style="position: relative; width: 100%; height: 100%; border-radius: 50%; overflow: hidden">')
        assert n1 == 1 and n2 == 1, ('services hero', n1, n2)

        # services tabs: banner-style card (photo left, details right) instead of the two-column panel
        a = s.index('<div style="padding: 44px; border-radius: 36px; background: {{t.c1}}; display: flex; flex-wrap: wrap; gap: 36px">')
        b = s.index('</section>', a)
        tabs = s[s.index('<sc-for list="{{serviceTabs}}"', a):s.index('</sc-for>', s.index('<sc-for list="{{serviceTabs}}"', a)) + 9]
        tabs = tabs.replace('style="padding: 10px 16px; border-radius: 999px; font-size: 14px; font-weight: 600; border: 0; background: {{v.bg}}; color: {{v.ink}}"', 'class="svxtab" style="background: {{v.bg}}; color: {{v.ink}}"')
        pts = s[s.index('<sc-for list="{{svc.points}}"', a):s.index('</sc-for>', s.index('<sc-for list="{{svc.points}}"', a)) + 9]
        new = ('<div class="svx" id="types">'
               '<div class="svxhead"><p class="svxlead">Comprehensive mental health services tailored to your needs, rooted in Islamic values.</p>'
               '<span class="svxfree"><img src="assets/img/icons/lock.svg" alt="" width="28" height="28"><span><strong>First session free</strong> with any therapist</span></span></div>'
               '<div class="svxtabs" role="group" aria-label="Choose a service">' + tabs + '</div>'
               '<article class="svxcard">'
               '<div class="svxph"><img src="{{svc.img}}" alt="{{svc.alt}}" width="800" height="600"><span class="svxprice">{{svc.price}}</span></div>'
               '<div class="svxbody"><h2>{{svc.t}}</h2><p>{{svc.d}}</p><ul class="svxpts">' + pts + '</ul>'
               '<a href="therapists.html" class="svxcta">Find your therapist</a></div>'
               '</article></div>\n')
        s = s[:a] + new + s[b:]

        # one-to-one section: topic chips drive a live "topic finder" card
        js_anchor = "    const steps = [\n"
        assert s.count(js_anchor) >= 1, 'tf js'
        tfjs = ("    const TFX = { 'Anxiety': ['leaf.webp', 'Feeling anxious does not mean your faith is weak. A therapist can help you calm racing thoughts, with faith alongside if you wish.'],"
                " 'Depression': ['light.webp', 'Low mood can make everything feel heavy. Gentle, practical steps and someone who listens can help you find light again.'],"
                " 'Stress': ['scales.webp', 'When life piles up, a therapist helps you sort what you can change from what you can leave with Allah.'],"
                " 'Marriage': ['couple-heart.webp', 'Before nikah or years in, couples can learn to listen, repair and grow closer.'],"
                " 'Family': ['family3.webp', 'Family life can be tender and tense. Therapy helps everyone feel heard at home.'],"
                " 'Grief': ['like.webp', 'Grief is love with nowhere to go. You do not have to carry loss alone.'],"
                " 'Faith & doubts': ['scroll.svg', 'Questions about faith are human. Talk them through with someone who respects your deen.'],"
                " 'Child & teen': ['children.webp', 'Young people deserve a safe space too, with a parent involved and consent first.'] };\n"
                "    const tfC = S.concern || 'Anxiety'; const tfAll = (SHURA.therapists || []); const tfX = TFX[tfC] || TFX['Anxiety'];\n"
                "    const tf = { title: tfC, icon: 'assets/img/icons/' + tfX[0], msg: tfX[1], av: tfAll.slice(0, 3).map(p => ({ img: p.img })), count: tfAll.length + (tfAll.length === 1 ? ' therapist' : ' therapists') + ' available now', href: 'therapists.html?need=' + encodeURIComponent(tfC), cta: 'See therapists for ' + tfC.toLowerCase() };\n")
        s = s.replace(js_anchor, tfjs + js_anchor, 1)
        s = s.replace("moods, reply, concerns, steps, approach, priceRange,", "moods, reply, concerns, tf, steps, approach, priceRange,", 1)
        sec = s.index('<section aria-label="One-to-one online therapy"')
        # drop the duplicate button + price line on the left
        lb = s.index('<div style="display: flex; flex-wrap: wrap; gap: 12px; align-items: center">', sec)
        le = s.index('</div>', s.index('</span>', lb)) + 6
        s = s[:lb] + s[le:]
        rc = s.index('<div style="flex: 1.4 1 560px; min-width: 0">', sec)
        se = s.index('</section>', rc)
        card = ('<div class="tfwrap"><div class="tfcard" aria-live="polite">'
                '<div class="tftop"><img class="tfic" src="{{tf.icon}}" alt="" width="72" height="72"><div><span class="tfeye">Support with</span><h3>{{tf.title}}</h3></div></div>'
                '<p class="tfmsg">{{tf.msg}}</p>'
                '<div class="tfav"><span class="tfstack"><sc-for list="{{tf.av}}" as="a" hint-placeholder-count="2"><img src="{{a.img}}" alt="" width="48" height="48"></sc-for></span><span>{{tf.count}}</span></div>'
                '<a class="tfcta" href="{{tf.href}}">{{tf.cta}} <span aria-hidden="true">→</span></a>'
                '<p class="tfnote"><img src="assets/img/icons/lock.svg" alt="" width="20" height="20">Private · first session free · then {{priceRange}}</p>'
                '</div></div>\n  </div>\n')
        s = s[:rc] + card + s[se:]
        s = s.replace('<h3 style="margin: 0; font-family: Lora, serif; font-size: 28px; font-weight: 600">{{svc.t}}</h3>', '<h2 style="margin: 0; font-family: Lora, serif; font-size: 28px; font-weight: 600">{{svc.t}}</h2>')
    if f == 'therapists.html':
        s = therapists_cards(s)
        assert s.count("concern: 'Anxiety', svc: 0,") == 1, 'ther state'
        s = s.replace("concern: 'Anxiety', svc: 0,", "concern: 'Anxiety', need: (() => { try { return new URLSearchParams(location.search).get('need') || ''; } catch (e) { return ''; } })(), svc: 0,", 1)
    s = fix_alts(s)
    s = glass_icons(f, s)
    s = light_only(s)
    s = recolor(s)
    if f in STAFF:
        s = s.replace('color: #8F485C', 'color: #FFD9E0').replace("ink: on ? '#8F485C'", "ink: on ? '#FFFFFF'").replace("bg: on ? 'rgba(143,72,92,.16)'", "bg: on ? 'rgba(255,255,255,.18)'").replace("bg: on ? 'rgba(143,72,92,.2)'", "bg: on ? 'rgba(255,255,255,.18)'").replace('#9FA79F', '#C4C5D4')
    if f == 'about.html':
        s = s.replace('color: #8F485C', 'color: #FFFFFF')
    s = s.replace('.demo-bar{position:sticky;top:0;z-index:50;background:#143C9E', '.demo-bar{position:sticky;top:0;z-index:50;background:#181C20')  # demo-bar fix
    s = text_fixes.apply(s)
    open(D + f, 'w').write(s)
    return f

for f in sorted(os.listdir(O)):
    if f == 'index.html': continue
    print('restyled', do(f))
