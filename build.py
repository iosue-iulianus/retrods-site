# page.html is the site's source (it is also what gets published as the artifact preview).
# This writes index.html for GitHub Pages: page.html inside a full document with the social tags.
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
<meta property="og:image" content="https://retrods.com/media/hero-bg-poster.webp">
<meta property="og:url" content="https://retrods.com/">
<meta name="theme-color" content="#000000">
<link rel="icon" href="media/retrods-logo-dark.png">
'''
i = page.index('</style>') + len('</style>')
open('index.html', 'w', encoding='utf-8').write(head + page[:i] + '\n</head>\n<body>\n' + page[i:].lstrip('\n') + '</body>\n</html>\n')
print('index.html written')
