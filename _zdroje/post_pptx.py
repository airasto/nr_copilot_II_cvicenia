# farba a veľkosť odrážok, slovenčina pre kontrolu pravopisu
import sys, zipfile, shutil, re
src = sys.argv[1]; tmp = src + ".tmp"
zin = zipfile.ZipFile(src); zout = zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    d = zin.read(it.filename)
    if it.filename.startswith("ppt/") and it.filename.endswith(".xml"):
        x = d.decode("utf-8")
        x = x.replace('<a:buSzPct val="100000"/><a:buChar char="&#x25CF;"/>',
                      '<a:buClr><a:srgbClr val="51BBE2"/></a:buClr><a:buSzPct val="80000"/><a:buFont typeface="Arial"/><a:buChar char="&#x25CF;"/>')
        x = x.replace('lang="en-US"', 'lang="sk-SK"')
        d = x.encode("utf-8")
    zout.writestr(it, d)
zout.close(); shutil.move(tmp, src); print("post ok")
