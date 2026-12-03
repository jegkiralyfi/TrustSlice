# TrustSlice NAS demo driver

`trustslice_demo.py` plays the TrustSlice story on a UGREEN NAS (UGOS Pro web desktop) with Playwright, scene by scene, while a screen recorder captures the browser window.

Story: `ts_site` asks for a fact outside its view → gets "not in your view" → files a request card → the owner lists requests, defines a view for exactly this request, reviews the exact text once and publishes it into the requester's folder → `ts_site` asks the same question and gets a quoted answer.

## Setup (Windows, macOS or Linux)

```
pip install playwright
python -m playwright install chromium
```

About 0.5 GB for the browser. Recordings: roughly 1 GB per hour at 1080p in OBS; an external drive is fine as the OBS output folder.

## Run

```
python trustslice_demo.py --list
python trustslice_demo.py --scene all
python trustslice_demo.py --scene ask          # single scene, repeatable
python trustslice_demo.py --scene all --auto-approve
```

- Two browser windows open: `ts_site` and `admin`, each with its own profile folder (`profiles/`). Sign in once per window; the script never types passwords.
- Before each scene the script waits for Enter, so you can start or resume the OBS recording.
- Every platform approval is checked first: the pending tool call is printed and tested for expected and forbidden strings (for example, the request card must not contain the supplier name). Without `--auto-approve`, you confirm each approval with `y`.
- Uliya's answers are produced live by the NAS model and can vary; re-run a single scene if an answer is off.

## Before recording

- Change `REQ_ID` / `VIEW_ID` at the top of the script for every full take, or move earlier demo files to the Recycle Bin as admin.
- The copy step creates `TS_REQUESTS/ts_site/granted/` and places the published view there.
- In OBS, use a Window Capture of the two browser windows.
