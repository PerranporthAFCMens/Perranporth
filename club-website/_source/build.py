#!/usr/bin/env python3
"""Builds the Perranporth AFC static site. Every page lives at the same path as on the live WordPress site."""
import os, html, shutil
OUT = os.environ.get('OUT') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
UP = 'https://www.perranporthafc.co.uk/wp-content/uploads/'
E = html.escape
# BASE: URL prefix when the site lives in a subfolder (e.g. '/Perranporth/club-website'). Empty for a real domain.
BASE = (os.environ.get('BASE') or '').rstrip('/')

NAV = [
  ('Home', '/', None),
  ('Teams', None, [
    ('Senior', None), ('First Team', '/reserves/'), ('Second Team', '/second-team/'),
    ('Youth', None), ('Under 14s Thunder', '/under-12s-thunder/'), ('Under 12s Timberwolves', '/under-10s/'),
    ('Under 11s Predators', '/under-9s/'), ('Under 9s Supersonics', '/under-7s/'),
    ('Under 7s Pirates', '/perranporth-youth-u7s-pirates/'), ('NexGen @ Perranporth AFC', '/nexgen-perranporth-afc/')]),
  ('Club', None, [('History', '/history/'), ('Personnel', '/personnel/'), ('Hall of Fame', '/hall-of-fame/'),
                  ('Gallery', '/gallery/'), ('The Thirsty Pilchard', '/the-thirsty-pilchard/')]),
  ('News', '/news/', None),
  ('Contact', '/contact/', None),
]
FB = 'https://www.facebook.com/groups/306421129440753/'
TW = 'https://twitter.com/PerranporthAfc'

def nav_html(cur):
    out = []
    for label, href, sub in NAV:
        if sub:
            active = any(h == cur for _, h in sub)
            items = ''.join(f'<span class="dd-h">{E(l)}</span>' if h is None else
                            f'<a href="{h}"{" aria-current=page" if h==cur else ""}>{E(l)}</a>' for l, h in sub)
            out.append(f'<li class="has-dd{" on" if active else ""}"><button type="button" class="dd-btn" aria-expanded="false">{label} <span aria-hidden="true">▾</span></button><div class="dd">{items}</div></li>')
        else:
            cls = ' class="cta"' if label == 'Contact' else ''
            cur_attr = ' aria-current="page"' if href == cur else ''
            out.append(f'<li><a href="{href}"{cls}{cur_attr}>{label}</a></li>')
    return '<ul>' + ''.join(out) + '</ul>'

def page(path, title, body, desc='', hero=None):
    hero_html = ''
    if hero:
        eyebrow, h1, sub = hero
        n = sum(map(ord, path)) % 22
        hero_html = f'<div class="phero" style="--img:url(/assets/ground.jpg)"><div class="wrap"><div class="eyebrow">{eyebrow}</div><h1>{h1}</h1>{f"<p>{sub}</p>" if sub else ""}</div></div>'
    full_title = 'Perranporth AFC' if path == '/' else f'{title} | Perranporth AFC'
    doc = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{E(full_title)}</title>
<meta name="description" content="{E(desc or 'Perranporth AFC, senior and youth football at Ponsmere Valley, Perranporth, Cornwall.')}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Nunito+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="icon" href="/assets/crest.jpg">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topstrip"><div class="wrap"><span>Ponsmere Valley, Perranporth</span><span><a href="/the-thirsty-pilchard/">The Thirsty Pilchard</a> · <a href="/contact/">Join the club</a></span></div></div>
<header class="site">
  <div class="wrap bar">
    <a class="brand" href="/"><img class="crest" src="/assets/crest.jpg" alt="Perranporth AFC crest" width="48" height="48"><span><b>Perranporth AFC</b><small>Ponsmere Valley · Perranporth</small></span></a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="mainnav">☰ <span>Menu</span></button>
    <nav id="mainnav" aria-label="Main">{nav_html(path)}</nav>
  </div>
</header>
<main id="main">
{hero_html}
{body}
</main>
<footer class="site">
  <div class="wrap">
    <div class="fgrid">
      <div><a class="brand" href="/"><img class="crest" src="/assets/crest.jpg" alt="Perranporth AFC crest" width="48" height="48"><span><b>Perranporth AFC</b></span></a>
        <p class="faddr">Ponsmere Valley, Perranporth, Cornwall</p>
        <p class="faddr"><a href="tel:07807908504">07807 908504</a></p></div>
      <div><h4>Teams</h4><ul>
        <li><a href="/reserves/">First Team</a></li><li><a href="/second-team/">Second Team</a></li>
        <li><a href="/under-12s-thunder/">Under 14s Thunder</a></li><li><a href="/under-10s/">Under 12s Timberwolves</a></li>
        <li><a href="/under-9s/">Under 11s Predators</a></li><li><a href="/under-7s/">Under 9s Supersonics</a></li>
        <li><a href="/perranporth-youth-u7s-pirates/">Under 7s Pirates</a></li><li><a href="/nexgen-perranporth-afc/">NexGen</a></li></ul></div>
      <div><h4>Club</h4><ul>
        <li><a href="/history/">History</a></li><li><a href="/personnel/">Personnel</a></li><li><a href="/hall-of-fame/">Hall of Fame</a></li>
        <li><a href="/gallery/">Gallery</a></li><li><a href="/the-thirsty-pilchard/">The Thirsty Pilchard</a></li>
        <li><a href="/news/">News</a></li><li><a href="/contact/">Contact</a></li></ul></div>
      <div><h4>Follow us</h4><ul><li><a href="{FB}">Facebook</a></li><li><a href="{TW}">X / Twitter</a></li></ul></div>
    </div>
    <div class="legal"><span>© Perranporth AFC</span><span>Preview of the new club website</span></div>
  </div>
</footer>
<script src="/assets/site.js"></script>
</body>
</html>'''
    d = os.path.join(OUT, path.strip('/'))
    os.makedirs(d, exist_ok=True)
    if BASE:
        doc = doc.replace('href="/', f'href="{BASE}/').replace('src="/', f'src="{BASE}/')
    with open(os.path.join(d, 'index.html'), 'w') as f:
        f.write(doc)

def section(inner, cls=''):
    return f'<section class="{cls}"><div class="wrap">{inner}</div></section>'

def table(rows, us='Perranporth', compact=False):
    head = '<tr><th>#</th><th class="l">Team</th><th>P</th>' + ('' if compact else '<th class="hide-s">W</th><th class="hide-s">D</th><th class="hide-s">L</th><th class="hide-s">F</th><th class="hide-s">A</th><th>GD</th>') + '<th>Pts</th></tr>'
    body = ''
    for r in rows:
        pos, team, p, w, d, l, f, a, gd, pts = r
        cls = ' class="us"' if team.startswith(us) else ''
        mid = '' if compact else f'<td class="hide-s">{w}</td><td class="hide-s">{d}</td><td class="hide-s">{l}</td><td class="hide-s">{f}</td><td class="hide-s">{a}</td><td>{gd}</td>'
        body += f'<tr{cls}><td>{pos}</td><td class="l">{E(team)}</td><td>{p}</td>{mid}<td><b>{pts}</b></td></tr>'
    return f'<div class="tscroll"><table class="league">{head}{body}</table></div>'

# Tables and results as of 1 Dec 2026 (from FA Full-Time screenshots Adam sent). Points = 3W + D.
FIRST = [(1, 'Holman SC 1st', 10, 8, 1, 1, 24, 9, '+15', 25), (2, 'Porthleven 2nd', 12, 6, 2, 4, 29, 31, '-2', 20), (3, 'Mawnan 1st', 6, 6, 0, 0, 32, 2, '+30', 18), (4, 'Perranporth 1st', 8, 5, 2, 1, 25, 7, '+18', 17), (5, 'Goonhavern Athletic 1st', 9, 5, 1, 3, 25, 19, '+6', 16), (6, 'Newlyn Non-Athletico 1st', 10, 4, 2, 4, 25, 25, '0', 14), (7, 'Illogan RBL 2nd', 10, 4, 2, 4, 17, 20, '-3', 14), (8, 'Lizard Argyle 1st', 9, 4, 1, 4, 18, 23, '-5', 13), (9, 'RNAS Culdrose 1st', 8, 4, 0, 4, 23, 17, '+6', 12), (10, 'Probus 1st', 10, 3, 2, 5, 16, 19, '-3', 11), (11, 'West Cornwall 1st', 9, 3, 1, 5, 26, 21, '+5', 10), (12, 'Frogpool & Cusgarne 1st', 10, 2, 3, 5, 22, 28, '-6', 9), (13, 'St Buryan 1st', 9, 2, 1, 6, 20, 41, '-21', 7), (14, 'Wendron United 3rd', 9, 2, 1, 6, 11, 34, '-23', 7), (15, 'Falmouth United 1st', 7, 0, 1, 6, 5, 22, '-17', 1)]
SECOND = [(1, 'Mawgan 1st', 9, 6, 1, 2, 31, 15, '+16', 19), (2, 'Pendeen Rovers 2nd', 7, 6, 0, 1, 15, 11, '+4', 18), (3, 'Falmouth DC 1st', 10, 5, 2, 3, 28, 25, '+3', 17), (4, 'Hayle 2nd', 8, 5, 1, 2, 33, 16, '+17', 16), (5, 'Holman SC 2nd', 7, 5, 0, 2, 50, 16, '+34', 15), (6, 'Perranporth 2nd', 10, 4, 1, 5, 27, 27, '0', 13), (7, 'Mawnan 2nd', 7, 3, 2, 2, 17, 18, '-1', 11), (8, 'Mullion 2nd', 7, 3, 1, 3, 18, 18, '0', 10), (9, 'Perranwell 2nd', 9, 3, 1, 5, 17, 24, '-7', 10), (10, 'St Just 2nd', 6, 2, 0, 4, 8, 17, '-9', 6), (11, 'Lanner 1st', 5, 1, 1, 3, 17, 19, '-2', 4), (12, 'St Agnes 2nd', 10, 1, 1, 8, 15, 38, '-23', 4), (13, 'Dropship 2nd', 7, 1, 1, 5, 8, 40, '-32', 4)]
RESULTS1 = [
 ('Sat 14 Nov 2026', 'St Piran League Div 1 West', 'West Cornwall 1st', 'H', '3–0', 'W', ''),
 ('Sat 7 Nov 2026', 'St Piran League Div 1 West', 'Porthleven 2nd', 'H', '1–1', 'D', ''),
 ('Sat 31 Oct 2026', 'St Piran League Div 1 West', 'St Buryan 1st', 'H', '7–1', 'W', ''),
 ('Sat 24 Oct 2026', 'St Piran League Div 1 West', 'Illogan RBL 2nd', 'A', '1–2', 'L', ''),
 ('Sat 17 Oct 2026', 'St Piran League Div 1 West', 'Porthleven 2nd', 'A', '1–1', 'D', ''),
 ('Sat 10 Oct 2026', 'St Piran League Div 1 West', 'Falmouth United 1st', 'A', '6–0', 'W', ''),
 ('Sat 26 Sep 2026', 'St Piran League Div 1 West', 'RNAS Culdrose 1st', 'A', '3–2', 'W', ''),
 ('Sat 19 Sep 2026', 'Cup', 'Dropship 1st', 'H', '0–2', 'L', ''),
 ('Sat 12 Sep 2026', 'St Piran League Div 1 West', 'Wendron United 3rd', 'A', '3–0', 'W', ''),
 ('Sat 5 Sep 2026', 'Cup', 'Illogan RBL 2nd', 'H', '1–2', 'L', ''),
]
RESULTS2 = [
 ('Sat 28 Nov 2026', 'St Piran League Div 2 West', 'Lanner 1st', 'H', '5–4', 'W', ''),
 ('Sat 21 Nov 2026', 'St Piran League Div 2 West', 'Hayle 2nd', 'H', '0–1', 'L', ''),
 ('Sat 7 Nov 2026', 'St Piran League Div 2 West', 'Pendeen Rovers 2nd', 'A', '1–2', 'L', ''),
 ('Sat 17 Oct 2026', 'St Piran League Div 2 West', 'Mawgan 1st', 'H', '1–5', 'L', ''),
 ('Sat 26 Sep 2026', 'Cup', 'Helston Athletic Old Boys', 'A', '0–7', 'L', ''),
 ('Sat 19 Sep 2026', 'St Piran League Div 2 West', 'Falmouth DC 1st', 'A', '2–1', 'W', ''),
 ('Sat 12 Sep 2026', 'St Piran League Div 2 West', 'Hayle 2nd', 'A', '2–7', 'L', ''),
 ('Sat 5 Sep 2026', 'St Piran League Div 2 West', 'Mullion 2nd', 'A', '3–5', 'L', ''),
 ('Sat 29 Aug 2026', 'St Piran League Div 2 West', 'Mawnan 2nd', 'H', '1–1', 'D', ''),
 ('Tue 25 Aug 2026', 'St Piran League Div 2 West', 'St Agnes 2nd', 'H', '6–1', 'W', ''),
 ('Sat 22 Aug 2026', 'St Piran League Div 2 West', 'Dropship 2nd', 'H', '6–0', 'W', ''),
]

def results_list(rows):
    out = ''
    for date, comp, opp, ha, score, res, goals in rows:
        if ha == 'A':
            score = '–'.join(reversed(score.split('–')))
        out += f'''<div class="fx"><div class="fx-d">{date}<small>{E(comp)}</small></div>
<div class="fx-m"><span>{"Perranporth" if ha=="H" else E(opp)}</span><span class="sc r{res}">{score}</span><span>{E(opp) if ha=="H" else "Perranporth"}</span></div>
<div class="fx-g">{("⚽ " + E(goals)) if goals else ""}</div></div>'''
    return f'<div class="fxlist">{out}</div>'

def people(groups):
    out = ''
    for role, names in groups:
        out += f'<div class="person"><div class="role">{E(role)}</div><div class="names">{E(", ".join(names))}</div></div>'
    return f'<div class="people">{out}</div>'

def empty_note(what):
    return f'<div class="soon"><b>Coming soon.</b> {what} <a href="/contact/">Get in touch</a> if you want to help or join.</div>'

def side(items):
    return '<aside class="side">' + ''.join(f'<div class="sbox"><h3>{t}</h3>{c}</div>' for t, c in items) + '</aside>'

def two(main, aside):
    return f'<div class="two"><div class="prose">{main}</div>{aside}</div>'

JOIN = ('Want to play?', '<p>New players are always welcome, from Under 7s up to senior football.</p><a class="btn gold" href="/contact/">Contact the club</a>')

# ---------- HOME ----------
G1 = ['70582420_10219515113613073_6642002241332969472_n-1','69637819_10219515065411868_2243722629468913664_n-1','69676177_10219515061651774_7246362594385068032_n-1','69874110_10219515056211638_3747135820734136320_n-1','69468187_10219515064211838_3503282047412076544_n-1','69390717_10219515112333041_2398330684641902592_n-1','69537016_10219515055491620_7206192697273483264_n','69338068_10219515066571897_3740765619729989632_n','69300642_10219515057771677_370408918888742912_n-1','69407773_10219515056691650_5926429379507781632_n-1']
G2 = ['67783529_10219362015585718_6590256045854031872_o','67786298_10219362628081030_5648080245635416064_o','67793672_10219362093027654_8096498911897714688_o','67969892_10219362036546242_6270541467773566976_o','68326786_10219362018385788_6902948129067237376_o','68510102_10219362251351612_8010052851000672256_o','68540399_10219362437036254_8769404460502876160_o','68616021_10219362200470340_5721697952183877632_o','68857130_10219362484077430_8994041433451134976_o','69273760_10219362501237859_6827712714496802816_o','67894826_10219361839261310_6797241802727358464_o','67821271_10219361847381513_7135322240786104320_o']

first_top = [r for r in FIRST if r[0] <= 5]
def ph(i):
    f = (G1 + G2)[i % len(G1 + G2)]
    return f"{UP}2020/08/{f}.jpg"
home = f'''
<div class="hero split"><div class="wrap">
  <div class="hero-card">
    <div class="eyebrow">Ponsmere Valley · Perranporth</div>
    <h1>Your club by the sea</h1>
    <p>Two men's sides, youth football from Under 7s to Under 14s, and the Thirsty Pilchard bar. Everyone's welcome at Perranporth AFC.</p>
    <div class="btns"><a class="btn" href="/contact/">Join the club</a><a class="btn line" href="/the-thirsty-pilchard/">Visit the bar</a></div>
  </div>
  <figure class="hero-photo"><img src="/assets/cup-winners.jpg" alt="Perranporth First Team celebrate winning the Cornwall Junior Cup, 2–1 against Lizard Argyle" width="1080" height="608"><figcaption>🏆 Cornwall Junior Cup winners</figcaption></figure>
</div></div>
''' + section(f'''<div class="intro">
  <div class="intro-txt"><div class="eyebrow">Welcome</div><h2>More than a football club</h2>
  <p class="lead">Since 1906 Perranporth AFC has been where the village comes together. Kids learn the game on a Saturday morning, the senior sides play in the St Piran's League, and everyone ends up in the Pilchard afterwards.</p>
  <p>We're run by volunteers, and there's always room for one more, whether you want to play, coach, help behind the bar or cheer from the touchline.</p>
  <a class="more" href="/history/">Our story since 1906</a></div>
  <div class="collage two-up"><img src="/assets/ground.jpg" alt="Ponsmere Valley, our ground, with Perranporth beach behind" loading="lazy"><img src="/assets/champions.jpg" alt="Perranporth First Team, league champions" loading="lazy"></div>
</div>''') + section('''<div class="head"><div><div class="eyebrow">Youth football</div><h2>Football for every age</h2></div>
<p>Our youth section is the heart of the club. Training is friendly, coaches are DBS checked, and new players are always welcome.</p></div>
<div class="ages">''' + ''.join(
  f'<a class="age" href="{h}"><span class="age-n">{a}</span><b>{n}</b><small>{l}</small></a>' for h, a, n, l in [
  ('/perranporth-youth-u7s-pirates/','U7','Pirates','Mini football'),
  ('/under-7s/','U9','Supersonics','Cornwall Youth League'),
  ('/under-9s/','U11','Predators','Cornwall Youth League'),
  ('/under-10s/','U12','Timberwolves','Cornwall Youth League'),
  ('/under-12s-thunder/','U14','Thunder','Cornwall Youth League'),
  ('/nexgen-perranporth-afc/','NG','NexGen','Development sessions')]) + '''</div>
<div class="ages-cta"><span>Not sure which team is right for your child?</span><a class="btn" href="/contact/">Ask our youth coaches</a></div>''', 'cream') + section(f'''<div class="pilchard" style="--img:url('/assets/ground.jpg')">
<div class="pil-txt"><div class="eyebrow">The clubhouse bar</div><h2>The Thirsty Pilchard</h2>
<p>Pre-match pints, post-match chat and a warm welcome for members, visitors and away fans. Run by our volunteers, with every penny going back into the club.</p>
<div class="btns"><a class="btn" href="/the-thirsty-pilchard/">Opening times and hire</a></div></div></div>''') + section(f'''<div class="head"><div><div class="eyebrow">What's on</div><h2>Around the club</h2></div><a class="more" href="/news/">All club news</a></div>
<div class="news">
  <a class="post" href="/hall-of-fame/"><img src="{UP}2026/01/Hall-of-fame-25-5-1-1024x576.png" alt="Hall of Fame 2025" loading="lazy"><div class="txt"><div class="tag">Club night</div><h3>Hall of Fame</h3><p class="meta">Our yearly celebration of the people who built the club. Nominations for 2026 are open.</p></div></a>
  <a class="post" href="/nexgen-perranporth-afc/"><img src="{UP}2026/01/1-1024x576.png" alt="NexGen at Perranporth AFC" loading="lazy"><div class="txt"><div class="tag">Youth</div><h3>NexGen @ Perranporth AFC</h3><p class="meta">Development sessions for young players who want to take the next step.</p></div></a>
  <a class="post" href="/under-7s/"><img src="{ph(20)}" alt="Youth football at Perranporth" loading="lazy"><div class="txt"><div class="tag">Youth</div><h3>Supersonics and Patches the Giraffe</h3><p class="meta">Our Under 9s raise awareness of NF1 on the back of every shirt.</p></div></a>
</div>''') + section(f'''<div class="head"><div><div class="eyebrow">Saturday football</div><h2>Our senior sides</h2></div></div>
<div class="seniors">
  <a class="snr" href="/reserves/"><img src="/assets/champions.jpg" style="object-position:center 30%" alt="First Team" loading="lazy"><div><small>St Piran's League Div 1 West</small><b>First Team</b><span class="pill">4th · Last result: Perranporth 3–0 West Cornwall</span></div></a>
  <a class="snr" href="/second-team/"><img src="{ph(18)}" alt="Second Team" loading="lazy"><div><small>St Piran's League Div 2 West</small><b>Second Team</b><span class="pill">6th · Last result: Perranporth 5–4 Lanner</span></div></a>
</div>''', 'cream') + section('''<div class="head"><div><div class="eyebrow">Get involved</div><h2>There's a place for you here</h2></div></div>
<div class="involve">
<a href="/contact/"><span>⚽</span><b>Play</b><p>Men's football, and youth teams from Under 7s.</p></a>
<a href="/contact/"><span>📋</span><b>Coach</b><p>Help run a youth team. We'll support your badges and DBS.</p></a>
<a href="/personnel/"><span>🍺</span><b>Volunteer</b><p>Bar shifts, matchdays, pitch days and events.</p></a>
<a href="/contact/"><span>🤝</span><b>Sponsor</b><p>Put your business on a shirt, a board or a team.</p></a>
</div>''') + section(''.join(['<div class="strip">'] + [f'<a href="/gallery/"><img src="{ph(i)}" alt="Club photo" loading="lazy"></a>' for i in (1,5,11,14,17,21)] + ['</div><div class="center"><a class="more" href="/gallery/">See the gallery</a></div>']), 'tight') + section(f'''<div class="head"><div><div class="eyebrow">Thank you</div><h2>Our sponsors</h2></div><a class="more" href="/contact/">Sponsor the club</a></div>
<div class="sponsors"><a class="sp" href="https://oakley-builders.co.uk/"><img src="{UP}2025/03/Oakley-Builders-Contractors-SW-Ltd-Logo-scaled.webp" alt="Oakley Builders" loading="lazy"></a><a class="sp txt" href="/hall-of-fame/">Perran Signs</a></div>''', 'cream')
page('/', 'Home', home)

# ---------- FIRST TEAM ----------
page('/reserves/', 'First Team', two(
  f'<h2>League table 2026/27</h2><p class="meta">St Piran League Division 1 West</p>{table(FIRST)}'
  f'<h2>Results 2026/27</h2>{results_list(RESULTS1)}',
  side([('Management', people([('Manager', ['Adam Turner'])])), JOIN])),
  hero=('Senior · St Piran League Div 1 West', 'First Team', 'Perranporth AFC First Team, season 2026/27.'))

# ---------- SECOND TEAM ----------
page('/second-team/', 'Second Team', two(
  f'<h2>League table 2026/27</h2><p class="meta">St Piran League Division 2 West</p>{table(SECOND)}'
  f'<h2>Results 2026/27</h2>{results_list(RESULTS2)}',
  side([('Management', people([('Managers', ['Martin Jeffers', 'Warren Sarjantson'])])), JOIN])),
  hero=('Senior · St Piran League Div 2 West', 'Second Team', 'Perranporth AFC Second Team, season 2026/27.'))

# ---------- YOUTH ----------
CYFL = '<a href="https://www.cornwallyouthfootballleague.com/">Cornwall Youth Football League</a>'
page('/under-12s-thunder/', 'Under 14s Thunder', two(
  f'''<p class="lead">Thunder play in League 1 West of the {CYFL}.</p>
<p>The team was formed in 2021/22 as a second side for the age group, so more players could get regular game time. Today they are the club's only team at this age.</p>
<p>Manager Dan Tommasi has more than 14 years of experience in youth football.</p>
<h2>Days out</h2>
<p>Last season the squad took part in a "Play on the Pitch" event at the Emirates Stadium and scored the first goal of the tournament in their age group. The year before, they did the same at Chelsea. An end-of-season trip to Aston Villa, with a training session and stadium tour, is planned.</p>''',
  side([('Coaching team', people([('Manager', ['Dan Tommasi'])])), JOIN])),
  hero=('Youth · Under 14s', 'Thunder', 'League 1 West, Cornwall Youth Football League.'))

page('/under-10s/', 'Under 12s Timberwolves', two(
  f'''<p class="lead">The Timberwolves play in the {CYFL}.</p>
<p>The team started at Under 8s in the Kernow Youth Football League and moved to the Cornwall Youth Football League for 2023/24. Most of the players come from across Mid-Cornwall and many were new to football when they joined.</p>
<p>The focus is on having fun and developing as players and as a team.</p>
<h2>Sponsor</h2>
<p>The Timberwolves are proudly sponsored by <a href="https://oakley-builders.co.uk/">Oakley Builders</a>.</p>
<a class="splogo" href="https://oakley-builders.co.uk/"><img src="{UP}2025/03/Oakley-Builders-Contractors-SW-Ltd-Logo-scaled.webp" alt="Oakley Builders" loading="lazy"></a>''',
  side([('Coaching team', people([('Manager', ['Donovan Hodgkin']), ('Coach', ['Guy Bonham'])])), JOIN])),
  hero=('Youth · Under 12s', 'Timberwolves', 'Sponsored by Oakley Builders.'))

page('/under-9s/', 'Under 11s Predators', two(
  f'<p class="lead">The Predators are Perranporth\'s Under 11s side, playing in the {CYFL}.</p>' + empty_note('A full team profile, fixtures and photos for the Predators will be added here.'),
  side([('Coaching team', people([('Manager', ['Craig Shorter']), ('Assistant Manager', ['Donovan Hodgkin'])])), JOIN])),
  hero=('Youth · Under 11s', 'Predators', 'Cornwall Youth Football League.'))

page('/under-7s/', 'Under 9s Supersonics', two(
  '''<p class="lead">The Supersonics started six months earlier than most teams their age, with 13 players on a cold February morning.</p>
<p>Twelve of those original thirteen are still with the team, along with a couple of new additions. They play and train with real energy, and the club is especially proud of their sportsmanship.</p>
<h2>Patches the Giraffe</h2>
<p>The team plays in white, with their mascot Patches the Giraffe on the back of every shirt. Patches raises awareness of NF1 (neurofibromatosis type 1) for the manager's daughter.</p>
<p><a class="btn navy" href="https://www.childhoodtumourtrust.org.uk/">Supporting children and families affected by NF1</a></p>''',
  side([('Coaching team', people([('Manager', ['Philip Vowell'])])), JOIN])),
  hero=('Youth · Under 9s', 'Supersonics', 'Proudly wearing Patches the Giraffe.'))

page('/perranporth-youth-u7s-pirates/', 'Under 7s Pirates', two(
  '<p class="lead">The Pirates are where it all starts: fun, friendly football for our youngest players.</p>' + empty_note('Training times and details for the Under 7s will be added here.'),
  side([('Coaching team', people([('Coaches', ['Dan Tommasi', 'Harry Tommasi', 'James Howes'])])), JOIN])),
  hero=('Youth · Under 7s', 'Pirates', 'Mini football at Perranporth AFC.'))

page('/nexgen-perranporth-afc/', 'NexGen @ Perranporth AFC', two(
  f'<img class="wide" src="{UP}2026/01/1-1024x576.png" alt="NexGen at Perranporth AFC">',
  side([('Contact', people([('NexGen lead', ['Ross Maynard'])])), JOIN])),
  hero=('Development', 'NexGen @ Perranporth AFC', None))

# ---------- HISTORY ----------
TL = [
 ('1904', 'A strong Perranporth side sets its sights on the Dunn Cup in the Mining Division League, with players including Tamblyn, Mitchell, Hawkey, Benny, Chudleigh and Cocking.'),
 ('1906–07', 'The ambition is realised and the Dunn Cup comes to Perranporth.'),
 ('1921–22', 'The Dunn Cup is won again. Mitchell, Chudleigh, Holmes, Kimber and Penna, some of whom played for the County, are joined over the years by Art Coward, Ginger Glanville, Archie Richards and Jack Dyer.'),
 ('After the war', 'Local lads and servicemen play friendlies until a meeting is called to form an official team. A ground is promised and committee members build new goalposts.'),
 ('1952–53', 'The Dunn Cup is shared with Helston.'),
 ('1955', 'The club plays at Trevellance Farm, Bolingey. Chairman Fergie Bown, Treasurer R. Kent, and joint secretaries J.D. Bice and F. Trebilcock.'),
 ('1956', 'Lack of money forces the club to close.'),
 ('1968', 'Ron Good asks Vic Coulson to call a meeting at the Memorial Hall annex to reform the club. Vic becomes Treasurer and Chrissie Bebbington President. Chrissie donates a trophy for the member who does most for the club, still awarded today.'),
 ('Sunday League years', 'Two seasons in the Truro and District Sunday League, with many games at Penhale Army Camp, including a 6–4 win over a Bullers Arms side unbeaten for two years.'),
 ('Cligga', 'Back in the Mining Division with two teams at Cligga. Councillor Ted Rilstone finds a pitch, farmer Jeff Tredinnick clears it, and an old roadside café from the Redruth by-pass is rebuilt as changing rooms with showers. The club later builds its own Social Club, led by Paul Bice, Colin Chase and Ron Good.'),
 ('Plymouth Argyle', 'The full Plymouth Argyle first team visits Cligga. Perranporth lose 10–3, with goals from Rod Brooks and Eddie Watkins, followed by a dinner dance at the Apollo Club.'),
 ('Ponsmere Valley', 'After a spell in the Falmouth and Helston League, the club moves to its current home at Ponsmere Valley and builds a new Social Club there.'),
 ('1990–91', 'Lockhart Cup winners, beating Penryn in the semi-final and Constantine 3–1 in the final.'),
 ('1992', 'New dressing rooms are completed after a fundraising drive.'),
 ('2004', 'Promotion into senior football after a dramatic end to the FHFL Division 1 season, plus a Junior Cup final narrowly lost to Godolphin.'),
 ('Combination years', 'After three seasons in the Combination, a record-breaking promotion to SWPL Division 1 West, along with the Combination League Cup and the Evely Cup.'),
 ('SWPL', 'Division 1 West champions in the first season. After six years the club returns to the Combination.'),
 ('2016–17', 'Supplementary Cup winners, after Lee Denton and Justin Miles take charge late in the season.'),
 ('2017–18', 'Combination League champions for the first time in ten years, and League Cup finalists against St. Day.'),
]
tl_html = '<ol class="timeline">' + ''.join(f'<li><div class="yr">{E(y)}</div><div class="ev">{E(t)}</div></li>' for y, t in TL) + '</ol>'
page('/history/', 'History', section('<div class="narrow">' +
  '<p class="lead">Football has been played in Perranporth for well over a century. This history draws on the account written by Vic Coulson, who reformed the club in 1968.</p>'
  + tl_html + '<p class="meta">With thanks to Mike Trevethan, Glenn Mather, Dave Millward and the sponsors who supported the club through the years, including Westcountry Automatics, Intertile, St Agnes, Ponsmere Hotel, Waterside Kitchens and Perran Associates.</p></div>'),
  hero=('Since 1904', 'Club history', 'From the Dunn Cup to Ponsmere Valley.'))

# ---------- CONTACT ----------
page('/contact/', 'Contact', section(f'''<div class="two"><div class="prose">
<h2>Get in touch</h2>
<p>Sam Harper is the Football Secretary and the main contact for the club.</p>
<div class="cbtns"><a class="btn gold" href="tel:07807908504">Call 07807 908504</a><a class="btn navy" href="mailto:samharper21@hotmail.co.uk">Email Sam</a></div>
<p class="meta">Youth football and Hall of Fame enquiries: <a href="mailto:perranporthyouthafc@yahoo.com">perranporthyouthafc@yahoo.com</a></p>
<h2>Find us</h2>
<div class="map"><iframe title="Map of Perranporth AFC" loading="lazy" src="https://maps.google.com/maps?q=50.3456,-5.1483&z=15&output=embed"></iframe></div>
<div class="dirs">
<div><h3>From Devon and East Cornwall</h3><ol>
<li>At Carland Cross roundabout, take the second exit onto the A30.</li>
<li>At Boxeater junction, turn right onto the B3285.</li>
<li>Go into Goonhavern and turn left at the junction with the A3075.</li>
<li>At the double mini roundabout, take the third exit onto the B3285 Perranporth Road.</li>
<li>Pass the entrance to Perranporth Golf Club car park on your right.</li>
<li>Take the first left into Budnic Estate, then the first right.</li></ol></div>
<div><h3>From West Cornwall</h3><ol>
<li>At Chiverton Cross roundabout, take the second exit onto the A3075.</li>
<li>At Pendown crossroads, turn left onto the A3284 towards Perranporth.</li>
<li>Pass Liskey Hill Caravan Park on your left and continue down Liskey Hill.</li>
<li>At the bottom, by the Boating Lake, turn sharp right into the village centre.</li>
<li>At the mini roundabout by the Co-op, take the first exit and follow the road past the Texaco garage.</li>
<li>Take the next right, then the next right again.</li></ol></div>
</div></div>
{side([('Follow us', f'<p><a href="{FB}">Facebook group</a><br><a href="{TW}">X / Twitter</a></p>'), ('Sponsorship', '<p>Interested in sponsoring a team? Ask for Lucy Johnson.</p>')])}</div>'''),
  hero=('Ponsmere Valley · Perranporth', 'Contact', None))

# ---------- NEWS ----------
page('/news/', 'News', section('<div class="narrow">' + empty_note('Match reports and club news will appear here.') +
  f'<p>For the latest updates, follow the club on <a href="{FB}">Facebook</a> and <a href="{TW}">X / Twitter</a>.</p></div>'),
  hero=('Perranporth AFC', 'News', None))

# ---------- PERSONNEL ----------
PERS = [('President',['Matt Burrell']),('Joint Chairmen',['Dan Tommasi','Sam Harper']),('Vice Chairman',['Glenn Mather']),
 ('Club Secretary',['Sam Harper']),('Head of Football',['Dan Tommasi']),('Club Welfare Officer and Youth Secretary',['Gemma Tommasi']),
 ('Treasurer',['Jackie Purland']),('Sponsorship',['Lucy Johnson'])]
TEAMS = [('First Team',['Adam Turner']),('Second Team',['Martin Jeffers','Warren Sarjantson']),
 ('Under 14s Thunder',['Dan Tommasi (Manager)']),('Under 12s Timberwolves',['Donovan Hodgkin (Manager)','Guy Bonham (Coach)']),
 ('Under 11s Predators',['Craig Shorter (Manager)','Donovan Hodgkin (Assistant Manager)']),('Under 9s Supersonics',['Philip Vowell (Manager)']),
 ('Under 7s',['Dan Tommasi','Harry Tommasi','James Howes']),('NexGen @ Perranporth',['Ross Maynard'])]
OTHER = [('General Committee',['Jamie Richards','Gary Andrew','Craig Shorter','George Parkes','Gemma Tommasi','Adam Turner','Dan Gilbert','Gavin Counter','Jackie Mather','Glenn Mather','Lucy Johnson','Marcus Jones','Martin Jeffers','Donovan Hodgkin','Warren Sarjantson']),
 ('Bar Staff',['Dan Tommasi','Gemma Tommasi','Sam Harper','Lucy Johnson','Marcus Jones','Gavin Counter']),('Groundsman',['Gary Andrew']),
 ('Club Assistant Referee',['Jamie Richards']),('Website and Social Media',['Dan Tommasi','Gemma Tommasi','Jamie Richards'])]
page('/personnel/', 'Personnel', section(f'<h2>Club officers</h2>{people(PERS)}<h2>Team management</h2>{people(TEAMS)}<h2>Committee and volunteers</h2>{people(OTHER)}'),
  hero=('The people behind the club', 'Personnel', None))

# ---------- HALL OF FAME ----------
page('/hall-of-fame/', 'Hall of Fame', section(f'''<div class="two"><div class="prose">
<p class="lead">The Hall of Fame is an annual night at the club where current and former members come together to celebrate the people who have made Perranporth AFC what it is.</p>
<p>It began in 2024, when six club icons were inducted. Each year more names are added in thanks for their achievements and their work for the club.</p>
<video class="wide" controls preload="none" poster="{UP}2025/03/Perranporth-afc-1024x576.png"><source src="{UP}2026/01/Perranporth-AFC-4.mp4" type="video/mp4"></video>
<div class="gal2"><img src="{UP}2025/03/1-1024x576.png" alt="Hall of Fame inductees 2024" loading="lazy"><img src="{UP}2026/01/Hall-of-fame-25-5-1-1024x576.png" alt="Hall of Fame 2025" loading="lazy"></div>
<p>Thank you to <b>Perran Signs</b> for sponsoring the 2024 and 2025 events.</p></div>
{side([('Nominate someone', '<p>Nominations and enquiries about the 2026 Hall of Fame go to Dan Tommasi.</p><a class="btn gold" href="mailto:perranporthyouthafc@yahoo.com">Email a nomination</a>'), ('2026 inductees', f'<p>Follow the club on <a href="{FB}">Facebook</a> to find out who joins the Hall of Fame next.</p>')])}</div>'''),
  hero=('Since 2024', 'Hall of Fame', 'Celebrating the people who built the club.'))

# ---------- GALLERY ----------
def gal(title, files):
    imgs = ''.join(f'<a href="{UP}2020/08/{f}.jpg" class="gi"><img src="{UP}2020/08/{f}.jpg" alt="{E(title)}" loading="lazy"></a>' for f in files)
    return f'<h2>{E(title)}</h2><div class="gallery">{imgs}</div>'
page('/gallery/', 'Gallery', section(gal('Perranporth 5–2 Mousehole Reserves · 31.08.19', G1) + gal('Perranporth 2–0 St. Austell Reserves · 11.08.19', G2)) +
  '<div class="lb" hidden><button type="button" class="lb-x" aria-label="Close">✕</button><img alt=""></div>',
  hero=('Matchdays and events', 'Gallery', None))

# ---------- THIRSTY PILCHARD ----------
page('/the-thirsty-pilchard/', 'The Thirsty Pilchard', section('<div class="narrow">'
  '<p class="lead">The Thirsty Pilchard is the club bar at Ponsmere Valley, run by our volunteers.</p>'
  '<p>Come down before kick-off or after the final whistle. Members, visitors and away supporters are all welcome.</p>'
  + empty_note('Opening times, events and private hire details will be added here.') + '</div>'),
  hero=('The clubhouse bar', 'The Thirsty Pilchard', None))

# ---------- assets ----------
os.makedirs(os.path.join(OUT, 'assets'), exist_ok=True)
src = os.path.dirname(os.path.abspath(__file__))
for f in ('style.css', 'site.js', 'crest.jpg', 'cup-winners.jpg', 'champions.jpg', 'ground.jpg'):
    shutil.copy(os.path.join(src, f), os.path.join(OUT, 'assets', f))
with open(os.path.join(OUT, 'robots.txt'), 'w') as f:
    f.write('User-agent: *\nDisallow: /\n')
with open(os.path.join(OUT, 'vercel.json'), 'w') as f:
    f.write('{"trailingSlash": true, "cleanUrls": false}\n')
print('built', OUT)
