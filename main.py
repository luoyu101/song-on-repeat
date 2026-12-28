import os
from pathlib import Path

entry = "I replay “This Must Be the Place” at the sink; on the handclaps, a plate slips in my soapy hands and the last blue stripe of dusk leaves the window."
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
