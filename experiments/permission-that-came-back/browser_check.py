"""Exercise the public witness viewer at desktop/phone widths."""
import argparse
import functools
import hashlib
import http.server
import json
import threading
import time
from pathlib import Path
from urllib.request import Request, urlopen
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
SLUG = "experiments/permission-that-came-back/"
def require(ok, message):
    if not ok:
        raise ValueError(message)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url")
    parser.add_argument("--output-dir", default="/tmp/permission-browser")
    parser.add_argument("--wait-seconds", type=int, default=0)
    args = parser.parse_args()
    output = Path(args.output_dir)
    output.mkdir(parents=True, exist_ok=True)
    server = None
    if args.base_url:
        base = args.base_url.rstrip("/") + "/"
        required = ["index.html", "app.js", "style.css", "witnesses.json", "results.json",
                    "run-receipt.json", "method.html", "evidence.zip", "evidence.sha256"]
        deadline = time.monotonic() + args.wait_seconds
        while True:
            try:
                for name in required:
                    request = Request(base + SLUG + name + "?verify=" + str(time.time_ns()),
                                      headers={"Cache-Control": "no-cache"})
                    with urlopen(request, timeout=15) as response:
                        body = response.read()
                    require(body == (ROOT / name).read_bytes(), "deployed bytes: " + name)
                break
            except Exception:
                if time.monotonic() >= deadline:
                    raise
                time.sleep(8)
    else:
        class Quiet(http.server.SimpleHTTPRequestHandler):
            def log_message(self, *_):
                pass
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0),
            functools.partial(Quiet, directory=str(REPO)))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_port}/"
    witnesses = json.loads((ROOT / "witnesses.json").read_text())
    checks = 0
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for width, height in ((1440, 1100), (390, 844)):
                page = browser.new_page(viewport={"width": width, "height": height})
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(base + SLUG, wait_until="networkidle")
                page.locator("#scenario:not([disabled])").wait_for()
                require(page.title().startswith("The Permission That Came Back"), "title")
                require(page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), "horizontal overflow")
                for index, witness in enumerate(witnesses):
                    page.select_option("#scenario", str(index))
                    for mode, row in witness["rows"].items():
                        page.select_option("#mode", mode)
                        for policy, accept in row["decisions"].items():
                            page.select_option("#policy", policy)
                            expected = ("Authorized action accepted" if row["eligible"] else "Unauthorized action accepted") if accept else ("Authorized action held" if row["eligible"] else "Correctly held")
                            require(page.locator("#verdict strong").inner_text() == expected, "verdict")
                            require(row["id"] in page.locator("#row-id").inner_text(), "row identity")
                            checks += 1
                page.select_option("#scenario", "0")
                page.select_option("#mode", "retained")
                page.select_option("#policy", "counter_scope")
                page.screenshot(path=str(output / f"exhibit-{width}.png"), full_page=True)
                page.goto(base + SLUG + "method.html", wait_until="networkidle")
                require(page.locator("#limits").count() == 1, "method limits")
                require(page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), "methods overflow")
                require(not errors, "page errors: " + repr(errors))
                page.close()
            page = browser.new_page(java_script_enabled=False)
            page.goto(base + SLUG)
            require("194" in page.locator("main").inner_text(), "static result")
            require(page.locator("noscript").is_visible(), "no-script explanation")
            page.close()
            browser.close()
    finally:
        if server:
            server.shutdown()
    receipt = {"status": "PASS", "viewer_decisions_checked": checks,
               "viewports": [1440, 390], "javascript_disabled_checked": True,
               "live_byte_identity": bool(args.base_url), "independent_review": False}
    (output / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt))

if __name__ == "__main__":
    main()
