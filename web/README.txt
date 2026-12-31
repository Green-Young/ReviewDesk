审片台 ReviewDesk | R103 PUBLIC BETA / 公开 Beta
================================================
无需安装。先解压全部文件（不要在 ZIP 内直接打开），然后用当前 Chrome/Edge 打开「开始使用.html」或 index.html。
Unzip the whole folder first. Open START_EN.html (English guide), 开始使用.html (Chinese guide), or index.html in desktop Chrome/Edge. No account or server is required. The editor is currently Chinese. Customer reports can use English interface labels without translating supplied content; the English guide maps the actual Chinese editor controls.
兼容性：Firefox 仅部分流程通过测试；WebKit 系列浏览器因实测错误图证而禁用自动截图、变化扫描、AI 画面采样及验收双图重取。已有图证是否可用取决于本地存储；不要清理旧项目。独立客户单是静态 HTML，可在经过测试的 WebKit 环境展示双图并回传 JSON，但不代表 Safari 实机认证。
Compatibility: use desktop Chrome/Edge for the full workflow. Firefox has partial test coverage. Automated frame evidence is disabled for recognized WebKit browsers; prior evidence depends on local storage. Do not clear old projects. No guarantee for real Safari devices.

找工具：顶部「帮助 / 指南」→「找工具」，按关键词搜索20项常用任务；定位仅聚焦原入口，不执行操作。较早 R102 评估版（Beta 标签更新前）实际演示见 media/workflow-demo.mp4（中文）或 media/workflow-demo-en.mp4（英文字幕）。
Find tools: Help / Guide (帮助 / 指南) → Find tools (找工具); use keywords to find 20 tasks; locate is focus-only. Actual workflow videos from the prior R102 evaluation build (before public Beta labels) are in the media folder.

自己的视频：选择本地原片，M 打标，附图圈选 → 保存；可选添加修订版并比对。 已保存点标签可点「前后 3s」试看头尾自动裁定的前后文，点原卡或播放器「停止试看」、或 Escape 可停止；打开弹窗/切换素材会结束此次试看。只播放本机素材并沿用已有声音源，不改标签，不代表听审或逐帧验收。 短高横屏使用左侧视频和4个快捷入口、右侧意见编辑，左栏向下滚动可使用完整时间轴与更多工具；实体手机键盘未认证。
Saved point notes: 前后 3s plays up to 3 seconds on each side within local source boundaries. Stop with the same card or transport button, or Escape; opening a modal or changing media cancels it. It preserves the selected audio source and note; this is not proof of audiovisual quality. Short landscape review keeps the video and four quick actions on the left while notes scroll on the right; scroll the left pane deliberately for the full timeline/tools. Physical phone keyboards are not certified.
AI 手动回传：AI 选段诊断 → 准备本地预览 → 不用 API → 下载提示词＋截图 ZIP。仅允许分享时自行解压并交给视觉 AI，复制回答 JSON，核对当前批次，再校验并人工采纳。关闭或素材更改后旧批次失效。可为每条人工采纳意见显式附原版压缩样本图（默认不附图），标明实际抽帧时间，非验收。保存失败不会添加标签，可重试或保存无图的未提交建议作为人工恢复参考。无自动外发。
Manual AI: prepare local frames, download the selected JPGs and prompt, share only if permitted, paste the matching JSON reply and explicitly select suggestions. Optional explicitly selected source-sample image, actual timestamp, reference only, not approval; default no image. No automatic upload or approval.
示例快速闭环：
- 导入项目 / ZIP → sample/example_review.zip；打开 sample/01_original.mp4 原片；添加 sample/02_revision.mp4 修订。
- 0:02 橙色 TEMP 框已移除；0:06 原片对应修订0:08。开启单图 A/B 可放大标准双图。待复核状态需人工判定。
- 双击 sample/customer_review.html 是仅分享一条待复核意见的实际离线客户单，可直接阅读。因为 ZIP 恢复会重新分配证据 ID，随包客户单的回传可能标为旧报告冲突：核对后手动勾选才追加。练习一致匹配时，请导入示例后从当前项目「导出」→「客户审阅单」重新生成，选择一条意见；再在独立接收端填写、下载回传 JSON，并导回审片台明确选中采纳。原审批状态不会自动改变。也可一次多选最多5份同项目回传 JSON（合计100条），默认全不选、合并预览后人工确认；所选文件名仅临时用于本机辨识冲突，不进入项目和导出；项目备份/ZIP请单独导入。重复导入示例可能复制新项目，请只在用于练习的独立浏览器存储中操作。
- sample/complete_report.html 是完整示例离线报告；不含原视频，静态证据不是整段审核结论。
Sample walkthrough in English (current UI labels in Chinese):
1. Import project / ZIP (导入项目 / ZIP) → sample/example_review.zip. Open video (打开视频) → sample/01_original.mp4; More (更多) → Add revision (添加修订版) → sample/02_revision.mp4.
2. View verification pairs (查看验收双图): 0:02 removes orange TEMP; original 0:06 maps to revision 0:08. Use single-image A/B to inspect the saved still. Pending review is not approval.
3. Export (导出) → Customer review (客户审阅单（选择性 HTML）); select one note and optional proof, preview (预览所选意见), download a NEW HTML report. Open it separately in a clean browser profile, enter feedback, export feedback JSON (导出回传 JSON); import the JSON through (导入项目 / ZIP) and explicitly confirm the reply. No automatic approval. To collect multiple reviewers, choose up to 5 same-project feedback JSON files (100 entries total); import project backups/ZIP individually. Review and explicitly select replies before any append. The current preview shows local source names for conflict recovery, never persisted in the project or exported.
4. The bundled sample/customer_review.html is for viewing only: its reply may show a conflict after ZIP restore because evidence IDs are remapped. A newly generated report is the correct matching exercise. Neither customer reports nor project backup ZIP contain original media files. Stills do not certify entire scenes; keep the source files and a separately exported ZIP. Browser storage alone is not a backup.

- 长片局部视觉变化候选：视野超60秒时先点「聚焦播放头附近」，它只缩放、不自动扫描或跳播，再手动扫描；最多512×，约8小时32分片长可进入60秒视野，超限仍可看片打标。扫描结果只覆盖注明范围，不证明人工审片完成。
- 长片查漏：更多 → 本次经过范围（参考）。只列本次主时间轴≥1秒的未经过区间（最多前20段），点起点会暂停；静音、倍速、后台或修订对照可能计入，刷新/换片清零。不代表人看完、听审或通过；范围不保存，不进报告或ZIP。
- 本机备份：导出完整ZIP，另存到安全位置；最近项目 → 检查 ZIP 文件只读核验，不自动导入。
- 文件 fingerprint 或 SHA 只供本机完整性及素材关联核验，不是身份认证或数字签名。
- 旧的非标准画幅验收证据只看完整图；新双图红框仅标原版。裁切、重构图后须人工判断对应位置。

Privacy：原视频不会自动上传。客户报告仅含你明确选择的意见及可选图证，文字、图像仍可能含私人内容。AI 视觉诊断为可选用户配置，预览并确认后才发送。真实外部API兼容和费用未认证。浏览器存储不等于备份；移动HTML或清除浏览器存储前请备份。
MIT software license: see LICENSE. The nature footage retains its separate public-domain attribution. The package checksum is not a signature or authenticity guarantee. NPS public-domain-derived silent 480x270 footage only, attribution in SOURCES.md. No NPS endorsement. No actual customer material or confidential QA assets included. Desktop Chromium/Edge tests are not real-device or NLE integration certification.

R103：默认浅色，帮助页可切换深色；四个传输控制支持长按约1秒连续重复。Windows EXE 独立发布，HTML包仍可离线打开。
