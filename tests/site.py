"""Run from the root with Playwright and local Chrome."""
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome")
    for width in (360, 1280):
        p = browser.new_page(viewport={"width":width,"height":800})
        errors = []
        p.on("pageerror", lambda e: errors.append(str(e)))
        p.set_default_timeout(4000)
        p.goto(Path("web/index.html").resolve().as_uri())
        find=p.locator
        find("input").fill("bus station")
        assert "nokarelai" in find("article").inner_text().lower()
        find("[data-entry]").first.click()
        p.wait_for_url("**#L*")
        find("input").fill("bus station")
        find("[data-entry]").first.click()
        assert find("article h2").inner_text().lower()=="noka"
        find("#deck").click()
        find('a[href="#review"]').first.click()
        p.reload()
        find("#reveal").click()
        find("#know").click()
        assert "Caught up" in find("main").inner_text()
        find('a[href="#lessons"]').first.click()
        find("summary").first.click()
        find("[data-rate]").first.click()
        p.reload()
        assert "1 / 16" in find("#score").inner_text()
        find('a[href="#quiz"]').first.click()
        for i in range(5):
            find("[data-guess]").first.click()
            find("#advance").click()
        find("#againQuiz").wait_for()
        find('a[href="#listening"]').first.click()
        find('[data-audio="tea"]').first.click()
        p.wait_for_function("player && player.currentTime > 0")
        find('#pair [data-slow]').click()
        p.wait_for_function("player.playbackRate===0.75 && player.currentTime>0")
        find("#pair [data-stop]").click()
        assert p.evaluate("player===null")
        for _ in range(10):
            find("#pair [data-audio]").first.click()
            find('[data-pick]').first.click()
            find('#another').click()
        find("#restart").click()
        assert find("[data-pick]").first.is_disabled()
        find('a[href="#tutor"]').first.click()
        def send(text):
            find("#reply").fill(text)
            find("#reply").press("Enter")
        send("Mi ra ra tala")
        assert "G20" in find("#chat").inner_text()
        send("Soltala")
        assert "unresolved" in find("#chat").inner_text()
        send("<img onerror=alert()>")
        assert find("#chat img").count()==0
        find("#scene").select_option("0")
        send("Kala sela.")
        send("Kala sela.")
        send("Nema!")
        assert "Scene complete" in find("#task").inner_text()
        find('a[href="#script"]').first.click()
        find(".keyboard").wait_for()
        a,b=find("textarea").all()
        a.fill("mi")
        b.focus()
        b.evaluate("e=>e.setSelectionRange(0,0)")
        p.get_by_role("button",name="a",exact=True).click()
        assert a.input_value()=="ami"
        b.fill("broken")
        p.get_by_role("button",name="a",exact=True).click()
        assert b.input_value()=="broken"
        for anchor in ["dictionary","grammar","lessons","quiz","review","listening","tutor","script"]:
            find(f'nav a[href="#{anchor}"]').click()
            p.wait_for_url("**#"+anchor)
            find(f'nav a[href="#{anchor}"][aria-current]').wait_for()
            assert p.evaluate("document.documentElement.scrollWidth <= innerWidth"),anchor
        assert not errors,errors
        p.close()
    browser.close()
