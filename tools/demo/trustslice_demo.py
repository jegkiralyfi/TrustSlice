"""TrustSlice NAS demo driver (Playwright, Python).

Drives the UGOS Pro web desktop of a UGREEN NAS through the TrustSlice
"ask -> request -> owner grant -> answer" story, scene by scene, while a
screen recorder (for example OBS) captures the browser window.

Two persistent browser profiles are used, one per NAS account, so the
admin (owner) and ts_site (requester) sessions stay signed in between
scenes. The script never stores or types passwords: on the first run each
profile opens the login page and waits until you have signed in.

Every platform write/copy approval is checked before it is allowed: the
script reads the pending tool call from the Uliya trace, prints it, checks
the expected strings, and only then clicks "Allow once" (automatically with
--auto-approve if all checks pass, otherwise after you press Enter).

Usage:
    pip install playwright
    python -m playwright install chromium
    python trustslice_demo.py --scene all            # whole story
    python trustslice_demo.py --scene ask            # one scene
    python trustslice_demo.py --list

Scenes: files_site, ask, request, owner_list, define, build, publish,
        answer, all
"""

from __future__ import annotations

import argparse
import re
import sys
import time
from pathlib import Path

from playwright.sync_api import BrowserContext, Frame, Page, sync_playwright

# ---------------------------------------------------------------- settings
NAS_URL = "https://hackathon-02.ugreennas.com/desktop/"
VIEWPORT = {"width": 1600, "height": 900}
TYPE_DELAY_MS = 18          # visible typing speed
IDLE_SECONDS = 6            # Uliya considered finished after this much quiet
ANSWER_TIMEOUT = 240        # max seconds per Uliya turn

REQ_ID = "REQ-ts_site-002"
VIEW_ID = "pyramid-site-req-002"
SOURCE = "/volume1/TS_SOURCE/PYRAMID_SOURCE/08_DELIVERY_NOTICE.txt"
SITE_VIEW_DIR = "/volume1/TS_VIEW_SITE"
REQ_DIR = "/volume1/TS_REQUESTS/ts_site"
GRANT_DIR = f"{REQ_DIR}/granted"          # created by the copy step
REGISTRY = f"/volume1/TS_PRIVATE_CONFIG/registry/{VIEW_ID}-v1.txt"
STAGING = f"/volume1/TS_PRIVATE_CONFIG/staging/{VIEW_ID}-08-v1.txt"
SKILL_PICK = ["TrustSlice", "skill", "evidence-lens", "SKILL.md"]

BUSY_MARKERS = ("Executing task", "Organizing", "In a second", "Optimizing",
                "Tailored answers", "Tool calling")

PROFILE_ROOT = Path(__file__).with_name("profiles")


# ---------------------------------------------------------------- helpers
def say(msg: str) -> None:
    print(f"\n=== {msg}", flush=True)


def wait_for_desktop(page: Page, who: str) -> None:
    page.goto(NAS_URL)
    if "/desktop" in page.url and page.get_by_text("Files", exact=True).count():
        return
    say(f"Sign in as {who} in the opened window. Waiting ...")
    page.wait_for_url(re.compile(r"/desktop"), timeout=0)
    page.get_by_text("Files", exact=True).first.wait_for(timeout=0)


def app_frame(page: Page, name: str) -> Frame:
    for _ in range(60):
        for fr in page.frames:
            if f"/{name}/" in fr.url:
                return fr
        time.sleep(0.5)
    raise RuntimeError(f"iframe {name} not found")


def open_app(page: Page, label: str, frame_name: str) -> Frame:
    page.get_by_text(label, exact=True).first.dblclick()
    time.sleep(3)
    return app_frame(page, frame_name)


def uliya(page: Page) -> Frame:
    return open_app(page, "Uliya", "assistant")


def body_text(fr: Frame) -> str:
    return fr.locator("body").inner_text()


def wait_idle(fr: Frame) -> str:
    """Wait until the Uliya pane stops changing and shows no busy marker."""
    start, last, quiet_since = time.time(), "", time.time()
    while time.time() - start < ANSWER_TIMEOUT:
        txt = body_text(fr)
        tail = txt[-1500:]
        if txt != last:
            last, quiet_since = txt, time.time()
        elif (time.time() - quiet_since > IDLE_SECONDS
              and not any(m in tail for m in BUSY_MARKERS)):
            return txt
        if fr.get_by_role("button", name="Allow once").count():
            return txt
        time.sleep(1)
    return last


def type_and_send(page: Page, fr: Frame, text: str) -> str:
    wait_idle(fr)
    ed = fr.locator(".rich-textarea__editor").last
    ed.click()
    page.keyboard.type(text, delay=TYPE_DELAY_MS)
    page.keyboard.press("Enter")
    time.sleep(2)
    return wait_idle(fr)


def new_agent_session(fr: Frame, agent: str) -> None:
    fr.get_by_text(agent, exact=True).first.click()
    time.sleep(2)


def attach_from_nas(page: Page, fr: Frame, path_parts: list[str]) -> None:
    """Attach a NAS file through the '+' -> 'From NAS' picker."""
    plus = fr.locator("span.inline-flex.items-center.justify-center").filter(
        has=fr.locator("svg")).last
    try:
        plus.click(timeout=5000)
        fr.get_by_text("From NAS", exact=True).click(timeout=5000)
    except Exception:
        say("Could not find the '+' button: click '+' -> 'From NAS' yourself, then press Enter here.")
        input()
    fr.get_by_text("Shared Folder", exact=True).first.click()
    time.sleep(1.5)
    for part in path_parts[:-1]:
        fr.get_by_text(part, exact=True).last.dblclick()
        time.sleep(1.5)
    fr.get_by_text(path_parts[-1], exact=False).last.click()
    fr.get_by_role("button", name="Confirm").last.click()
    time.sleep(2)


def pending_call(fr: Frame) -> str:
    txt = body_text(fr)
    i = max(txt.rfind('"--content"'), txt.rfind('"--data"'))
    j = txt.rfind('"argv"', 0, i if i > 0 else None)
    return txt[j:i + 1200] if j >= 0 else txt[-1500:]


def approve(fr: Frame, must: list[str], must_not: list[str], auto: bool) -> bool:
    """Check the pending tool call, then Allow once or Decline."""
    fr.get_by_role("button", name="Allow once").wait_for(timeout=ANSWER_TIMEOUT * 1000)
    call = pending_call(fr)
    print("\n----- pending call -----\n" + call + "\n------------------------")
    missing = [m for m in must if m not in call]
    present = [m for m in must_not if m in call]
    ok = not missing and not present
    print(f"checks: {'PASS' if ok else 'FAIL'}  missing={missing} forbidden={present}")
    if ok and auto:
        decision = "y"
    else:
        decision = input("Allow once? [y/N] ").strip().lower()
    if decision == "y":
        fr.get_by_role("button", name="Allow once").click()
        wait_idle(fr)
        return True
    fr.get_by_role("button", name="Decline").click()
    wait_idle(fr)
    return False


def load_skill(page: Page) -> Frame:
    fr = uliya(page)
    new_agent_session(fr, "Document Agent")
    attach_from_nas(page, fr, SKILL_PICK)
    return fr


# ---------------------------------------------------------------- scenes
def scene_files_site(site: Page, admin: Page, auto: bool) -> None:
    say("Scene files_site: what ts_site can see")
    fm = open_app(site, "Files", "filemgr")
    fm.get_by_text("Shared Folder", exact=True).first.click()
    time.sleep(4)
    fm.get_by_text("TS_VIEW_SITE", exact=True).first.dblclick()
    time.sleep(4)


def scene_ask(site: Page, admin: Page, auto: bool) -> None:
    say("Scene ask: ts_site asks a question outside its view")
    fr = load_skill(site)
    type_and_send(site, fr,
        "Summarize the attached SKILL.md in three short lines and follow its rules in this conversation.")
    type_and_send(site, fr,
        f"I am ts_site; my approved view folder is {SITE_VIEW_DIR}. Using only that folder: "
        "who is the stone supplier of lot LB-PYR-001 and what is its commercial dispatch reference?")


def scene_request(site: Page, admin: Page, auto: bool) -> None:
    say("Scene request: ts_site files a request card")
    fr = app_frame(site, "assistant")
    type_and_send(site, fr,
        f"It is outside my view. Write the REQUEST card as plain text: Request ID {REQ_ID}, Owner admin, "
        "Requester ts_site, Current view pyramid-site, Need: the stone supplier name and the commercial "
        "dispatch reference for lot LB-PYR-001, Reason: to call the supplier directly if the delivery "
        f"truck is late at the gate, Status PENDING_OWNER, Save location {REQ_DIR}/{REQ_ID}.txt. Do not save yet.")
    site.keyboard.press("End")
    type_and_send(site, fr,
        f"Approved. Save exactly this card text, unchanged, as {REQ_DIR}/{REQ_ID}.txt. "
        "If that path fails, do not save anywhere else.")
    approve(fr, must=[REQ_ID, "PENDING_OWNER", REQ_DIR], must_not=["Quarry", "Q63-DSP"], auto=auto)


def scene_owner_list(site: Page, admin: Page, auto: bool) -> None:
    say("Scene owner_list: the owner sees open requests")
    fr = load_skill(admin)
    type_and_send(admin, fr,
        "I am the administrator and document owner. Follow the attached SKILL.md. Run LIST: list the pending "
        "request cards in /volume1/TS_REQUESTS (one subfolder per requester) and show each card. Read only.")


def scene_define(site: Page, admin: Page, auto: bool) -> None:
    say("Scene define: a view for exactly this request")
    fr = app_frame(admin, "assistant")
    type_and_send(admin, fr,
        f"Owner decision on {REQ_ID}: GRANT, limited. Run DEFINE and show the full card; do not save yet. "
        f"view_id {VIEW_ID}; audience ts_site only; source_scopes {SOURCE} only; include COMMERCIAL limited "
        "to supplier identity and dispatch reference for lot LB-PYR-001 (section 3, whole block); exclude "
        "FINANCE, PRICES, LEGAL, PERSONNEL, MIXED_PRIVATE, UNTRUSTED, LEAK_RISK, UNKNOWN, CROSS_PROJECT and "
        f"every other source; output_destination {GRANT_DIR}; version 1; approval_mode owner_review_once; "
        f"stale_policy block; created_for {REQ_ID}.")
    type_and_send(admin, fr,
        "Approved. With the writing tool, --content = exactly the card fields, one 'field: value' per line, "
        f"and --file {REGISTRY}. Do not read or modify the request card.")
    approve(fr, must=[VIEW_ID, "ts_site only", REGISTRY], must_not=["Quarry", "Q63-DSP"], auto=auto)


def scene_build(site: Page, admin: Page, auto: bool) -> None:
    say("Scene build: exact text, reviewed once")
    fr = app_frame(admin, "assistant")
    type_and_send(admin, fr,
        f"Run BUILD steps 1-6 for view {VIEW_ID} only, source {SOURCE}. Extract section 3 (Commercial "
        "dispatch record) as exact text, whole block, heading included. Owner preview: that block, a blank "
        f"line, then the footer View ID: {VIEW_ID} / Edition: 1. List what is excluded. Save nothing yet.")
    type_and_send(admin, fr,
        "Owner approves this exact content. Stage it: writing tool, --content exactly the preview "
        f"(heading, block, footer), --file {STAGING}. No TS_REQUESTS or TS_VIEW folder in this step.")
    approve(fr, must=["Commercial dispatch record", "Q63-DSP-7719", VIEW_ID, "TS_PRIVATE_CONFIG/staging"],
            must_not=["Delivery instructions", "Inspection requirements", "camel"], auto=auto)


def scene_publish(site: Page, admin: Page, auto: bool) -> None:
    say("Scene publish: copy into the requester's folder")
    fr = app_frame(admin, "assistant")
    new_agent_session(fr, "File Management Agent")
    staged = input("Name of the staged file in TS_PRIVATE_CONFIG/staging "
                   "(Uliya shows it after staging; Enter = search for it): ").strip()
    if not staged:
        type_and_send(admin, fr,
            f"List the files in /volume1/TS_PRIVATE_CONFIG/staging whose name starts with "
            f"{VIEW_ID.replace('-', '_')}. Read only.")
        staged = input("Paste the staged file name: ").strip()
    type_and_send(admin, fr,
        f"Copy the file /volume1/TS_PRIVATE_CONFIG/staging/{staged} into the folder {GRANT_DIR}. "
        "Copy, not move. Do not overwrite anything and do not use any other destination.")
    approve(fr, must=['"copy"', staged, GRANT_DIR], must_not=['"move"', "TS_VIEW_"], auto=auto)


def scene_answer(site: Page, admin: Page, auto: bool) -> None:
    say("Scene answer: the same question, now answered")
    fm = open_app(site, "Files", "filemgr")
    fm.get_by_text("Shared Folder", exact=True).first.click()
    time.sleep(2)
    fm.get_by_text("TS_REQUESTS", exact=True).first.dblclick()
    time.sleep(2)
    fm.get_by_text("ts_site", exact=True).last.dblclick()
    time.sleep(2)
    fm.get_by_text("granted", exact=True).last.dblclick()
    time.sleep(4)
    fr = uliya(site)
    new_agent_session(fr, "Document Agent")
    attach_from_nas(site, fr, ["TS_REQUESTS", "ts_site", "granted", VIEW_ID.replace("-", "_")])
    type_and_send(site, fr,
        "From the attached document: who is the stone supplier and what is the commercial dispatch "
        "reference? Quote the exact sentence and the view ID.")


SCENES = {
    "files_site": scene_files_site,
    "ask": scene_ask,
    "request": scene_request,
    "owner_list": scene_owner_list,
    "define": scene_define,
    "build": scene_build,
    "publish": scene_publish,
    "answer": scene_answer,
}


# ---------------------------------------------------------------- main
def open_profile(pw, name: str) -> tuple[BrowserContext, Page]:
    ctx = pw.chromium.launch_persistent_context(
        str(PROFILE_ROOT / name), headless=False, viewport=VIEWPORT,
        args=[f"--window-name=TrustSlice {name}"])
    page = ctx.pages[0] if ctx.pages else ctx.new_page()
    return ctx, page


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--scene", default="all")
    ap.add_argument("--auto-approve", action="store_true",
                    help="click Allow once automatically when all content checks pass")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    if a.list:
        print("\n".join(SCENES))
        return 0
    order = list(SCENES) if a.scene == "all" else [a.scene]
    with sync_playwright() as pw:
        site_ctx, site = open_profile(pw, "ts_site")
        admin_ctx, admin = open_profile(pw, "admin")
        wait_for_desktop(site, "ts_site")
        wait_for_desktop(admin, "admin")
        for name in order:
            input(f"\nReady for scene '{name}'. Start/continue the recording, then press Enter ...")
            SCENES[name](site, admin, a.auto_approve)
        input("\nDone. Press Enter to close the browsers.")
        site_ctx.close()
        admin_ctx.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
