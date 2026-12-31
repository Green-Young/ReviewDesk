# ReviewDesk · 产品需求 / Product requirements
**R102 Public Beta / 公开 Beta · MIT 软件许可。**

## 为什么做 / Problem
- 反馈只有“这里再改一下”，缺少时间码、可对照图证与验收标准。
- 修订后需要人工核对同一事件的前后画面，不能把备注或客户建议当成批准。
- 客户只需要与自己有关的意见和图像；不应该为了回复一条意见再上传整段原片。

ReviewDesk is a local-first review workspace: timestamped or whole-video notes, revision evidence, and selective offline handoff. It is not a video editor, live multi-user server or cloud media library.

## 核心用户与任务 / Users and jobs
| 用户 / User | 任务 / Job | 成功条件 / Outcome |
|---|---|---|
| 剪辑师 / Editor | 记录现象、修改和验收标准 / Record the issue, change and criteria | 可定位，可附实际截图 / Locatable note with optional real frame |
| 审片人 / Reviewer | 比较原版修订版 / Compare versions | 明确对齐依据，人工验收 / Explicit alignment and human decision |
| 客户 / Client | 仅接收指定意见并回传 / Reply to selected feedback | 离线HTML和回传JSON，不含原片 / Offline HTML and feedback JSON, no original media |
| AI辅助创作者 / AI-assisted creator | 可选诊断，人工采纳 / Optional diagnosis with human control | 仅显式选择、核对、添加 / Explicit scope, review and apply |

## 验收场景 / Acceptance scenarios
| 编号 | 必需行为 / Required behavior | 可复现验收 / Reproducible acceptance |
|---|---|---|
| A01 | 本地开始，无账号或服务器 / Local start | 解压、离线打开，样例可播放；无核心HTTP / Extract, open offline, play sample; no core HTTP |
| A02 | 时间点、区间、全片意见；人工保存 / Point, range and whole-video notes | 新建、定位、保存、再次打开；文字和审批状态准确 / Create, locate, save and reopen |
| A03 | 实际截图和返修对照 / Real screenshot and revision comparison | 样例验证原修图证、实际时间与人工对齐；不自动审批 / Verify source/revision evidence and timing |
| A04 | 选择性客户审阅单 / Selected customer review | 仅所选文本与允许图片；预览后人工导出HTML / Share only selected data after preview |
| A05 | 审阅回传 / Recipient replies | 独立离线接收端回传JSON，编辑端预览匹配、明确追加；原审批不变 / Independent offline reply, explicit matched append, approval unchanged |
| A06 | 项目备份、验真和恢复 / Project backup and recovery | 导出并核清单/CRC/SHA、回读；原片不入包、缺图明确 / Verify backup, omit original media, disclose evidence omissions |
| A07 | 可选AI / Optional AI | 默认离线手动；显式选择截图/文字，API须人配置并确认；只加选中建议，无自动审批 / Manual default; explicit external request; selected apply only |
| A08 | 未提交文字保护 / Unsubmitted text | 部分添加保留剩余；主动备份文字，恢复需核对素材，默认未选、不恢复旧图 / Preserve remaining edits; explicit backup/restore, identity unverified |
| A09 | 严谨重复提示 / Duplicate hints | 精确字段提示、无提示不等于无重复；不自动合并，过期peer隐藏 / Exact read-only hints, no merge, stale peer hidden |
| A10 | 键盘、AX与响应布局 / Keyboard, AX, responsive layout | 同起点建议可区分、可见描述关联、空间键选择、44px目标；测试四模拟视口 / Distinct names/descriptions, Space, 44px targets, simulated viewports |
| A11 | 应用分发验真 / Distribution consistency | 固定成员、清单 SHA-256、CRC、版本标识可检查；一致不等于可信签名 / Fixed members, hashes, CRCs, version; not a signature |
| A12 | 故障保护 / Failure handling | 空间不足、另一窗写入、迟到读取、取消不覆盖现有项目 / Quota, peer writes, late reads and cancellations do not overwrite |
| A13 | AI选段来源与边界 / Diagnosis range provenance | 长范围仅预填前30秒并显示原范围、末尾点合理向前预填、无效或过短范围不自动分析、未完成范围不借旧意见；人工调整/取消/冻结正确 / Explain 30s cap and end-point context; reject invalid scope; no borrowed old endpoint, automatic sampling or send |

以上为验收要求，不代表未经测试的真实客户、实体手机、实际读屏器、外部API或指定剪辑器导入已经认证。结果必须按同构建的实际验收报告区分。
These are acceptance requirements, not a certification of real clients, physical mobile devices, actual screen readers, live third-party APIs or specific NLE imports. Outcomes must come from actual same-build evidence.

## 隐私和非目标 / Privacy and non-goals
- 核心流程原片本地读取，没有强制账户、远程媒体上传或遥测。
- 本地存储不是永不丢失的备份；浏览器崩溃或移动端后台强杀不保证恢复。重要资料需主动导出并验真，ZIP和HTML本身不加密。
- 可选第三方 AI 只有明确配置并发送时才产生外部请求；费用与数据处理由第三方决定，不能用截图判断真实音频。
- 静态图证、像素差异、客户回传、AI建议均不是自动验收；素材身份未核验的草稿需人工判断。
- No automatic approval, deduplication, publication, account requirement or server synchronization; no claim of free API access or full English editor. Desktop Chrome/Edge is the intended validation baseline.

## 发布门禁 / Release gate
1. 公开分发仅清洁白名单源树，不包含私有开发历史或原始验收材料。
2. 核实软件 MIT 许可与示例来源署名，保留安全问题的私密报告方式。
3. 同版本真实样例、双语入门、清单、独立离线验收以及新访客路径一致。
4. 清查误带凭据、个人信息、私有文件与视频，不把模式扫描当成完整隐私审计；有不确定内容停止发布。
5. 用户反馈和实际使用验证决定后续版本优先级。

[English starting guide](START_EN.html) · [中文上手](开始使用.html) · [Security](SECURITY.md) · [Rights and release status](RIGHTS_AND_RELEASE.md)

- Desktop short-height preview: show range provenance and complete sampling explanation above the fixed footer without reducing font or frame size.

### R97 原版来源 / Original source contract
- 诊断与可见A/B状态解耦：原版时间、字幕、静帧一致；修订版不自动附带，人工编辑字幕仅按实际预览输出。合成原修字幕/图证及API mock逐通路验证，不改原审批。
- 所有采样帧明确原版来源、完整毫秒时码不截断；短桌面成功准备后最少必要滚动，让采样说明不被底栏遮盖，其他尺寸维持已有滚动及44px触控。

- 真实短横屏 peer 冻结只读且无需恢复建议时，缩减素材预览段间留白；保持原版完整时码、相似画面标识、文本/图片尺寸和固定底部提示完整可见，不改变任何操作。

- 短横屏取消API重试且保留旧建议时，仅收紧诊断输出摘要上下留白，真实568×320恢复内容区≥100px，文本、44px按钮、审批和网络边界不变。

### R102 整合交付合同 / Integrated delivery
- R98：显式0图模式只按文字、原版区间，不包括图像、音轨、采样时点，不声称核验画面或声音；历史仅文字禁图、未知来源不升格。
- R99：筛选内已保存意见精确JSON，白名单字段；无未选内容、草稿、私有ID、文件名或图证；越界提示不自动更改时点、状态。
- R100：人工改写保留历史来源前缀、时间及原审批；当前人工图证不代表历史AI看过画面，按显式选择输出。
- R101：五种创作关注点模板，选择仅预览、明确追加、保留原文，240 UTF16超限拒截断、精确重复不变、中文IME候选保护。
- R102：宽≥1024且准备预览后左右独立滚动、短屏与预准备共享；每栏实际可聚焦溢出区与原生翻页，外层文档在AI弹窗打开时不穿透滚动，固定底栏可达；保留重准备、取消旧建议、peer、在途、审批及所有明确人工确认门禁。两项短屏留白修复一并保留。
- R98–R101是研发阶段，合并为R102同构建完整回归，不声明分别独立发布；正式工作状态与使用者本机迁移须保持明确区别。

- 实际共编复核新增：桌面AI对话框打开时封锁外层滚轮/翻页而保留非零滚动位置，关闭精确恢复；冻结图像模式的短屏隐藏不能操作的0图切换提示（文字模式查看本地帧仍可达），原本被裁掉的近似标识恢复全显。

- 短横屏完成本地预览时初始滚动仅补齐三张截图选择控件的可见区，保持原0图入口可继续滚动查找；所有44px控件与实际 ZIP/JSON 导出一致。
