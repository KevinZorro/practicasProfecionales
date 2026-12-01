# Se ejecuta con el python de LibreOffice: actualiza índices, guarda el .docx y exporta el PDF.
import sys
import time
import subprocess
import uno
from com.sun.star.beans import PropertyValue


def prop(n, v):
    p = PropertyValue()
    p.Name = n
    p.Value = v
    return p


soffice = subprocess.Popen(['soffice', '--headless', '--invisible', '--norestore',
                            '--accept=socket,host=127.0.0.1,port=2002;urp;'])
ctx = None
local = uno.getComponentContext()
resolver = local.ServiceManager.createInstanceWithContext('com.sun.star.bridge.UnoUrlResolver', local)
for _ in range(60):
    try:
        ctx = resolver.resolve('uno:socket,host=127.0.0.1,port=2002;urp;StarOffice.ComponentContext')
        break
    except Exception:
        time.sleep(1)
desktop = ctx.ServiceManager.createInstanceWithContext('com.sun.star.frame.Desktop', ctx)
for ruta in sys.argv[1:]:
    url = uno.systemPathToFileUrl(ruta)
    doc = desktop.loadComponentFromURL(url, '_blank', 0, (prop('Hidden', True),))
    indices = doc.getDocumentIndexes()
    for i in range(indices.getCount()):
        indices.getByIndex(i).update()
    doc.refresh()
    doc.storeToURL(url, (prop('FilterName', 'MS Word 2007 XML'),))
    doc.storeToURL(uno.systemPathToFileUrl(ruta[:-5] + '.pdf'), (prop('FilterName', 'writer_pdf_Export'),))
    paginas = doc.getCurrentController().PageCount
    doc.close(True)
    print(ruta, paginas, 'páginas')
try:
    desktop.terminate()
except Exception:
    pass
soffice.wait(timeout=30)
