from pathlib import Path
import json
import sys
from core import RNG, encode
from challenge import build

here=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent/"give"
private=json.loads((here/"private.json").read_text())
data=build(RNG(private["seed"]),private["flag"])
out.mkdir(parents=True,exist_ok=True)
(out/"data.json").write_bytes(encode(data)+b"\n")
