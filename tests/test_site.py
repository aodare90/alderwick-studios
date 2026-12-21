"""Browser smoke/regression tests for the static Alderwick Studios site.

Optional dev-only dependency: pip install playwright; python -m playwright install chromium
Run: python tests/test_site.py
Set BROWSER_EXECUTABLE to an installed Chromium executable if needed.
"""
import functools
import http.server
import os
from pathlib import Path
import threading

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "index": "Thoughtful digital experiences",
    "services": "Creative solutions for ambitious businesses.",
    "work": "Work with purpose.",
    "contact": "Tell us what you're planning.",
}
WIDTHS = [320, 375, 390, 768, 769, 1024, 1280, 1440]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass


def main():
    # Serve the project under a subdirectory to match GitHub Pages project hosting.
    handler = functools.partial(QuietHandler, directory=str(ROOT.parent))
    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = f"http://127.0.0.1:{server.server_port}/{ROOT.name}/"
        with sync_playwright() as pw:
            launch = {"args": ["--no-sandbox"]} if os.environ.get("BROWSER_EXECUTABLE") else {}
            if os.environ.get("BROWSER_EXECUTABLE"):
                launch["executable_path"] = os.environ["BROWSER_EXECUTABLE"]
            browser = pw.chromium.launch(**launch)
            print("Chromium", browser.version)
            page = browser.new_page(viewport={"width": 1440, "height": 960})
            errors = []
            failed = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.on("response", lambda response: failed.append(response.url) if response.status >= 400 and not response.url.endswith("/favicon.ico") else None)
            for width in WIDTHS:
                page.set_viewport_size({"width": width, "height": 960})
                for slug, heading in PAGES.items():
                    response = page.goto(base + slug + ".html")
                    assert response.status == 200, (slug, response.status)
                    assert page.locator("main").count() == 1
                    assert page.locator("h1").count() == 1
                    assert page.locator("h1").inner_text() == heading
                    page.evaluate("document.fonts.ready")
                    page.evaluate("Promise.all(Array.from(document.images, img => img.decode()))")
                    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (slug, width)
                    assert page.evaluate("""() => [...document.images].every(i => i.complete && i.naturalWidth > 0 && i.alt.length > 0)"""), (slug, width)
                    assert page.evaluate("""() => ['Zeyada','Playfair Display','Be Vietnam Pro'].every(family => [...document.fonts].some(f => f.family === family && f.status === 'loaded'))"""), (slug, width)
                    for href in page.locator("a[href]").evaluate_all("(links) => links.map(a => a.getAttribute('href'))"):
                        target, _, fragment = href.partition("#")
                        file = ROOT / (target or slug + ".html")
                        assert file.is_file(), (slug, href)
                        if fragment:
                            assert f'id="{fragment}"' in file.read_text(), (slug, href)
            print(f"PASS: {len(WIDTHS)*len(PAGES)} page/width combinations, correct H1s, local assets, fonts, links and anchor targets.")

            page.set_viewport_size({"width": 390, "height": 844})
            page.goto(base + "index.html")
            menu = page.locator("[data-menu-toggle]")
            nav = page.locator("[data-site-nav]")
            assert menu.is_visible() and not nav.is_visible()
            menu.click()
            assert nav.is_visible() and menu.get_attribute("aria-expanded") == "true"
            page.keyboard.press("Escape")
            assert not nav.is_visible() and menu.get_attribute("aria-expanded") == "false"
            assert menu.evaluate("(el) => el === document.activeElement")
            menu.click()
            nav.get_by_role("link", name="Services", exact=True).click()
            page.wait_for_url("**/services.html")
            assert not page.locator("[data-site-nav]").is_visible()
            page.set_viewport_size({"width": 1280, "height": 900})
            page.wait_for_function("!document.querySelector('[data-site-nav]').hidden")
            assert not page.locator("[data-menu-toggle]").is_visible()
            print("PASS: mobile menu opens, Escape closes and restores focus, navigation and breakpoint changes work.")

            page.goto(base + "index.html")
            page.get_by_role("link", name="Explore our work").click()
            page.wait_for_url("**/work.html")
            for category, expected in [("branding", "Form & Field"), ("web", "Atlas Works"), ("product", "Waypoint")]:
                button = page.locator(f'[data-filter="{category}"]')
                button.click()
                assert button.get_attribute("aria-pressed") == "true"
                visible = page.locator(".work-grid .project-card:visible")
                assert visible.count() == 1
                assert visible.locator("h3").inner_text() == expected
                assert page.locator("[data-filter-message]").inner_text() == "1 project shown."
                assert page.locator("[data-filter][aria-pressed=true]").count() == 1
            page.locator('[data-filter="all"]').click()
            assert page.locator(".work-grid .project-card:visible").count() == 3
            assert page.locator("[data-filter-message]").inner_text() == "3 projects shown."
            details = page.locator("#form-and-field details")
            details.locator("summary").click()
            assert details.get_attribute("open") is not None
            details.locator("summary").click()
            assert details.get_attribute("open") is None
            page.goto(base + "index.html")
            page.get_by_role("link", name="View project : Form & Field").click()
            page.wait_for_url("**/work.html#form-and-field")
            assert page.locator("#form-and-field").is_visible()
            print("PASS: category filters, result count, aria-pressed, project details and deep links.")

            page.goto(base + "contact.html")
            requests = []
            # The browser may fetch the tab icon late; it is not a form submission.
            page.on("request", lambda request: requests.append(request.url) if not request.url.endswith("/assets/favicon.svg") else None)
            page.locator("[data-form-submit]").click()
            assert page.locator("#name").get_attribute("aria-invalid") == "true"
            assert page.locator("#name").evaluate("(el) => el === document.activeElement")
            assert page.locator("[aria-invalid=true]").count() == 4
            page.locator("#name").fill("Example User")
            page.locator("#email").fill("invalid")
            page.locator("#service").select_option("web")
            page.locator("#description").fill("A short description of the example project.")
            page.locator("[data-form-submit]").click()
            assert page.locator("#email").get_attribute("aria-invalid") == "true"
            page.locator("#email").fill("example@example.invalid")
            page.locator("[data-form-submit]").click()
            status = page.locator("[data-form-status]")
            assert status.is_visible()
            assert "No enquiry has been sent or stored." in status.inner_text()
            assert status.evaluate("(el) => el === document.activeElement")
            page.locator("#description").fill("A different example project description.")
            assert not status.is_visible()
            assert page.url == base + "contact.html" and not requests, requests
            print("PASS: required-field checks, invalid email, successful local validation, error and focus handling, stale status clearing, and zero submission network requests.")

            no_js = browser.new_context(java_script_enabled=False, viewport={"width": 390, "height": 844})
            plain = no_js.new_page()
            plain.goto(base + "work.html")
            assert plain.locator("[data-site-nav]").is_visible()
            assert not plain.locator("[data-menu-toggle]").is_visible()
            assert not plain.locator(".filters").is_visible()
            assert plain.locator(".work-grid .project-card:visible").count() == 3
            plain.goto(base + "contact.html")
            assert plain.locator("[data-form-submit]").is_disabled()
            no_js.close()
            print("PASS: progressive enhancement; no-JS navigation and projects available, no-JS form submission disabled.")
            assert not errors, errors
            assert not failed, failed
            print("PASS: no page JavaScript errors or failed page asset responses.")
            browser.close()
        server.shutdown()
        thread.join()


if __name__ == "__main__":
    main()
