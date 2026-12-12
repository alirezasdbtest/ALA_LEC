import zipfile, shutil, re, sys
src = sys.argv[1] if len(sys.argv) > 1 else 'ALA_presentation.pptx'; tmp = 'tmp.pptx'
AR = re.compile(r'[؀-ۿ]')
def fix_par(m):
    p = m.group(0)
    if not AR.search(''.join(re.findall(r'<a:t>(.*?)</a:t>', p, re.S))): return p
    return re.sub(r'<a:pPr(?![^>]*\brtl=)', '<a:pPr rtl="1"', p, count=1)
zin = zipfile.ZipFile(src); zout = zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    data = zin.read(it.filename)
    if it.filename.startswith('ppt/theme/theme') and it.filename.endswith('.xml'):
        t = data.decode('utf8'); t = re.sub(r'(<a:font script="Arab" typeface=")[^"]*(")', r'\1Tahoma\2', t); data = t.encode('utf8')
    if re.match(r'ppt/slides/slide\d+\.xml$', it.filename):
        t = data.decode('utf8'); t = re.sub(r'<a:p>.*?</a:p>', fix_par, t, flags=re.S); data = t.encode('utf8')
    zout.writestr(it, data)
zout.close(); zin.close(); shutil.move(tmp, src)
