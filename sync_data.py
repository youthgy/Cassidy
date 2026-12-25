"""Refresh the HTML data snapshot used when opening index.html directly."""

import json
import re
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    data = json.loads((root / "data.json").read_text(encoding="utf-8"))
    # Escape '<' so text containing an HTML closing tag stays inside the JSON.
    snapshot = json.dumps(data, ensure_ascii=False, indent=2).replace("<", "\\u003c")
    html_path = root / "index.html"
    html = html_path.read_text(encoding="utf-8")
    pattern = r'(<script id="archive-data" type="application/json">).*?(</script>)'
    updated, count = re.subn(
        pattern,
        lambda match: match[1] + "\n" + snapshot + "\n" + match[2],
        html,
        flags=re.DOTALL,
    )
    if count != 1:
        raise ValueError("Expected exactly one archive-data script in index.html")
    html_path.write_text(updated, encoding="utf-8")
    print("Updated the offline data snapshot in index.html")


if __name__ == "__main__":
    main()
