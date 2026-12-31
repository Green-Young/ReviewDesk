"""Optional local-only browser smoke test using the bundled public sample."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

def main():
    p = argparse.ArgumentParser(description=__doc__)
    b = p.add_mutually_exclusive_group()
    b.add_argument("--channel", help="Installed Chromium channel, e.g. msedge or chrome.")
    b.add_argument("--executable-path", type=Path, help="Existing Chromium browser executable.")
    args = p.parse_args()
    root = Path(__file__).parent.resolve()
    subprocess.run([sys.executable, str(root / "verify_package.py"), "--directory", str(root)], check=True)
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        raise SystemExit("Optional Playwright dependency missing. See CONTRIBUTING.md.")
    options = {"headless": True, "args": ["--mute-audio"]}
    if args.channel:
        options["channel"] = args.channel
    if args.executable_path:
        options["executable_path"] = str(args.executable_path.resolve())
    with tempfile.TemporaryDirectory(prefix="reviewdesk_sample_smoke_") as td, sync_playwright() as pw:
        out = Path(td)
        browser = pw.chromium.launch(**options)
        errors, requests = [], []
        def listen(page):
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("request", lambda q: requests.append(q.url))
        # Independent ephemeral context, not a real user's browser profile.
        owner = browser.new_context(viewport={"width":1280,"height":720},offline=True,accept_downloads=True)
        page = owner.new_page(); listen(page)
        page.goto((root/"START_EN.html").as_uri())
        page.get_by_role("link",name="简体中文",exact=True).click()
        assert page.locator("html").get_attribute("lang")=="zh-CN"
        page.get_by_role("link",name="English guide",exact=True).click()
        assert page.locator("html").get_attribute("lang")=="en"
        page.get_by_role("link",name="Open ReviewDesk →",exact=True).click()
        page.once("dialog",lambda d:d.accept())
        page.locator("#jsonFile").set_input_files(str(root/"sample/example_review.zip"))
        page.wait_for_function("project?.notes.length===3")
        page.locator("#videoFile").set_input_files(str(root/"sample/01_original.mp4"))
        page.wait_for_function("playable")
        page.locator("#referenceFile").set_input_files(str(root/"sample/02_revision.mp4"))
        page.wait_for_function("referenceReady")
        before=page.evaluate("project.notes.map(n=>({id:n.id,detail:n.detail,status:n.reviewStatus}))")
        # Exercise actual proof with a known sample anchor; not an entire-film approval.
        note=page.locator("article.note").filter(has_text="原片6秒对应修订8秒")
        note.get_by_role("button",name="查看验收双图").click()
        page.wait_for_function("verificationReview?.loaded")
        page.locator("#closeVerify").click()
        page.locator("#exports summary").click()
        page.locator("#exportCustomer").click()
        assert page.locator("#customerLanguage").input_value()=="zh-CN"
        page.locator("#customerLanguage").select_option("en")
        page.locator("#customerTitle").fill("Public sample review")
        row=page.locator(".customer-row").filter(has_text="原片6秒对应修订8秒")
        row.locator(".customer-note-check").check()
        row.locator(".customer-proof").check()
        page.locator("#customerPrepare").click()
        page.wait_for_function('!document.querySelector("#customerStagePreview").hidden')
        with page.expect_download() as dl:
            page.locator("#customerDownload").click()
        report=out/"new_customer.html";dl.value.save_as(str(report))
        # Recipient has no common storage or network with the editor.
        receiver=browser.new_context(viewport={"width":390,"height":844},offline=True,accept_downloads=True)
        recipient=receiver.new_page();listen(recipient)
        recipient.goto(report.as_uri())
        assert recipient.locator("article").count()==1
        assert recipient.evaluate("document.documentElement.lang")=="en"
        assert recipient.locator(".feedback-suggestion option").all_text_contents()==["Comment only","Suggest approval","Needs changes","Needs another check"]
        assert "原片6秒对应修订8秒" in recipient.locator("article").inner_text()
        form=recipient.locator(".feedback-form")
        form.locator("summary").click()
        form.locator(".feedback-suggestion").select_option("comment")
        form.locator(".feedback-text").fill("Synthetic sample: please continue the manual review.")
        recipient.locator("#feedbackFloatingButton").click()
        recipient.locator("#feedbackName").fill("Sample reviewer")
        with recipient.expect_download() as dl:
            recipient.locator("#downloadFeedback").click()
        reply=out/"reply.json";dl.value.save_as(str(reply))
        assert len(json.loads(reply.read_text(encoding="utf-8"))["entries"])==1
        page.locator("#jsonFile").set_input_files(str(reply))
        page.wait_for_function('document.querySelector("#feedbackDialog").open')
        assert page.locator("#feedbackRows [data-feedback-status=match]").count()==1
        assert page.locator("#feedbackRows input:checked").count()==0
        page.locator("#feedbackSelectMatches").click()
        page.locator("#feedbackApply").click()
        page.wait_for_function('!document.querySelector("#feedbackDialog").open && project.notes[1].replies?.length===1')
        assert page.evaluate("project.notes.map(n=>({id:n.id,detail:n.detail,status:n.reviewStatus}))")==before
        assert not errors,errors
        assert not any(u.startswith(("http:","https:")) for u in requests)
        receiver.close();owner.close();browser.close()
    # Ensure the smoke flow did not leave persistent files in the staged folder.
    subprocess.run([sys.executable,str(root/"verify_package.py"),"--directory",str(root)],check=True)
    print("PASS — bilingual start, actual local sample and revision, fresh selected English-interface customer report, independent reply JSON, explicit append and unchanged original approval; zero HTTP requests.")

if __name__=="__main__":
    main()
