from pathlib import Path
from pypdf import PdfReader,PdfWriter
import sys,copy
root=Path(__file__).resolve().parent.parent
temp,out=map(Path,sys.argv[1:])
source=PdfReader(root/'Cricut/Two-Sided/Print Files/Ponderer - Design Space Front.pdf')
w=PdfWriter()
for sheet in range(4):
 reader=PdfReader(root/'Cricut/Two-Sided/Print Files/Ponderer - Design Space Front.pdf')
 page=reader.pages[0]
 if sheet:
  overlay=PdfReader(temp/f'{sheet}-front.pdf')
  page.merge_page(overlay.pages[0])
 w.add_page(page)
 w.add_page(PdfReader(temp/f'{sheet}-back.pdf').pages[0])
w.write(out/'PRINT - Session 4 Cards - Duplex.pdf')
# Keep the previously delivered Ponderer links on the restored back style.
w2=PdfWriter();w2.add_page(w.pages[0]);w2.add_page(w.pages[1]);w2.write(root/'Cricut/Two-Sided/Print Files/Ponderer - Cricut Duplex.pdf')
w3=PdfWriter();w3.add_page(w.pages[1]);w3.write(root/'Cricut/Two-Sided/Print Files/Ponderer - Matched Back.pdf')
