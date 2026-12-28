"""Only run outside the Codex sandbox with explicit permission."""
from pathlib import Path
import argparse
import os

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--outside-sandbox", action="store_true", help="Acknowledge this is already an authorized outside-sandbox run")
parser.add_argument("page", nargs="?", type=Path, default=Path("web/index.html"))
args = parser.parse_args()
if not args.outside_sandbox or os.environ.get("CODEX_SANDBOX") in {"seatbelt", "landlock", "windows"}:
    parser.error("Use the built-in browser or request an outside-sandbox run. No browser started.")

from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome")
    for width in (360, 1280):
        p = browser.new_page(viewport={"width":width,"height":800})
        errors = []
        p.on("pageerror", lambda e: errors.append(str(e)))
        p.set_default_timeout(4000)
        p.goto(args.page.resolve().as_uri())
        find=p.locator
        find('[data-page="1"]').click()
        find('[data-page="-1"]').click()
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
        find('a[href="#start"]').click()
        for choice in (0,1,0,1,1,0):
            find(f'[data-answer="{1-choice}"]').click()
            assert find("#nextFirst").is_hidden()
            find(f'[data-answer="{choice}"]').click()
            find("#nextFirst").click()
        find("#restartFirst").wait_for()
        find('nav a[href="#lessons"]').click()
        find('a[href="#trial"]').click()
        for index in range(2):
            assert not find("#rubric").count()
            find("[name=plan]").fill("Example <img> invitation")
            find("#hideStory").click()
            assert not find("#reading").count()
            find("[name=story]").fill("Retelling")
            find("#trial button").click()
            assert not find(".verbatim img").count()
            assert not find("#rubric").is_visible()
            find("#revealRubric").click()
            assert find("#rubric input").count()==8
            find("#method").select_option("partner")
            find("#rubric input").first.check()
            assert "Meeting 1/4" in find("#points").inner_text()
            find("#continueTrial").click()
        with p.expect_download() as download:
            find("#exportTrial").click()
        import json
        report=json.loads(download.value.path().read_text())
        assert [x["round"] for x in report["attempts"]]==["A","B"]
        assert all(x["method"]=="partner" for x in report["attempts"])
        assert all(x["checks"][0]["met"] for x in report["attempts"])
        assert "Retelling" not in p.evaluate("JSON.stringify(localStorage)")
        find("#clearTrial").click()
        assert not find("[name=plan]").input_value()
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
        # The authoring checkout retains L022, the learner release excludes it.
        has_archive=p.evaluate('DATA.words.some(w=>w.id==="L022")')
        expected="unresolved" if has_archive else "I can’t identify"
        assert expected in find("#chat").inner_text()
        send("<img onerror=alert()>")
        assert find("#chat img").count()==0
        find("#scene").select_option("0")
        send("Kala sela.")
        send("Kala sela.")
        send("Nema!")
        assert "Scene complete" in find("#task").inner_text()
        find('a[href="#reader"]').first.click()
        for i in range(9):
            find(f'[data-piece="{i}"]').click()
            assert not find("article .translation").first.is_visible()
            find("#meaning").click()
            assert find("article .translation").first.is_visible()
            find("#native").click()
            assert find("article .orbit").first.is_visible()
            find("article [data-word]").first.click()
            assert find("#lookup").inner_text()
            if i in (4,5):
                find("article audio").evaluate("a=>a.play()")
                p.wait_for_function('document.querySelector("article audio").currentTime>0')
                find("#lookup [data-slow]").click()
                assert find("article audio").evaluate("a=>a.paused")
        if find('nav a[href="#public"]').count():
            find('nav a[href="#public"]').click()
            find("#transcript").click()
            assert not find(".fieldText").first.is_visible()
            find(".fieldLine [data-slow]").first.click()
            p.wait_for_function("player && player.currentTime>0 && player.playbackRate===0.75")
            for n,pick in enumerate([0,2,1,1,2,0,2,1,1,0,1,2]):
                find(f'[data-task="{n}"]').click()
                find(f'[data-choice="{(pick+1)%3}"]').click()
                assert "Try again" in find("#fieldFeedback").inner_text()
                find(f'[data-choice="{pick}"]').click()
                assert find("#nextField").is_visible()
                assert p.evaluate("document.documentElement.scrollWidth <= innerWidth")
            p.reload()
            assert "12 of 12" in find("#fieldProgress").inner_text()
            find('[data-task="10"]').click()
            find('[data-choice="1"]').click()
            find('#fieldFeedback summary').first.click()
            assert "07:06" in find('#fieldFeedback').inner_text()
            find(".model summary").click()
            find(".model [data-slow]").click()
            p.wait_for_function("player && player.currentTime>0 && player.playbackRate===0.75")
        if find('nav a[href="#workshop"]').count():
            find('nav a[href="#dictionary"]').click()
            find("#evidence").select_option("gap")
            assert "needs an example" in find("article").inner_text()
            find("#evidence").select_option("shared")
            find("input").fill("pharmacy")
            assert "compare meanings" in find("article").inner_text().lower()
            find("input").fill("")
            find("#evidence").select_option("")
            find("#approval").select_option("accepted")
            assert find("#count").inner_text()=="15000 entries"
            find("#approval").select_option("unresolved")
            assert "Soltala" in find("article h2").inner_text()
            find('nav a[href="#workshop"]').click()
            for group,answers in p.evaluate("Object.entries(DATA.workshop).map(([k,rows])=>[k,rows.map(r=>r.correct)])"):
                find(f'[data-group="{group}"]').click()
                for n,pick in enumerate(answers):
                    find(f'[data-open="{n}"]').click()
                    expected_roles=p.evaluate("([g,i])=>DATA.workshop[g][i].speakers || ''",[group,n])
                    assert "".join(find("#exercise section .line small").all_text_contents()).replace(" · ","")==expected_roles
                    if n==0:
                        find("[data-words]").first.click()
                        p.wait_for_function('document.querySelectorAll("[data-term]")[1].classList.contains("speaking")')
                        find("#exercise [data-stop]").first.click()
                        assert p.evaluate("player===null") and not find(".speaking").count()
                    find('[data-term]').first.click()
                    assert find("#definition").inner_text()
                    find(f'[data-response="{(pick+1)%3}"]').click()
                    assert find("#move").is_hidden()
                    find(f'[data-response="{pick}"]').click()
                    assert find("#move").is_visible()
                    assert p.evaluate("document.documentElement.scrollWidth <= innerWidth")
                assert f"{len(answers)} / {len(answers)}" in find("#done").inner_text()
                find("#move").click()
            p.reload()
            find("#done").wait_for()
            assert int(find("#done").inner_text().split(" ")[0])>0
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
        for anchor in ["dictionary","grammar","lessons","quiz","review","listening","tutor","reader","script"]:
            find(f'nav a[href="#{anchor}"]').click()
            p.wait_for_url("**#"+anchor)
            find(f'nav a[href="#{anchor}"][aria-current]').wait_for()
            assert p.evaluate("document.documentElement.scrollWidth <= innerWidth"),anchor
        assert not errors,errors
        p.close()
    browser.close()
