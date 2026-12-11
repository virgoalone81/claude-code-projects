# Local preview: block A + a stand-in of the systeme form (same ids) + block B.
import sys, os
a=open('out/home-a.html').read(); b=open('out/home-b.html').read()
form='''<form id="optinform-d57ae0d4"><div><div><input name="first_name" placeholder="Your First Name"></div></div><div style="margin-top:12px"><div><input name="email" placeholder="Your Best Email"></div></div><div style="margin-top:12px"><button id="submit-button-14c5bf60" style="width:100%"><div>Send Me the Growth Diagnostic</div></button></div></form>'''
html='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0;background:#08080A}input,button{display:block;width:100%}</style></head><body>'+a+'<div style="background:#08080A;padding:0 0 70px">'+form+'</div>'+b+'</body></html>'
cov=os.environ.get('MBM_COVER')
if cov:
    from brand import COVERS
    html=html.replace(COVERS['starter'],cov)
open('out/preview-home.html','w').write(html)
