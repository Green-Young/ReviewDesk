using Microsoft.Web.WebView2.Core;
using Microsoft.Web.WebView2.WinForms;
using System.Reflection;
using System.Text;

namespace ReviewDesk.Desktop;

internal static class Program
{
    [STAThread]
    private static void Main(string[] args)
    {
        ApplicationConfiguration.Initialize();
        // A deliberately separate synthetic QA profile; no remote debugging,
        // arbitrary profile paths, host bridge, or privileged options.
        bool smokeProfile = args.Length == 1 && args[0] == "--test-profile";
        Application.Run(new ReviewDeskWindow(smokeProfile));
    }
}

internal sealed class ReviewDeskWindow : Form
{
    private const string Origin = "https://reviewdesk.invalid";
    private const string AppUrl = Origin + "/index.html";
    private const string LocalBlob = "blob:" + Origin + "/";
    private static readonly string Csp =
        "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; " +
        "img-src 'self' data: blob:; media-src 'self' blob: data:; " +
        "connect-src https: http://localhost:* http://127.0.0.1:* http://[::1]:*; " +
        "frame-src blob: about:; font-src 'self' data:; worker-src blob:; " +
        "object-src 'none'; base-uri 'none'; form-action 'none'";
    private readonly WebView2 view = new() { Dock = DockStyle.Fill };
    private readonly bool smokeProfile;
    private byte[]? appBytes;
    private bool closing;

    internal ReviewDeskWindow(bool smokeProfile)
    {
        this.smokeProfile = smokeProfile;
        Text = smokeProfile ? "ReviewDesk R103 — QA profile" : "ReviewDesk · 审片台 R103";
        MinimumSize = new Size(560, 400);
        Size = new Size(1280, 800);
        StartPosition = FormStartPosition.CenterScreen;
        Controls.Add(view);
        var menu = new MenuStrip { BackColor = Color.FromArgb(255, 253, 244), ForeColor = Color.FromArgb(38, 57, 46) };
        var help = new ToolStripMenuItem("帮助 / &Help");
        var notices = new ToolStripMenuItem("第三方许可 / Third-party &notices");
        notices.Click += (_, _) => ShowNotices();
        help.DropDownItems.Add(notices);
        menu.Items.Add(help);
        Controls.Add(menu);
        MainMenuStrip = menu;
        Shown += async (_, _) => await InitializeAsync();
        FormClosing += (_, _) => closing = true;
    }

    private void ShowNotices()
    {
        using var dialog = new Form
        {
            Text = "ReviewDesk · Third-party notices / 第三方许可",
            StartPosition = FormStartPosition.CenterParent,
            Size = new Size(850, 650),
            MinimumSize = new Size(500, 400)
        };
        var text = new RichTextBox
        {
            Dock = DockStyle.Fill,
            ReadOnly = true,
            DetectUrls = false,
            WordWrap = true,
            Font = new Font("Segoe UI", 10f),
            BackColor = Color.White
        };
        var close = new Button { Text = "关闭 / Close", Dock = DockStyle.Bottom, Height = 40, DialogResult = DialogResult.OK };
        var assembly = Assembly.GetExecutingAssembly();
        var output = new StringBuilder("ReviewDesk application and native host: MIT.\n" +
            "Microsoft .NET 8.0.34 and WebView2 SDK 1.0.4443.33: original vendor notices follow.\n\n");
        const string prefix = "ReviewDesk.Notices.";
        foreach (var name in assembly.GetManifestResourceNames().Where(n => n.StartsWith(prefix, StringComparison.Ordinal)).OrderBy(n => n, StringComparer.Ordinal))
        {
            using var source = assembly.GetManifestResourceStream(name)!;
            using var reader = new StreamReader(source, Encoding.UTF8, true);
            output.Append("\n========== ").Append(name[prefix.Length..]).Append(" ==========\n").Append(reader.ReadToEnd()).Append("\n");
        }
        text.Text = output.ToString();
        dialog.Controls.Add(text);
        dialog.Controls.Add(close);
        dialog.CancelButton = close;
        dialog.ShowDialog(this);
    }

    private async Task InitializeAsync()
    {
        try
        {
            using var resource = Assembly.GetExecutingAssembly().GetManifestResourceStream("ReviewDesk.index.html")
                ?? throw new InvalidOperationException("Embedded application is absent.");
            using var memory = new MemoryStream();
            resource.CopyTo(memory);
            appBytes = memory.ToArray();

            var profile = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),
                "ReviewDesk", smokeProfile ? "WebView2-SmokeProfile" : "WebView2");
            Directory.CreateDirectory(profile);
            var options = new CoreWebView2EnvironmentOptions
            {
                // Disable the embedding runtime's managed tracking/browser-account
                // features. Never disable TLS, origin/CORS, or sandbox protection.
                AllowSingleSignOnUsingOSPrimaryAccount = false
            };
            var env = await CoreWebView2Environment.CreateAsync(null, profile, options);
            if (closing) return;
            await view.EnsureCoreWebView2Async(env);
            if (closing) return;
            var core = view.CoreWebView2;
            var settings = core.Settings;
            settings.AreHostObjectsAllowed = false;
            settings.IsWebMessageEnabled = false;
            settings.AreDevToolsEnabled = false;
            settings.AreDefaultContextMenusEnabled = false;
            settings.AreBrowserAcceleratorKeysEnabled = false;
            settings.IsStatusBarEnabled = false;
            settings.IsPasswordAutosaveEnabled = false;
            settings.IsGeneralAutofillEnabled = false;
            core.NavigationStarting += (_, e) => e.Cancel = !string.Equals(e.Uri, AppUrl, StringComparison.Ordinal);
            core.FrameNavigationStarting += (_, e) => e.Cancel = !(e.Uri == "about:blank" || IsLocalBlob(e.Uri));
            core.NewWindowRequested += (_, e) => e.Handled = true;
            core.PermissionRequested += (_, e) => { e.State = CoreWebView2PermissionState.Deny; e.SavesInProfile = false; };
            core.ServerCertificateErrorDetected += (_, e) => e.Action = CoreWebView2ServerCertificateErrorAction.Cancel;
            core.DownloadStarting += DownloadStarting;
            // No real server, no directory mapping or file API. The only top-level
            // document is the embedded, immutable application served in-memory.
            core.AddWebResourceRequestedFilter("*", CoreWebView2WebResourceContext.All, CoreWebView2WebResourceRequestSourceKinds.All);
            core.WebResourceRequested += (_, e) => ServeOrBlock(env, e);
            core.Navigate(AppUrl);
        }
        catch (WebView2RuntimeNotFoundException)
        {
            MessageBox.Show(this, "需要 Microsoft Edge WebView2 Evergreen Runtime。请使用微软官方渠道安装后重试。\nWebView2 Evergreen Runtime is required; install it from Microsoft's official download page.", "ReviewDesk", MessageBoxButtons.OK, MessageBoxIcon.Information);
            Close();
        }
        catch (Exception)
        {
            // Never expose private filenames/paths or configuration in a dialog.
            MessageBox.Show(this, "ReviewDesk 无法初始化。请确认 WebView2 运行时和本机用户存储权限，再重试。\nReviewDesk could not initialize its local runtime/profile.", "ReviewDesk", MessageBoxButtons.OK, MessageBoxIcon.Error);
            Close();
        }
    }

    private static bool IsLocalBlob(string uri) =>
        uri.StartsWith(LocalBlob, StringComparison.Ordinal) && uri.Length > LocalBlob.Length;

    private static bool IsAllowedApi(CoreWebView2WebResourceRequestedEventArgs e)
    {
        // The embedded app only sends explicitly user-confirmed API requests.
        // No native proxy or CORS/TLS bypass. The network rule independently
        // limits request shape, excludes URLs with credentials/query/fragment,
        // and prohibits external image/media/script or navigation requests.
        if (e.ResourceContext is not (CoreWebView2WebResourceContext.XmlHttpRequest or CoreWebView2WebResourceContext.Fetch))
            return false;
        if (e.Request.Method is not ("POST" or "OPTIONS")) return false;
        if (!Uri.TryCreate(e.Request.Uri, UriKind.Absolute, out var u)) return false;
        bool loopback = u.Host is "127.0.0.1" or "localhost" or "[::1]";
        return (u.Scheme == "https" || (u.Scheme == "http" && loopback)) &&
            u.Host != "reviewdesk.invalid" && u.UserInfo.Length == 0 && u.Query.Length == 0 &&
            u.Fragment.Length == 0 && u.AbsolutePath.EndsWith("/chat/completions", StringComparison.Ordinal);
    }

    private void ServeOrBlock(CoreWebView2Environment env, CoreWebView2WebResourceRequestedEventArgs e)
    {
        var uri = e.Request.Uri;
        if (uri == AppUrl && e.Request.Method == "GET" && e.ResourceContext == CoreWebView2WebResourceContext.Document)
        {
            e.Response = env.CreateWebResourceResponse(new MemoryStream(appBytes!, writable: false),
                200, "OK", "Content-Type: text/html; charset=utf-8\r\n" +
                "Cache-Control: no-store\r\nX-Content-Type-Options: nosniff\r\n" +
                "Referrer-Policy: no-referrer\r\nContent-Security-Policy: " + Csp);
            return;
        }
        if (uri == Origin + "/favicon.ico")
        {
            e.Response = env.CreateWebResourceResponse(new MemoryStream(), 204, "No Content", "Cache-Control: no-store");
            return;
        }
        // Generated in-process media/report URLs are handled by Chromium.
        if (IsLocalBlob(uri) || uri.StartsWith("data:", StringComparison.Ordinal) || uri == "about:blank") return;
        if (IsAllowedApi(e)) return;
        e.Response = env.CreateWebResourceResponse(new MemoryStream(), 403, "Forbidden", "Cache-Control: no-store");
    }

    private void DownloadStarting(object? sender, CoreWebView2DownloadStartingEventArgs e)
    {
        e.Handled = true; // suppress browser default download UI
        // Only a blob created by the immutable local application may be saved.
        if (!IsLocalBlob(e.DownloadOperation.Uri) || closing) { e.Cancel = true; return; }
        var deferral = e.GetDeferral();
        try
        {
            BeginInvoke(new Action(() =>
            {
                try
                {
                    if (closing) { e.Cancel = true; return; }
                    var name = Path.GetFileName(e.ResultFilePath);
                    if (string.IsNullOrWhiteSpace(name)) { e.Cancel = true; return; }
                    using var picker = new SaveFileDialog
                    {
                        Title = "保存审片台导出 / Save ReviewDesk export",
                        FileName = name,
                        Filter = "All files (*.*)|*.*",
                        AddExtension = false,
                        CheckPathExists = true,
                        OverwritePrompt = true,
                        RestoreDirectory = true
                    };
                    if (picker.ShowDialog(this) == DialogResult.OK)
                        e.ResultFilePath = picker.FileName;
                    else e.Cancel = true;
                }
                catch { e.Cancel = true; }
                finally { deferral.Complete(); }
            }));
        }
        catch { e.Cancel = true; deferral.Complete(); }
    }
}
