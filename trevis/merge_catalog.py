#!/usr/bin/env python3
"""Añade el Trevis al catálogo original de LiteDash.
Uso: merge_catalog.py original.json paquete.zip miniatura.webp URL_BASE  > catalogo.json"""
import hashlib, json, os, sys
orig, zip_path, thumb, base = sys.argv[1:5]
here = os.path.dirname(os.path.abspath(__file__))
entry = json.load(open(os.path.join(here, 'trevis-entry.json'), encoding='utf-8'))
data = open(zip_path, 'rb').read()
entry.update(url=f"{base}/{os.path.basename(zip_path)}", bytes=len(data),
             sha256=hashlib.sha256(data).hexdigest(), miniatura=f"{base}/{os.path.basename(thumb)}")
cat = json.load(open(orig, encoding='utf-8'))
cat['autos'] = [entry] + [a for a in cat.get('autos', []) if a.get('id') != entry['id']]
json.dump(cat, sys.stdout, ensure_ascii=False, indent=2)
