"""Content hashes for the bilingual, single-document editorial page."""
from pathlib import Path
import hashlib,re,shutil,sys
out=Path(sys.argv[1]);root=Path(__file__).resolve().parent
shutil.copy(root/'landing.css',out/'landing.css')
p=out/'index.html';s=p.read_text()
def hashed(m):
 asset=out/m[2]
 return m[1]+m[2]+'?v='+hashlib.sha256(asset.read_bytes()).hexdigest()[:10]+m[3] if asset.is_file() else m[0]
s=re.sub(r'((?:href|src)=["\x27])([^"\x27]+\.(?:css|js))(["\x27])',hashed,s)
p.write_text(s)
