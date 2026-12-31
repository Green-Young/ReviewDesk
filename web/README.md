# ReviewDesk

**Public Beta: R103.**

**Review the cut. Show exactly what changed. Keep source footage local.**

A single-file, local-first video review workspace that brings timestamped notes, annotated evidence, revision checks and offline client feedback together. Open the Windows x64 desktop application or the HTML in your browser: the core workflow needs no account, server, installation or AI subscription.

[中文 README](README.zh-CN.md) · [Quick start](START_EN.html) · [MIT license](LICENSE) · [Silent workflow demo](media/workflow-demo-en.mp4)

![Original and revised frame evidence in the earlier R102 evaluation build](media/reviewdesk-proof-en.gif)

*Workflow recorded on the earlier R102 evaluation build, before the Public Beta package labels changed. It uses staged notes and public-domain nature footage, not client work. The demo runs without sound; API mode uses only a local mock. [Sample attribution](SOURCES.md).*

## Why ReviewDesk?

- **Locate the issue.** Add point, range or whole-video notes, attach screenshots, and annotate them.
- **Verify the revision.** Compare original/revised evidence at a confirmed timecode. Preserve prior evidence; you make the review decision.
- **Send less.** Share only selected notes and stills via a standalone review HTML. The recipient returns a small feedback JSON. No need to upload the original video.
- **Retain control.** Keep important project backups, export timeline-marker CSV/experimental OTIO, and optionally ask AI for suggestions that you review manually.

ReviewDesk is not a video editor, hosted review service, or real-time multi-user server.

## What’s new in R103

- Warm ivory and sage light theme, optional dark appearance in Help / Guide.
- Subtle hover and press feedback with reduced-motion support.
- Press and hold ±1 frame or ±5 seconds for about one second to repeat; release to stop.

## Try it in 60 seconds

1. For Windows, use the separately published desktop EXE (see the repository desktop build instructions and platform requirements). For browser mode, download or extract the HTML package, then open [index.html](index.html) using desktop Chrome or Edge. The built-in example is available without external media.
2. Open a local video (打开视频), press **M** (标记此处) to mark a moment, write a note, optionally capture and annotate a still, and explicitly save.
3. Load a revised cut, align the relevant timecode, compare and save evidence.
4. Export a selected customer review HTML, then import a returned feedback JSON via **导入项目 / ZIP**, preview the matched replies, and choose whether to append them.

Try the full exercise with the [sample project](sample/example_review.zip), [original clip](sample/01_original.mp4) and [revision clip](sample/02_revision.mp4). [Standalone customer report](sample/customer_review.html). Help / Guide → Find tools (帮助 / 指南 → 找工具) locates existing controls without executing an action.

| Capability | Benefit |
|---|---|
| Timestamped notes and evidence | Know exactly where and what to fix |
| Revision A/B, wipe, and flash preview | See what changed, then explicitly save evidence |
| Selected-only client HTML and JSON reply | Share fewer details and retain human control |
| Local project ZIP and integrity check | Create and verify separate recovery copies |
| Optional AI diagnosis | Preview selected original material, ask explicitly, choose which advice to retain |

## Privacy, compatibility, and limits

- Source videos are not automatically uploaded or included in project ZIPs or customer reports. Text, captions, stills, and other chosen material can still reveal confidential information: inspect them before sharing. Browser storage is not a permanent recovery guarantee; export backups.
- The editor currently uses **Chinese labels**; the English quick-start maps the key actions, and recipients can use an English customer report without automatically translating its content.
- Desktop Chrome / Edge are the target; media codec support depends on the browser. The Public Beta has not been certified for real clients, physical phones, real screen readers, particular NLE imports or live third-party APIs.
- AI is optional; only an explicitly configured and confirmed third-party request can send selected original-relative text or stills. Never assume paid services are free. Comparison mode does not silently send the revised media. Open a separate source project if you want to analyze the revision.
- Advice, changed pixels, duplicate hints, and customer replies are evidence, not automatic approval. Restored advice is unchecked; media identity requires human confirmation. Range prefills name their source and limits and do not automatically sample or send material.

## Contribute / verify

[Product requirements](PRD.md) · [Contributing and offline verification](CONTRIBUTING.md) · [Security & privacy](SECURITY.md) · [Rights and distribution](RIGHTS_AND_RELEASE.md).

If this helps your editing workflow, star the project or share a reproducible improvement with a synthetic/public example. Please never post source footage, private screenshots, project files, private paths, credentials or customer details.

ReviewDesk software is MIT-licensed; the sample nature clips retain their NPS/Neal Herbert public-domain attribution. The included package manifest checks internal consistency, not publisher identity or authenticity.
