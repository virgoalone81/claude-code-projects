# Local preview: block A + a stand-in of the systeme form (same ids) + block B.
import sys, os
a=open('out/home-a.html').read(); b=open('out/home-b.html').read()
form='''<form id="optinform-d57ae0d4"><div><div><input name="first_name" placeholder="Your First Name"></div></div><div style="margin-top:12px"><div><input name="email" placeholder="Your Best Email"></div></div><div style="margin-top:12px"><button id="submit-button-14c5bf60" style="width:100%"><div>Send Me the Starter Kit</div></button></div></form>'''
vid='<div style="border:1px solid #333;padding:40px;color:#aaa;text-align:center">[Made in a closet video block stays here]</div>'
html='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0;background:#08080A}input,button{display:block;width:100%}</style></head><body>'+a+'<div style="background:#08080A;padding:0 0 70px">'+form+'</div>'+b.replace('<!--MBM_VIDEO_BLOCK-->',vid)+'</body></html>'
open('out/preview-home.html','w').write(html)
