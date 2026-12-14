from pathlib import Path
import subprocess,sys
root=Path(__file__).resolve().parent
for lesson,slug,t in [('Membrane Transport','membrane-transport',56),('Cell Cycle','cell-cycle',101)]:
    program="""
import movie as m,sys
from PIL import Image
m.label=lambda *args:None
m.gl.overlay.write(bytes(m.W*m.H*4))
raw=m.frame(float(sys.argv[1]))
im=Image.frombytes("RGBA",(m.W,m.H),raw).transpose(Image.Transpose.FLIP_TOP_BOTTOM).convert("RGB")
im.save(sys.argv[2],quality=93)
"""
    subprocess.run([sys.executable,'-X','utf8','-c',program,str(t),str(root/'app'/'media'/(slug+'.jpg'))],cwd=root.parent/lesson/'production',check=True)
