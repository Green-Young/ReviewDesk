# Contributing and local development / 本地开发

ReviewDesk software is MIT-licensed. Contributions are welcome; use only public or synthetic data. See LICENSE and SOURCES.md for software and example footage terms.

## No-install runtime
Extract the entire folder and open index.html in desktop Chrome/Edge. Keep any real project in a separate browser profile. Use the included public-domain-derived sample for tests.

## Offline integrity check
Python 3.10+ standard library is sufficient. From the extracted folder:
```sh
python verify_package.py
```
Or inspect the outer ZIP without extracting:
```sh
python verify_package.py --archive /path/to/ReviewDesk-beta.zip
```
This checks the exact profile-specific allowlist, application version, status, license metadata, paths, CRC for ZIPs, SHA-256 and sizes. It is not a signature or proof of ownership. A mismatch requires a new verified bundle; do not overwrite the original.

## Optional independent browser smoke test
In a new virtual environment outside the bundle, install the developer-only dependency from requirements-dev.txt (this setup requires network). Use an existing Chrome/Edge or install Playwright Chromium in that environment. The smoke test itself uses offline browser contexts and a temporary output directory; it does not use a real browser profile or persist changes to this folder.
```sh
python -m pip install -r requirements-dev.txt
python smoke_reviewdesk.py --channel msedge
```
For a separate Chromium executable use `--executable-path`. It verifies the sample reaches a generated customer report, independent recipient JSON and explicit append without changing the original review status. It is not a full engineering regression suite, device or NLE certification.

Use the repository issue template for non-security issues with a synthetic reproduction and the application SHA. For security concerns see SECURITY.md. Do not send production footage, real comments, browser profiles, credentials or identifying file paths.
