"""Run with Python 3 and Playwright Chromium."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROME"))
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(Path(__file__).with_name("index.html").resolve().as_uri())
    def check(expected):
        got = page.locator("output").inner_text()
        assert got == expected, (got, expected)
    def select(i):
        page.locator("nav button").nth(i).click()
    def mode(i):
        page.locator("#modes button").nth(i).click()
    for width in (1280, 375):
        page.set_viewport_size({"width": width, "height": 860})
        for i, results in enumerate([
            ["12 V","0.02 A","600 Ω"],["3000 Ω","666.667 Ω"],["6 V"],
            ["6.86998 Hz","0.11 s"],["-10 V/V","11 V/V"],
            ["10","1010","10","10"],["150 Ω"]
        ]):
            select(i)
            for j, result in enumerate(results):
                if j:
                    mode(j)
                check(result)
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.locator("#lang").click()
    page.locator("#in0").fill("2")
    check("")
    select(0)
    page.locator("#in0").fill("٣٫٥")
    page.locator("select").nth(1).select_option("kΩ")
    check("2100 V")
    page.locator("#lang").click()
    check("2100 V")
    select(1)
    page.get_by_text("+ R", exact=True).click()
    check("6000 Ω")
    mode(1)
    check("545.455 Ω")
    select(5)
    page.locator("#in0").fill("102")
    check("")
    mode(2)
    page.locator("#in0").fill("FFFFFFFFFFFFFFFF")
    check("18446744073709551615")
    assert not errors, errors
    browser.close()
    print("Passed")
