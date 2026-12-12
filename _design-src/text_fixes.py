# Copy edits applied to every page at build time (grammar, consistency, placeholders).
# Phrase-level replacements only, so code is never touched.
FIXES = [
    # grammar
    ("How should we call you?", "What should we call you?"),
    ("all true honor and value comes from Allah", "all true honour and value come from Allah"),
    ("The reason we can be patient is because we have certainty", "We can be patient because we have certainty"),
    ("'Sabiru' (out-do others in patience", "'Sabiru' (outdo others in patience"),
    ("Cancelling later than 4 hours, or not joining, is not refunded.", "Cancelling less than 4 hours before, or not joining, is not refunded."),
    ("Database rules stop anyone else reading your notes.", "Database rules stop anyone else from reading your notes."),
    ("Session notes, payments settings", "Session notes, payment settings"),
    ("(verses through verification)", "(verses go through verification)"),
    ("Even Prophets felt fear.", "Even the Prophets felt fear."),
    ("The anxiety is a test, not a breaking sentence.", "The anxiety is a test, not a sentence meant to break you."),
    ("We’ll quietly match you with therapists who support it.", "We’ll quietly match you with therapists who can help with it."),
    (">Your matches.<", ">Your matches<"),
    # consistency: British English, as the rest of the site
    ("faith-centered", "faith-centred"),
    ("Personalized treatment plans", "Personalised treatment plans"),
    ("a short wellbeing tip", "a short well-being tip"),
    ("'Wellbeing tips'", "'Well-being tips'"),
    ("free and available anytime.", "free and available any time."),
    ("Take the first step toward a calmer heart", "Take the first step towards a calmer heart"),
    ("A sanctuary for mind, heart, and soul", "A sanctuary for mind, heart and soul"),
    ("source of honor, resilience", "source of honour, resilience"),
    ("source of honor and strength", "source of honour and strength"),
    ("in all of life's endeavors", "in all of life's endeavours"),
    ("It emphasizes that no sin", "It emphasises that no sin"),
    ("source of tranquility", "source of tranquillity"),
    ("bring tranquility to a grieving heart", "bring tranquillity to a grieving heart"),
    ("A tranquil heart is a patient heart, and tranquility is found", "A tranquil heart is a patient heart, and tranquillity is found"),
    ("bringing a unique tranquility (sakinah)", "bringing a unique tranquillity (sakinah)"),
    ("Islamic teachings, Quran, and Hadith", "Islamic teachings, the Qur’an and Hadith"),
    # typographic quotes in visible copy
    ("We'll recommend therapists who align with your needs", "We’ll recommend therapists who align with your needs"),
    ("What does 'spiritual integration' mean?", "What does ‘spiritual integration’ mean?"),
    # Calm Corner page removed
    ("I’m sorry it feels heavy right now. The Calm Corner has short exercises that can help in the moment: guided breathing, 5-4-3-2-1 grounding, a worry sorter and a tasbih counter. If this keeps coming back, talking with a therapist can really help.",
     "I’m sorry it feels heavy right now. Slow breathing, grounding yourself in what is around you, and a few quiet moments of dhikr can ease the weight. If this keeps coming back, talking with a therapist can really help."),
    ("choosing a therapist and Calm Corner exercises.", "choosing a therapist and what to expect from a session."),
]

import re as _re
SERVICE_POINTS = {
    'Couple therapy': ['Communication and conflict resolution', 'Pre-marriage guidance', 'Rebuilding trust and closeness'],
    'Family therapy': ['Healthier communication at home', 'Parenting support', 'Working through family conflict'],
    'Child therapy': ['Anxiety, mood and behaviour', 'School and friendship worries', 'Parents involved, with consent'],
}

CALM_DROP = [
    '<a href="calm-corner.html"><strong>Calm Corner</strong><span>Breathing, dhikr and calm tools</span></a>',
    '<a href="calm-corner.html" class="sub">Calm Corner</a>',
    '<a href="calm-corner.html">Calm Corner</a>',
    ", ['Grounding exercise', 'calm-corner.html']",
    "['Open Calm Corner', 'calm-corner.html'], ",
    "['Calm Corner', 'calm-corner.html?edit=1', 'calm-corner'], ",
    "'calm-corner': 'calm-corner.html', ",
    "'Calm Corner': 'calm-corner.html', ",
    "Calm: 'calm-corner', ",
    "'calm-corner': 'Calm Corner', ",
]


def drop_calm(s):
    for frag in CALM_DROP:
        s = s.replace(frag, '')
    # welcome page: the exercise button under Sakina's reply
    s = _re.sub(r'\s*<a href="calm-corner\.html" style="align-self[^>]*>\{\{reply\.game\}\}[^<]*</a>', '', s)
    # my-space side nav list
    s = s.replace("['Home', 'My sessions', 'Therapists', 'Calm Corner', 'Help']", "['Home', 'My sessions', 'Therapists', 'Help']")
    return s


# images above the fold stay eager; everything else loads when scrolled to
EAGER = ('logo-mark', 'ban-about', 'ban-help', 'ban-therapists')
_IMGTAG = _re.compile(r'<img (?![^>]*loading=)([^>]*?)>')


def lazyify(s):
    def one(m):
        attrs = m.group(1)
        if any(k in attrs for k in EAGER):
            if 'ban-' in attrs and 'fetchpriority' not in attrs:
                return '<img fetchpriority="high" ' + attrs + '>'
            return m.group(0)
        return '<img loading="lazy" decoding="async" ' + attrs + '>'
    return _IMGTAG.sub(one, s)



_LOGO = _re.compile(r'<img src="assets/img/logo-mark\.webp"([^>]*?)width="(\d+)" height="\d+"(?: style="[^"]*")?>')
def _logo_sq(m):
    w = int(m.group(2)); w = max(40, w - 2) if w < 48 else w
    return '<img src="assets/img/logo-mark.webp"%swidth="%d" height="%d" style="display:block;width:%dpx;height:%dpx">' % (m.group(1), w, w, w, w)

def apply(s):
    for a, b in FIXES:
        s = s.replace(a, b)
    s = drop_calm(s)
    s = s.replace('assets/img/logo-mark.png', 'assets/img/logo-mark.webp')
    s = _LOGO.sub(_logo_sq, s)
    s = lazyify(s)
    # one favicon link, not two
    _fav = '<link rel="icon" href="assets/img/icon.png">\n'
    while s.count(_fav) > 1:
        s = s.replace(_fav, '', 1)
    # Services tabs: fill the [YOUR PRICE] / [Feature] placeholders
    for name, pts in SERVICE_POINTS.items():
        pat = _re.compile(r"(\{ t: '" + _re.escape(name) + r"',[^}]*?)price: '\[YOUR PRICE\]', points: \['\[Feature from your services page\]','\[Feature\]','\[Feature\]'\]")
        s = pat.sub(lambda m: m.group(1) + "price: priceRange + ' per session', points: [" + ",".join("'" + p + "'" for p in pts) + "]", s)
    # Short labels joined by '&' in Title Case: 'Faith & doubts' -> 'Faith & Doubts'
    s = _AMP.sub(lambda m: m.group(1) + m.group(2) + m.group(3) + ' '.join(w[:1].upper() + w[1:] for w in m.group(4).split(' ')) + m.group(5), s)
    return s

_AMP = _re.compile(r"(['\">])([A-Z][a-z]+)( (?:&amp;|&) )([a-z]+(?: [a-z]+)?)(['\"<])")
