# page.html is the site's source (it is also what gets published as the artifact preview).
# This writes index.html for GitHub Pages: page.html inside a full document with the social tags.
# It also writes press/index.html from press/page.html (the press kit, retrods.com/press), linked
# in the site's menu and footer since 2.0.
#   python3 build.py
import re
page = open('page.html', encoding='utf-8').read()
page = page.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
head = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="RetroDS plays Super Nintendo and PlayStation games on dual-screen Android handhelds, with a live second screen drawn from the game itself.">
<meta property="og:title" content="RetroDS">
<meta property="og:description" content="Your favourite classics, with the second screen they never had.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="RetroDS">
<meta property="og:image" content="https://retrods.com/media/press/retrods-2.0-og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="RetroDS: new in 2.0, Final Fantasy 6.">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:url" content="https://retrods.com/">
<meta name="theme-color" content="#000000">
<link rel="icon" href="media/retrods-logo-dark.png">
'''
i = page.index('</style>') + len('</style>')
open('index.html', 'w', encoding='utf-8').write(head + page[:i] + '\n</head>\n<body>\n' + page[i:].lstrip('\n') + '</body>\n</html>\n')
print('index.html written')

# ---------- the press kit: retrods.com/press ----------
import os
if os.path.exists('press/page.html'):
    press = open('press/page.html', encoding='utf-8').read()
    press = press.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
    phead = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="RetroDS 2.0 press kit: the reel, screenshots, logos, facts, and contact.">
<meta property="og:title" content="RetroDS 2.0 press kit">
<meta property="og:description" content="The reel, screenshots, logos, facts, and contact.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="RetroDS">
<meta property="og:image" content="https://retrods.com/media/press/retrods-2.0-og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="RetroDS: new in 2.0, Final Fantasy 6.">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:url" content="https://retrods.com/press/">
<meta name="theme-color" content="#000000">
<link rel="icon" href="../media/retrods-logo-dark.png">
'''
    j = press.index('</style>', press.index('/* ---------- the press page')) + len('</style>')
    open('press/index.html', 'w', encoding='utf-8').write(phead + press[:j] + '\n</head>\n<body>\n' + press[j:].lstrip('\n') + '</body>\n</html>\n')
    print('press/index.html written')
