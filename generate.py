# Builds fastfetch.svg, the card shown in README.md.
#
# To update: edit the text or numbers below, then run `python3 generate.py`
# and open fastfetch.svg in a browser to check it. Don't edit the SVG directly.
#   Info lines:  the `info` list
#   Projects:    the `projects` list
#   LeetCode:    the `solved` list (counts are on leetcode.com/SeamusDarcy)
# If projects or LeetCode counts change, also update README.md (links and alt text).

import re
from html import escape
from pathlib import Path

# $1 switches to blue, $2 to light grey
LOGO = r"""
$1             .',;::::;,'.
$1         .';:cccccccccccc:;,.
$1      .;cccccccccccccccccccccc;.
$1    .:cccccccccccccccccccccccccc:.
$1  .;ccccccccccccc;$2.:dddl:.$1;ccccccc;.
$1 .:ccccccccccccc;$2OWMKOOXMWd$1;ccccccc:.
$1.:ccccccccccccc;$2KMMc$1;cc;$2xMMc$1;ccccccc:.
$1,cccccccccccccc;$2MMM.$1;cc;$2;WW:$1;cccccccc,
$1:cccccccccccccc;$2MMM.$1;cccccccccccccccc:
$1:ccccccc;$2oxOOOo$1;$2MMM000k.$1;cccccccccccc:
$1cccccc;$20MMKxdd:$1;$2MMMkddc.$1;cccccccccccc;
$1ccccc;$2XMO'$1;cccc;$2MMM.$1;cccccccccccccccc'
$1ccccc;$2MMo$1;ccccc;$2MMW.$1;ccccccccccccccc;
$1ccccc;$20MNc.$1ccc$2.xMMd$1;ccccccccccccccc;
$1cccccc;$2dNMWXXXWM0:$1;cccccccccccccc:,
$1cccccccc;$2.:odl:.$1;cccccccccccccc:,.
$1ccccccccccccccccccccccccccccc:'.
$1:ccccccccccccccccccccccc:;,..
$1 ':cccccccccccccccc::;,.
""".strip("\n").split("\n")

BLUE, LIGHT = '#44699f', '#c0c8d4'

def logo_line(line):
    colour, out = BLUE, ''
    for part in re.split(r'(\$[12])', line):
        if part in ('$1', '$2'):
            colour = BLUE if part == '$1' else LIGHT
        elif part:
            out += f'<tspan fill="{colour}">{escape(part)}</tspan>'
    return out

info = [
    ('seamus', '@github'), None,
    ('Role', 'Backend Developer'),
    ('College', 'TU Dublin, 3rd year Computer Science'),
    ('Work', 'Co-founder @ PitchBooker'),
    ('Building', 'REST API on AWS with CI/CD'), None,
    ('Languages', 'Java, Kotlin, Python, C, C++'),
    ('Frameworks', 'Spring Boot'),
    ('Database', 'PostgreSQL, MySQL'),
    ('Tools', 'Docker, AWS, Maven, Git'), None,
    ('OS', 'Fedora Linux'),
    ('DE', 'KDE Plasma'),
    ('Shell', 'fish'), None,
    ('LinkedIn', 'in/seamus-darcy'),
    ('LeetCode', 'SeamusDarcy'),
]

def text(x, y, body):
    return f'<text x="{x}" y="{y}" xml:space="preserve">{body}</text>'

rows = []
top = 76

def prompt(command=''):
    return ('<tspan fill="#6f93c7">seamus@fedora</tspan> <tspan fill="#8b949e">~&gt;</tspan> '
            f'<tspan fill="#c9d1d9">{command}</tspan>')

rows.append(text(30, 36, prompt('fastfetch')))
for i, line in enumerate(LOGO):
    rows.append(text(30, top + i * 18, logo_line(line)))
for i, item in enumerate(info):
    y = top + i * 18
    if i == 0:
        rows.append(text(390, y, '<tspan fill="#6f93c7" font-weight="bold">seamus</tspan><tspan fill="#6e7681">@</tspan><tspan fill="#6f93c7" font-weight="bold">github</tspan>'))
    elif i == 1:
        rows.append(text(390, y, '<tspan fill="#30363d">-------------</tspan>'))
    elif item:
        rows.append(text(390, y, f'<tspan fill="#6f93c7" font-weight="bold">{item[0]}:</tspan> <tspan fill="#c9d1d9">{escape(item[1])}</tspan>'))

bottom = top + max(len(LOGO), len(info) + 2) * 18

blocks = ['#21262d', '#30363d', '#2f4d7a', '#44699f', '#6f93c7', '#6e7681', '#8b949e', '#c0c8d4']
for i, colour in enumerate(blocks):
    rows.append(f'<rect x="{390 + i * 24}" y="{top + len(info) * 18}" width="24" height="14" fill="{colour}"/>')

y = bottom + 18
rows.append(text(30, y, prompt('ls ~/projects')))
projects = [
    ('Distributed-Health-Monitor', 'Agents report health to a central collector (in progress)'),
    ('event-ticketing-api', 'REST API for venues and events, Spring Boot + PostgreSQL'),
    ('monte-carlo-blackjack', 'Game AI using Monte Carlo simulation and expected value'),
]
for name, about in projects:
    y += 22
    rows.append(text(30, y, f'<tspan fill="#6f93c7" font-weight="bold">{name}/</tspan>'))
    rows.append(text(270, y, f'<tspan fill="#c9d1d9">{about}</tspan>'))

y += 44
rows.append(text(30, y, prompt('leetcode')))
solved = [('Easy', 91, '#2f4d7a'), ('Medium', 99, '#5a80b8'), ('Hard', 7, '#c0c8d4')]
total = sum(count for _, count, _ in solved)
y += 24
rows.append(text(30, y, f'<tspan fill="#c9d1d9">{total} solved</tspan>'))
x = 30
for _, count, colour in solved:
    width = 740 * count / total
    rows.append(f'<rect x="{x:.1f}" y="{y + 12}" width="{width:.1f}" height="10" fill="{colour}"/>')
    x += width
y += 44
for i, (label, count, colour) in enumerate(solved):
    rows.append(f'<rect x="{30 + i * 120}" y="{y - 9}" width="10" height="10" fill="{colour}"/>')
    rows.append(text(46 + i * 120, y, f'<tspan fill="#8b949e">{label}</tspan> <tspan fill="#c9d1d9">{count}</tspan>'))

# the cursor is a text glyph so it stays next to the prompt whatever font is used
cursor = '<tspan fill="#c9d1d9">\u2588<animate attributeName="fill-opacity" values="1;0" dur="1.1s" calcMode="discrete" repeatCount="indefinite"/></tspan>'
y += 40
rows.append(text(30, y, prompt() + cursor))
height = y + 22
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="{height}" viewBox="0 0 800 {height}" font-family="ui-monospace, 'DejaVu Sans Mono', Menlo, Consolas, monospace" font-size="13">
<rect width="800" height="{height}" rx="8" fill="#0d1117" stroke="#21262d"/>
''' + '\n'.join(rows) + '\n</svg>\n'
Path(__file__).with_name('fastfetch.svg').write_text(svg)
