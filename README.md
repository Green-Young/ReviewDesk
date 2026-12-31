# ReviewDesk · R103 Public Beta

**Review the cut. Show exactly what changed. Keep source footage local.**

ReviewDesk is a local-first video review workspace: timestamped notes, annotated evidence, side-by-side revision checks and selected-only client feedback. No required server, account or AI subscription.

[中文说明](web/README.zh-CN.md) · [Full feature guide](web/README.md) · [Desktop build and system requirements](desktop/README.md) · [MIT license](LICENSE)

![Staged revision review recorded in the earlier R102 evaluation version](web/media/reviewdesk-proof-en.gif)

The silent historical demonstration uses staged notes and credited public-domain nature footage, not real client work. [Example source attribution](web/SOURCES.md).

## Start
- Windows x64: the Release's single-file native ReviewDesk executable requires Microsoft Edge WebView2 Evergreen Runtime, but not a separate .NET install. It is an unsigned Beta; only use a trusted download and verify the accompanying SHA-256. The desktop window does not launch an outside browser.
- Browser (Chrome or Edge): open [web/index.html](web/index.html), including a built-in example, or extract the verified standalone HTML distribution from Releases.
- Source build: see [desktop/README.md](desktop/README.md) for the pinned native build. The web folder is the complete 30-member standalone browser distribution; `python web/verify_package.py --directory web` checks its manifest, not publisher identity or the separate executable.

R103 brings warm ivory/sage colors, optional dark mode, subtle button feedback, and press-and-hold repeating frame and five-second transport controls.

## Contribute
Please report reproducible issues with synthetic data and the app version; do not upload client footage, private project files, customer details or credentials. [Contributing](web/CONTRIBUTING.md) · [Security & privacy](web/SECURITY.md) · [Rights](web/RIGHTS_AND_RELEASE.md).
