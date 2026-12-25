"""Sign one compact catalog containing all declarative packages."""
import base64
import json
from pathlib import Path
import subprocess
import sys
import tempfile

key, sequence, *sources = sys.argv[1:]
assert sources
body = json.dumps(dict(sequence=int(sequence), packages=[json.loads(Path(p).read_text()) for p in sources]),
                  sort_keys=True, separators=(",", ":")).encode()
with tempfile.NamedTemporaryFile() as f:
    f.write(body)
    f.flush()
    sig = subprocess.check_output(["openssl","pkeyutl","-sign","-rawin","-inkey",key,"-in",f.name])
out = json.dumps(dict(payload=base64.b64encode(body).decode(), signature=sig.hex()))
assert len(out)<24000
Path("catalog.json").write_text(out+"\n")
