"""Swap the site's hand-drawn line icons for Google Material Symbols (Outlined, 400, Apache 2.0)."""
import re, json, glob, sys
M = json.load(open('/home/claude/v2/material.json'))
D = '/home/claude/shura-demo/'

BY_PATH = {
  'M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z': 'nights_stay',
  'M6 9l6 6 6-6': 'expand_more',
  'M3 7a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2zM17 10l4-2.5v9L17 14': 'videocam',
  'M4 6h16v12H4zM4 7l8 6 8-6': 'mail',
  'M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6zM9 12l2 2 4-4': 'verified_user',
  'M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z': 'verified_user',
  'M12 3l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.4l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z': 'clinical_notes',
  'M3 11l9-7 9 7M5 10v10h14V10M10 20v-5h4v5': 'diversity_3',
  'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8z': 'self_improvement',
  'M7 12.5l3 3 7-7': 'check_circle',
  'M8 5v14l11-7z': 'play_arrow',
  'M12 5v14M5 12h14': 'add',
  'M4 19V6a2 2 0 0 1 2-2h12v15H6a2 2 0 0 0-2 2zM8 8h6M8 12h5': 'menu_book',
  'M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8zM14 3v5h5M9 13h6M9 17h4': 'description',
  'M5 12l5 5 9-10': 'check',
  'M4 7h16M4 12h16M4 17h16': 'menu',
  'M6 6l12 12M18 6L6 18': 'close',
  'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21a8 8 0 0 1 16 0': 'person',
  'M8 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zM16 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zM2 20a6 6 0 0 1 12 0M10 20a6 6 0 0 1 12 0': 'group',
  'M3 11l9-7 9 7M5 10v10h14V10M12 17s-3-1.8-3-3.6a1.6 1.6 0 0 1 3-.8 1.6 1.6 0 0 1 3 .8c0 1.8-3 3.6-3 3.6z': 'family_restroom',
}
DROP = {'M17 3.5l.6 1.6 1.6.6-1.6.6-.6 1.6-.6-1.6-1.6-.6 1.6-.6z', 'M9 12l2 2 4-4'}  # AI-style sparkle; stray check drawn over the shield
GAMES = {'breathe': 'air', 'pop': 'bubble_chart', 'lantern': 'candle', 'sort': 'call_split', 'ground': 'spa', 'tasbih': 'touch_app'}
CHILD_STAR_IN_SVI = True

def svg_attrs(open_tag):
    t = open_tag.replace('viewBox="0 0 24 24"', 'viewBox="0 -960 960 960"')
    stroke = re.search(r'\sstroke="([^"]+)"', t)
    col = stroke.group(1) if stroke and stroke.group(1) not in ('none',) else 'currentColor'
    t = re.sub(r'\s(fill|stroke|stroke-width|stroke-linecap|stroke-linejoin)="[^"]*"', '', t)
    return t[:-1] + f' fill="{col}">'

ALLOW = {'{{a.icon}}', '{{g.icon}}', '{{menuIcon}}'}
CUR = {'f': ''}

def convert_svg(m):
    whole = m.group(0); open_tag = m.group(1); inner = m.group(2)
    paths = re.findall(r'<path\b[^>]*\sd="([^"]+)"[^>]*>(?:</path>)?', inner)
    if not paths: return whole
    holes = [p for p in paths if p.startswith('{{')]
    allow = ALLOW | ({'{{s.icon}}'} if CUR['f'].endswith('/index.html') else set())
    if any(h not in allow for h in holes): return whole
    stat = [p for p in paths if not p.startswith('{{')]
    if any(p not in BY_PATH and p not in DROP for p in stat): return whole  # leave brand/illustration svgs alone
    names = [BY_PATH[p] for p in stat if p in BY_PATH]
    new_inner = ''.join(f'<path d="{M[n]}"></path>' for n in names) + ''.join(f'<path d="{h}"></path>' for h in holes)
    return svg_attrs(open_tag) + new_inner + '</svg>'

SVG_RX = re.compile(r'(<svg\b[^>]*viewBox="0 0 24 24"[^>]*>)(.*?)</svg>', re.S)

def logic(s):
    # icon strings used by page logic
    for p, n in BY_PATH.items():
        s = s.replace("icon: '" + p + "'", "icon: '" + M[n] + "'")
        s = s.replace("'" + p + "'", "'" + M[n] + "'") if n in ('menu', 'close', 'person', 'group', 'family_restroom') else s
    for k, n in GAMES.items():
        s = re.sub(r"(\['" + k + r"', '[^']*', '[^']*', ')(M[^']+)(')", lambda m: m.group(1) + M[n] + m.group(3), s)
    # home service cards: the 4th icon (star) means child therapy
    s = s.replace("'" + 'M12 3l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.4l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z' + "'];", "'" + M['child_care'] + "'];")
    return s

def run(f):
    CUR['f'] = f
    s = open(f).read()
    s = logic(s)
    s = SVG_RX.sub(convert_svg, s)
    open(f, 'w').write(s)

if __name__ == '__main__':
    for f in sorted(glob.glob(D + '*.html')):
        if f.endswith('home-v2.html'): continue
        run(f)
    print('icons done')
