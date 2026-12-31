# Builds ../mods/goblin-origin.jar from src/. Run: python goblin-origin/build.py
import os, zipfile
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, '..', 'mods', 'goblin-origin.jar')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(os.path.join(here, 'src')):
        for f in sorted(files):
            p = os.path.join(root, f)
            arc = os.path.relpath(p, os.path.join(here, 'src')).replace(os.sep, '/')
            zi = zipfile.ZipInfo(arc, (1980, 1, 1, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(zi, open(p, 'rb').read())
print('built', os.path.normpath(out))
