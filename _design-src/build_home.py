import sys
sys.path.insert(0, '/home/claude/v2')
import text_fixes
import re
D='/home/claude/shura-demo/'
src=open('/home/claude/orig/index.html').read()
tpl=open('/home/claude/v2/home_tpl.html').read().strip()
assert tpl.endswith('</div>'); tpl=tpl[:-len('</div>')].rstrip()+'\n'
css=open('/home/claude/v2/home.css').read()
s=src
# fonts
s=re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com/css2[^"]*">','<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Amiri+Quran&amp;family=Wix+Madefor+Display:wght@500;600;700;800&amp;family=Instrument+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&amp;display=swap">',s,1)
# replace the first big <style> block (the page theme), keep the demo-bar style tag
a=s.index('<style>\nbody{margin:0}'); b=s.index('</style>',a)+len('</style>')
s=s[:a]+'<style>\n'+css+'</style>'+s[b:]
s=s.replace('<title>Shura — Home</title>','<title>Shura — Home (new design preview)</title>').replace('content="#1E2522"','content="#143C9E"')
s=s.replace(':focus-visible{outline:3px solid #C98B2F!important;outline-offset:2px}','')
# template
a=s.index('<template id="dc">')+len('<template id="dc">'); b=s.index('<!-- sakina:start -->')
s=s[:a]+'\n'+tpl+s[b:]
# sakina recolour (markup only)
a=s.index('<!-- sakina:start -->'); b=s.index('<!-- sakina:end -->')
sk=s[a:b]
for o,n in [('#1E2522','#143C9E'),('#2F5D50','#8F485C'),('stroke="#EDB766"','stroke="#FFFFFF"'),('#F4EFE8','#FFFFFF'),('#FBF8F3','#F7F9FE'),('#E2D9CA','#C4C5D4'),('#D3C9B8','#C4C5D4'),('font-family: Lora, serif',"font-family: 'Wix Madefor Display', sans-serif"),('font-family: Inter, system-ui, sans-serif','font-family: \'Instrument Sans\', system-ui, sans-serif')]:
    sk=sk.replace(o,n)
s=s[:a]+sk+s[b:]
# logic additions
V2='''    const DD = S.dd || null;
    const ddMk = (k) => ({ cls: DD === k ? 'open' : (S.ddShut === k ? 'shut' : ''), exp: DD === k ? 'true' : 'false', toggle: () => this.setState({ dd: DD === k ? null : k, ddShut: null }) });
    const V2P = (SHURA.hubPosts() || []).filter(p => p.status === 'Published' && p.type !== 'Verse');
    const V2I = ['assets/img/hub-day.webp', 'assets/img/calm-day.webp', 'assets/img/signin-door.webp'];
    this._v2m = this._v2m || {};
    const posts = V2P.slice(0, 3).map((p, i) => { const im = (p.media || []).find(m => m.kind === 'image'); const u = im && typeof SHURA_MEDIA !== 'undefined' ? SHURA_MEDIA.cached(im.id) : ''; if (im && !u && !this._v2m[im.id]) { this._v2m[im.id] = 1; SHURA_MEDIA.load([im.id]).then(() => this.setState({ v2t: Date.now() })); } return { t: p.t, sum: p.sum, tag: p.type + (p.topic && p.topic !== 'General' ? ' · ' + p.topic : ''), img: u || V2I[i % 3], href: 'shura-hub.html' }; });
    const V2F = [{ t: 'Breathe with dhikr', sum: 'A two-minute exercise that pairs each breath with the remembrance of Allah.', tag: 'Calm Corner', img: 'assets/img/calm-day.webp', href: 'calm-corner.html' }, { t: 'Verses for the heart', sum: 'Qur’anic verses on patience, hope and trust, each with a short reflection.', tag: 'Qur’anic verses', img: 'assets/img/hub-day.webp', href: 'shura-hub.html' }, { t: 'Your first step with Shura', sum: 'From sign-up to your free first session: what to expect, step by step.', tag: 'Getting started', img: 'assets/img/signin-door.webp', href: 'get-started.html' }];
    while (posts.length < 3) posts.push(Object.assign({}, V2F[posts.length]));
    { const pool = ['assets/img/hub-day.webp', 'assets/img/hub-tea.webp', 'assets/img/calm-day.webp', 'assets/img/calm-beads.webp']; const used = {}; posts.forEach(p => { if (!/^assets\//.test(p.img)) return; if (used[p.img]) p.img = pool.find(x => !used[x]) || p.img; used[p.img] = 1; }); }
    const SVI = ['M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21a8 8 0 0 1 16 0', 'M8 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zM16 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zM2 20a6 6 0 0 1 12 0M10 20a6 6 0 0 1 12 0', 'M3 11l9-7 9 7M5 10v10h14V10M12 17s-3-1.8-3-3.6a1.6 1.6 0 0 1 3-.8 1.6 1.6 0 0 1 3 .8c0 1.8-3 3.6-3 3.6z', 'M12 3l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.4l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z'];
    const v2 = { ddSvc: ddMk('svc'), ddRes: ddMk('res'), ddKey: (e) => { if (!e) return; if (e.key === 'Escape') { const t = e.target && e.target.closest ? e.target.closest('.dd') : null; const k = DD || (t ? (t.querySelector('#dd-svc') ? 'svc' : 'res') : null); if (k) { this.setState({ dd: null, ddShut: k }); const btn = t && t.querySelector('button'); if (btn) btn.focus(); } } else if (S.ddShut) this.setState({ ddShut: null }); }, mOpen: !!S.menu, vidOff: !S.vidOn, posts, thCards: tlist, svCards: SV.map((x, i) => ({ t: x.t, d: x.d, icon: SVI[i % 4] })) };
'''
anchor='    return Object.assign(nlVals, calmVals, userVals, {'
assert s.count(anchor)==1
s=s.replace(anchor, V2+'    return Object.assign(v2, nlVals, calmVals, userVals, {')

mount='  componentDidMount() { '
assert s.count(mount)==1
s=s.replace(mount, mount + "try { const hs = () => document.documentElement.classList.toggle('hdsolid', window.scrollY > 40); hs(); window.addEventListener('scroll', hs, { passive: true }); } catch (e) {} try { const H = document.documentElement; const all = () => { H.classList.add('jin'); ['ab','bq'].forEach(k => H.classList.add('rv-' + k)); }; const fl = () => { const el = document.querySelector('.jflow'); if (!el) return false; if (!('IntersectionObserver' in window)) { all(); return true; } const io = new IntersectionObserver((es) => { es.forEach(x => { const k = x.target.getAttribute('data-rv'); const c = k ? 'rv-' + k : 'jin'; if (x.isIntersecting && x.intersectionRatio >= 0.2) H.classList.add(c); else if (!x.isIntersecting) H.classList.remove(c); }); }, { threshold: [0, 0.2] }); io.observe(el); document.querySelectorAll('[data-rv]').forEach(n => io.observe(n)); return true; }; if (!fl()) setTimeout(fl, 300); } catch (e) { document.documentElement.classList.add('jin', 'rv-ab', 'rv-bq'); } ", 1)
s=s.replace("alt: 'Illustrated placeholder portrait", "alt: 'Placeholder portrait").replace("alt: 'Illustrated placeholder of a bearded brother counsellor'", "alt: 'Placeholder avatar until a photo is added'").replace("alt: 'Illustrated placeholder of a sister counsellor in hijab'", "alt: 'Placeholder avatar until a photo is added'")

_tl = "tlist = matched.map(p => ({ name: p.name, role: p.role, line: p.line,"
if _tl in s:
    s = s.replace(_tl, "tlist = matched.map(p => ({ name: p.name, role: String(p.role || '').split(' · ')[0], mode: String(p.role || '').split(' · ')[1] || 'Online', fee: money(p.fee), ph: /assets\\/img\\/therapist-/.test(String(p.img || '')) ? 'ph' : '', chipList: (p.chips || []).slice(0, 3).map(c => ({ c: c })), line: p.line,")
else:
    raise SystemExit('tlist anchor missing')

_sv = "svCards: SV.map((x, i) => ({ t: x.t, d: x.d, icon: SVI[i % 4] }))"
assert s.count(_sv) == 1, 'svCards'
s = s.replace(_sv, "svCards: SV.map((x, i) => ({ t: x.t, d: x.d, icon: SVI[i % 4], img: ['assets/img/svc-individual.webp', 'assets/img/svc-couple.webp', 'assets/img/svc-family.webp', 'assets/img/svc-child.webp'][i % 4], gimg: ['assets/img/icons/user-male-circle.webp', 'assets/img/icons/couple-heart.webp', 'assets/img/icons/family3.webp', 'assets/img/icons/children.webp'][i % 4] }))")

if 'assets/entry.js' not in s:
    s = s.replace('</head>', '<script src="assets/entry.js"></script>\n</head>', 1)
    s = s.replace('</body>', '<script src="assets/reveal.js" defer></script>\n</body>', 1)
s=text_fixes.apply(s)
open(D+'index.html','w').write(s)
print('written', len(s))
