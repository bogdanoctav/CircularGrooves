#!/usr/bin/env python3
"""Build index.html (the GitHub Pages app) from app.html, and check that the script still runs on older Safari.

The app supports iPads and iPhones back to iOS 12 (Safari 12). That Safari stops at JavaScript ES2018 and
rejects the whole script on newer syntax, so the build refuses to write index.html when app.html uses any of it:
optional chaining (?.), nullish coalescing (?? and ??=), logical assignment (||= &&=),
regex lookbehind, numeric separators, and a few newer built-ins (.at(), replaceAll, structuredClone, ...).
Use nn(value, fallback) instead of ??, and qf(el) instead of el?.focus().
"""
import re, sys, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
src = (root / 'app.html').read_text()

script = '\n'.join(re.findall(r'<script>(.*?)</script>', src, re.S))
# drop strings, template text and comments roughly, so CSS/HTML inside them does not trip the checks
code = re.sub(r'/\*.*?\*/', '', script, flags=re.S)
code = re.sub(r"'(?:\\.|[^'\\\n])*'", "''", code)
code = re.sub(r'"(?:\\.|[^"\\\n])*"', '""', code)

CHECKS = {
    'optional chaining ?.': r'\?\.(?=[A-Za-z_$\[(])',
    'nullish ??': r'\?\?',
    'logical assignment ||= &&=': r'\|\|=|&&=',
    'regex lookbehind': r'\(\?<[=!]',
    'numeric separator': r'\b\d+_\d+\b',
    '.at()': r'\.at\(',
    'replaceAll': r'\.replaceAll\(',
    'structuredClone': r'\bstructuredClone\(',
    'Object.hasOwn': r'\bObject\.hasOwn\(',
    'findLast': r'\.findLast(?:Index)?\(',
    'toSorted/toReversed': r'\.to(?:Sorted|Reversed|Spliced)\(',
}
problems = []
for name, pat in CHECKS.items():
    for m in re.finditer(pat, code):
        line = code.count('\n', 0, m.start()) + 1
        snippet = code[max(0, m.start() - 40):m.end() + 30].replace('\n', ' ')
        problems.append(f'  {name} (script line {line}): …{snippet}…')
if problems:
    print('app.html uses syntax or built-ins that older Safari (iOS 12) cannot run:', file=sys.stderr)
    print('\n'.join(problems), file=sys.stderr)
    sys.exit(1)

head, rest = src.split('</style>', 1)
(root / 'index.html').write_text(
    '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
    + head + '</style>\n</head>\n<body>\n' + rest.strip() + '\n</body>\n</html>\n')
print('wrote', root / 'index.html', '(checked for iOS 12 Safari)')
