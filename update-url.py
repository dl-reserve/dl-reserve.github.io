import sys
import json
import re
from pathlib import Path

if len(sys.argv) != 2:
    print("Usage: python update-url.py https://new-url.com/")
    sys.exit(1)

new_url = sys.argv[1].rstrip("/") + "/"

files = {
    "config": Path("redirect-config.json"),
    "fallback": Path("fallback.html"),
    "legacy": Path("legacy-redirect.js"),
}

log = []


def update_json(file: Path):
    with file.open("r+", encoding="utf-8") as f:
        data = json.load(f)
        current_url = data.get("url", "").rstrip("/") + "/"
        if current_url == new_url:
            log.append(f"🟡 {file.name}: already up-to-date")
            return
        data["url"] = new_url
        f.seek(0)
        json.dump(data, f, indent=4)
        f.truncate()
    log.append(f"✅ {file.name}: updated from {current_url} → {new_url}")


def update_fallback_html(file: Path):
    with file.open("r+", encoding="utf-8") as f:
        content = f.read()
        original_content = content

        # Update <meta http-equiv="refresh" ...>
        content = re.sub(
            r'(<meta\s[^>]*http-equiv=["\']refresh["\'][^>]*content=["\']\d+;\s*url=)(https?://[^"\']+)',
            rf"\1{new_url}",
            content,
            flags=re.IGNORECASE,
        )

        # Update <a href="...">
        content = re.sub(
            r'(<a\s+[^>]*href=["\'])(https?://[^"\']+)(["\'])',
            rf"\1{new_url}\3",
            content,
            flags=re.IGNORECASE,
        )

        if content == original_content:
            log.append(f"🟡 {file.name}: already up-to-date")
        else:
            f.seek(0)
            f.write(content)
            f.truncate()
            log.append(f"✅ {file.name}: updated href/meta URL")


def update_legacy_js(file: Path):
    with file.open("r+", encoding="utf-8") as f:
        content = f.read()
        match = re.search(r'(var\s+DEFAULT_URL\s*=\s*")([^"]+)(")', content)
        if match:
            current_url = match.group(2).rstrip("/") + "/"
            if current_url == new_url:
                log.append(f"🟡 {file.name}: already up-to-date")
                return
            content = re.sub(
                r'(var\s+DEFAULT_URL\s*=\s*")[^"]+(")', rf"\1{new_url}\2", content
            )
            f.seek(0)
            f.write(content)
            f.truncate()
            log.append(f"✅ {file.name}: updated from {current_url} → {new_url}")
        else:
            log.append(f"⚠️ {file.name}: DEFAULT_URL not found")


# Run updates
update_json(files["config"])
update_fallback_html(files["fallback"])
update_legacy_js(files["legacy"])

# Print log
print("📝 Update Summary:\n" + "\n".join(log))
