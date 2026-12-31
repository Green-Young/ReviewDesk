# ReviewDesk Desktop (R103 Beta)

Windows x64 native WinForms + Microsoft Edge WebView2 host. No separate browser window, install wizard, admin permissions, service, or startup registration. The published single-file EXE bundles the .NET Windows Desktop runtime. **Microsoft Edge WebView2 Evergreen Runtime is required separately** (usual on Windows 11/modern Windows 10). See Microsoft’s official WebView2 Runtime installation information. Older OS, ARM64 and x86 are not supported by this build.

The embedded application is the same public HTML at `../web/index.html`. The wrapper serves one in-memory document under a reserved `.invalid` HTTPS virtual origin; it does not run a server, extract user files, map folders, provide a native scripting bridge, or open arbitrary webpages. The WebView browser runtime may manage its own updates/telemetry independently; ReviewDesk document requests are locally blocked except explicitly selected HTTPS/local HTTP chat/completions API requests, still subject to Chromium CORS and TLS. Generated previews remain sandboxed. File selection is native; each exported blob requires a Save dialog and confirmation before overwriting.

The application stores its own browser data under the current Windows user's LocalAppData ReviewDesk WebView2 profile. Removing the executable does not remove that data. Export recovery backups and verify them before manually removing the profile. Browser and desktop projects are not automatically synchronized; use project ZIP exports/imports. A QA-only `--test-profile` flag opens a distinct local smoke-test profile without remote debugging or other privileges.

## Build

From this directory, install the official .NET SDK 8.0.428. Then:

```powershell
dotnet restore ReviewDesk.csproj --locked-mode
dotnet publish ReviewDesk.csproj -c Release --no-restore -r win-x64 -o ../publish -m:1 -p:PublishReferencesDocumentationFiles=false -p:PublishDocumentationFile=false
```

Pinned Microsoft.Web.WebView2 NuGet SDK 1.0.4443.33; runtime and dependency lock file are checked in. `ReviewDesk.exe` is the standalone desktop file, alongside upstream notices in the release distribution. The browser engine itself is external Evergreen; the .NET runtime may self-extract native files to its runtime cache. Use the native Help → Third-party notices menu to read all embedded upstream notice texts without network access. The binary is unsigned; Windows SmartScreen may warn. MIT software license applies to our application/host; Microsoft runtime and SDK components are subject to their upstream terms and notices. These sources and build commands are reproducible build inputs, not a guarantee of bit-identical output on every toolchain environment.

Windows publish troubleshooting: if the SDK copy transform reports MSB3094, use an absolute output directory without apostrophes. The documentation-only flags omit unused XML sidecars; they do not remove runtime components.
