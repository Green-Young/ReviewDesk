# Security and privacy / 安全与隐私

The core editor is a local HTML application. The full review workflow does not require an account, server or external AI. The browser stores project metadata and image evidence locally; browser data is not a recovery guarantee. Back up a project ZIP and the source media separately.

- Raw source media is not automatically uploaded or included in customer HTML/project backup ZIP. Selected stills, comments, subtitles and other disclosed items can contain confidential material: review them before sharing.
- Selected-only customer reports are explicit exports. Reply imports are untrusted, previewed and never automatically approve or overwrite original decisions. Multiple reply files require manual selection; transient source filenames help locate an error and are not persisted in the project or included in exported reports/backups.
- AI diagnostics are optional. If you configure an endpoint and explicitly confirm a request, selected material can leave the local machine. Do not provide credentials, confidential material or payment for a third-party service without authorization. External live API compatibility and cost are not certified.
- ZIP checksums and the included SHA manifest help detect accidental changes; they do not authenticate people or provide a signature.
- Browser, codec and filesystem limits apply. Current desktop Chrome and Edge have independent tested flows; do not infer real-device, actual NLE or full WebKit compatibility.

For non-security bugs, use the repository issue template with a minimal synthetic reproduction. For a potential vulnerability, do not disclose exploit details publicly; use the repository Security tab's private reporting feature if enabled, or ask the maintainer for a private channel before sharing details. No dedicated security-response SLA or contact is promised. Never include sensitive production assets or secrets.
