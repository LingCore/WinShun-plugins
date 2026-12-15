# Win顺 插件库

插件库支持“未审核的原生插件”类别，最低客户端为 Win顺 0.22.0。社区 exe/dll 包会明确标注未审核，安装和每次更新由用户确认。投稿步骤见 [CONTRIBUTING](CONTRIBUTING.md)。

[Win顺](https://github.com/LingCore/WinShun)（WinShun）是 Windows 上的搜索启动器。它的插件能给搜索框加关键字命令。这里是官方和社区插件的目录：社区插件的源码和发布包放在作者自己的 GitHub 仓库，官方插件的源码在 Win顺 主仓库、发布包在本仓库。这里为每个插件登记一个条目 `plugins/<id>.json`，写着去哪里下载、文件的 sha256。Win顺 的插件库读的就是用这些条目生成的列表。

## 怎么装

- Win顺 设置 → 插件 → **插件库**，点“安装并启用”，需要权限时先确认；拒绝后保留安装、保持关闭。Win顺 下载以后先核对大小和 sha256，对不上就不装。更新保留原来的开关。
- 或者在下面的表里点版本号，下载 `.wsplugin` 文件，再到 Win顺 设置 → 插件 → **从压缩包安装**，选这个文件。

装之前看一眼它要的权限。

## 插件

<!-- plugins:start -->
| 名称 | 关键字 | 说明 | 作者 | 权限 | 下载 |
|---|---|---|---|---|---|
| [Obsidian 快速记录中心](https://github.com/888bik/obsidian-quicknote) | `note` `记录` `笔记` `todo` `待办` `daily` `日记` `inbox` `收集箱` | 在 Win顺 中快速记录笔记、添加待办、打开日记和收集箱，并搜索标题与使用模板。 | 888bik | **files:write**、files:read | [1.0.2](https://github.com/888bik/obsidian-quicknote/releases/download/v1.0.2/888bik.obsidian-quicknote-1.0.2.wsplugin) |
| [空格补全冒号](https://github.com/Alexzz96/winshun-space-colon) | `colon` `冒号` | 在 Win顺 搜索框中输入前缀后按空格自动补全冒号，再按一次空格取消冒号；自动同步 Win顺 自定义前缀 | Alexzz96 | **ui**、files:read | [1.0.0](https://github.com/Alexzz96/winshun-space-colon/releases/download/v1.0.0/alexzz96.space-colon-1.0.0.wsplugin) |
| [剪贴板通知](https://github.com/Alioneo/winshun-copynotification) | `剪贴板通知` | 复制文字或图片时在桌面右下角弹出一张轻提示卡片，并把手机（小米互联）同步过来的内容接力写入剪贴板；不抢焦点、不打断输入 | Alioneo | **clipboard:read**、**clipboard:write**、**ui** | [0.3.3](https://github.com/Alioneo/winshun-copynotification/releases/download/v0.3.3/alioneo.copynotification-0.3.3.wsplugin) |
| [顺译 · 多源翻译](https://github.com/ailianyiren/winshun-omnitranslate) | `ot` `sy` `顺译` `翻译` `od` `cd` `查词` `trh` `翻译历史` | 支持有道词典与微软免 Key 翻译，以及智谱、AI 大模型、DeepL、百度、有道、火山、腾讯、Google 多服务并发流式对比，支持全局划词唤起、静默替换、代码变量命名与 Anki 导出 | anghost | **clipboard:read**、**clipboard:write**、**ui**、**network** | [1.1.0](https://github.com/ailianyiren/winshun-omnitranslate/releases/download/v1.1.0/anghost.translate-1.1.0.wsplugin) |
| [系统主题自动换](https://github.com/crazy-zxx/winshun-themeauto) | `主题` `zt` `theme` | 到点自动切换 Windows 11 的浅色/深色主题：自定义时间、日出日落（网络定位或指定坐标），或跟随 Windows 夜间模式。 | Xiangxin (@crazy-zxx) | **ui**、**network** | [1.0.1](https://github.com/crazy-zxx/winshun-themeauto/releases/download/v1.0.1/crazy-zxx.themeauto-1.0.1.wsplugin) |
| [易更名](https://github.com/LingCore/WinShun-plugins/tree/main/legacy/crazy-zxx.yigengming) | `br` `rename` `易更名` `批量重命名` `bc` `批量创建` | 带窗口界面的批量文件/文件夹创建与重命名，支持组合规则、实时预览、冲突检查和撤销。 | Xiangxin (@crazy-zxx) | **files:write**、**processes**、**clipboard:read**、**clipboard:write**、**ui**、files:read | [1.3.0](https://github.com/LingCore/WinShun-plugins/releases/download/crazy-zxx.yigengming-v1.3.0/crazy-zxx.yigengming-1.3.0.wsplugin) |
| [OCR Studio](https://github.com/LingCore/WinShun-plugins/tree/main/legacy/day.ocr) | `ocr` | 输入 ocr 打开截图与图片文字识别窗口，支持 OpenAI 兼容的视觉模型。 | Day (askd126) | **clipboard:read**、**clipboard:write**、**ui**、**network**、files:read | [1.1.2](https://github.com/LingCore/WinShun-plugins/releases/download/day.ocr-v1.1.2/day.ocr-1.1.2.wsplugin) |
| [批量重命名](https://github.com/LingCore/WinShun-plugins/tree/main/legacy/day.rename) | `pl` `cmm` | 查找替换、插入内容、自动编号、手动编辑与可选 AI 命名；先预览再执行，支持撤销。 | Day (askd126) | **files:write**、**clipboard:read**、**ui**、**network**、files:read | [1.2.0](https://github.com/LingCore/WinShun-plugins/releases/download/day.rename-v1.2.0/day.rename-1.2.0.wsplugin) |
| [Outlook 邮件](https://github.com/harafuhub/winshun-outlook) | `ol` `mail` | ol 关键词：通过 Windows 搜索索引查找经典 Outlook 的邮件和附件（PDF、Word、Excel 的内容），Enter 打开 | harafuhub | **processes** | [1.4.2](https://github.com/harafuhub/winshun-outlook/releases/download/v1.4.2/harafuhub.outlook-1.4.2.wsplugin) |
| [截图翻译](https://github.com/iuuuuuuuu/winshun-screenshot-translate) | `jst-service` `jst` `截图翻译` `jsel` `划词翻译` `jft` `剪贴板翻译` `jfy` `翻译面板` | 无需 Python 的原生截图、剪贴板、划词和鼠标指词翻译；支持可编辑原文、固定跟随、管理员选区及渠道自动降级。 | iuuuuuuuu | **files:write**、**processes**、**clipboard:read**、**clipboard:write**、**ui**、**network**、**elevated** | [0.4.49](https://github.com/iuuuuuuuu/winshun-screenshot-translate/releases/download/v0.4.49/iuuuuuuuu.screenshot-translate-0.4.49.wsplugin) |
| [保持唤醒](https://github.com/klineyan/winshun-awake) | `awake` `唤醒` `保持唤醒` | 四种保活模式：关闭、无限期、定时、到指定时间；可单独保持屏幕常亮，锁屏时自动释放屏幕请求 | klineyan | **clipboard:write**、**ui**、**system:settings** | [0.1.2](https://github.com/klineyan/winshun-awake/releases/download/v0.1.2/klineyan.awake-0.1.2.wsplugin) |
| [Obsidian 待办便签](https://github.com/learning-kai/winshun-obsidian-todo) | `otodo` `bq` `td` `便签` `清单` `待办便签` `倒计时` `djs` `timer` | 暖纸极简风 Obsidian 桌面待办便签（与 Tasks.md 实时双向同步），内置桌面倒计时磁贴（搜「倒计时 分钟数」即开即用）。 | learning-kai | **files:write**、**ui**、winshun:open、files:read | [1.3.1](https://github.com/learning-kai/winshun-obsidian-todo/releases/download/v1.3.1/learning-kai.obsidian-todo-1.3.1.wsplugin) |
| [图片压缩与格式转换](https://github.com/lifei6671/winshun-image-compress) | `img` `图片压缩` `image-compress` | 本地智能压缩与格式转换，逐张检查画质，保留原图 | lifei6671 | **files:write**、**processes**、**ui**、winshun:open、files:read | [3.1.4](https://github.com/lifei6671/winshun-image-compress/releases/download/v3.1.4/lifei6671.image-compress-3.1.4.wsplugin) |
| [IP 归属地](https://github.com/lifei6671/winshun-ip-location) | `ip` | 查询 IP 归属地，支持在线通路和离线库 | lifei6671 | **files:write**、**clipboard:write**、**network**、files:read | [0.1.4](https://github.com/lifei6671/winshun-ip-location/releases/download/v0.1.4/lifei6671.ip-location-0.1.4.wsplugin) |
| [问 AI](https://github.com/888bik/me.ai-ask) | `ai` | ai + 问题，回车提问，答案流式显示，答案出来后再回车复制全文 | 888bik | **clipboard:read**、**ui**、**network** | [1.2.4](https://github.com/888bik/me.ai-ask/releases/download/v1.2.4/me.ai-ask-1.2.4.wsplugin) |
| [倒计时](https://github.com/888bik/winshun-countdown) | `倒计时` | 原生 Go 版倒计时，无需安装 Python。支持多个计时器，到期后需确认并持续提醒。 | 888bik | **ui**、notifications | [1.8.2](https://github.com/888bik/winshun-countdown/releases/download/v1.8.2/me.countdown-1.8.2.wsplugin) |
| [打开网址](https://github.com/888bik/winshun-open-url) | `url` | 原生 EXE 版网址识别，无需安装 Python；支持从整段文字中提取多个网址，输入网址即可在默认浏览器打开。 | 888bik | 无 | [1.2.1](https://github.com/888bik/winshun-open-url/releases/download/v1.2.1/me.open-url-1.2.1.wsplugin) |
| [待办](https://github.com/888bik/me.todo) | `db` `todo` | 桌面待办便签：db 直接查看待办列表，支持搜索/添加/完成待办、标签与子任务、重复提醒、截止日期、今日/周/月视图、导入导出、完成统计、窗口尺寸记忆、单实例详情弹窗、月视图任务定位和锁定置顶 | 888bik | **ui**、notifications | [3.6.2](https://github.com/888bik/me.todo/releases/download/v3.6.2/me.todo-3.6.2.wsplugin) |
| [二进制工作台](https://github.com/ra9fael/winshun-binarylab) | `bits` `bytes` `struct` | 嵌入式开发的二进制工作台：位运算、字节流与结构体布局，支持 hextract TOML 记录格式；QML 界面复用宿主 Qt，是唯一维护的版本。 | ra9fael | **clipboard:write**、**ui**、files:read | [0.5.0](https://github.com/ra9fael/winshun-binarylab/releases/download/qml-v0.5.0/ra9fael.binarylab-0.5.0.wsplugin) |
| [老板键](https://github.com/ra9fael/winshun-bosskey) | `boss` `摸鱼` | boss 老板：一键全屏伪装：Windows 蓝屏 / Windows 更新 / gcc 编译现场 / 黑客帝国代码雨 / 黑洞吸积盘 / ASCII 水族馆；退出按键序列与自动消失时间可配置。 | ra9fael | **processes**、**ui** | [0.1.6](https://github.com/ra9fael/winshun-bosskey/releases/download/v0.1.6/ra9fael.bosskey-0.1.6.wsplugin) |
| [屏幕亮度](https://github.com/ra9fael/winshun-bright) | `bright` `亮度` | Ctrl+Alt+滚轮按鼠标所在屏调亮度（可改修饰键；内屏 WMI、外屏 DDC/CI，都不可用时可用软件遮罩模拟），Ctrl+Alt+点击开关暖色滤镜；bright 关键字按显示器逐台调节 | ra9fael | **ui**、**system:settings** | [0.9.0](https://github.com/ra9fael/winshun-bright/releases/download/v0.9.0/ra9fael.bright-0.9.0.wsplugin) |
| [光标回绕](https://github.com/ra9fael/winshun-cursorwrap) | `cursorwrap` `wrap` `环绕` | 光标到达屏幕外边时从对边进入（多显示器边缘拓扑，支持仅纵向/仅横向与按住 Ctrl/Shift 激活）；cursorwrap 关键字查看状态与开关 | ra9fael | **ui** | [1.2.0](https://github.com/ra9fael/winshun-cursorwrap/releases/download/v1.2.0/ra9fael.cursorwrap-1.2.0.wsplugin) |
| [磁盘透视 · QML](https://github.com/ra9fael/winshun-diskview) | `disk` | QML 磁盘占用可视化：固定 NTFS 整盘可选管理员权限的 MFT 快扫，其他路径走常规遍历；树图或圆盘、同步文件列表、面包屑与历史导航、筛选排序，以及确认后的回收站与永久删除。跟随 WinShun 主题，输入查询不触发扫描。 | ra9fael | **files:write**、**processes**、**clipboard:write**、**ui**、files:read、**elevated** | [0.3.24](https://github.com/ra9fael/winshun-diskview/releases/download/v0.3.24/ra9fael.diskview.qml-0.3.24.wsplugin) |
| [环境变量 / hosts / SSH 编辑](https://github.com/ra9fael/winshun-envhosts) | `env` `环境变量` `hosts` `sshm` `ssh` `sshm:keys` | 可视化编辑用户环境变量与 hosts 条目：交互窗口支持多选批量、分隔项编辑与中英文界面；改写前自动备份，系统级目标未提权时明确降级 | ra9fael | **files:write**、**processes**、**clipboard:write**、**ui**、files:read、**elevated** | [0.10.2](https://github.com/ra9fael/winshun-envhosts/releases/download/qml/v0.10.2/ra9fael.envhosts-0.10.2.wsplugin) |
| [晃动找鼠标](https://github.com/ra9fael/winshun-findmouse) | `mouse` `找鼠标` | 快速左右晃动鼠标时在指针位置显示一圈涟漪动效，帮助找回光标；也提供 mouse 关键字手动触发、开关检测和诊断 | ra9fael | **ui** | [0.4.4](https://github.com/ra9fael/winshun-findmouse/releases/download/v0.4.4/ra9fael.findmouse-0.4.4.wsplugin) |
| [软件包](https://github.com/ra9fael/winshun-packages) | `pkgs` `软件包` `packages` `包管理` `pkgs-only` `包只读` `pkgs-refresh` `包刷新` | 一站式查看、安装、卸载、升级 Scoop 与 WinGet 软件包：先查询，选中精确身份后再审阅计划并确认；不自动同意协议、不自行提权、不自动安装包管理器 | ra9fael | **files:write**、**processes**、**clipboard:write**、**ui**、**network**、files:read | [0.4.13](https://github.com/ra9fael/winshun-packages/releases/download/v0.4.13/ra9fael.packages-0.4.13.wsplugin) |
| [端口占用](https://github.com/ra9fael/winshun-port) | `port` `端口` | 查端口被谁占用：port 8080 列出监听/连接该端口的进程，Enter 结束，Ctrl+Enter 连子进程；port java 反查某进程占的所有端口；留空列出全部监听端口 | ra9fael | **processes**、**clipboard:write**、**elevated** | [0.1.1](https://github.com/ra9fael/winshun-port/releases/download/v0.1.1/ra9fael.port-0.1.1.wsplugin) |
| [二维码](https://github.com/ra9fael/winshun-qr) | `qr` `二维码` | 文字、链接或剪贴板内容生成二维码：Enter 复制图片，Ctrl+Enter 预览，Shift+Enter 存 PNG | ra9fael | **files:write**、**clipboard:read**、**clipboard:write**、**ui** | [0.2.4](https://github.com/ra9fael/winshun-qr/releases/download/v0.2.4/ra9fael.qr-0.2.4.wsplugin) |
| [批量重命名](https://github.com/ra9fael/winshun-rename) | `br` `pl` `rename` `批量重命名` | 批量重命名：按规则或文本方式预览并改名选中的项目；选中一个文件夹改的是这个文件夹本身。文件夹里的项目用“在此文件夹批量重命名”打开。单文件改名请用 Win顺 的 F2。 | ra9fael | **files:write**、**ui**、files:read | [0.5.5](https://github.com/ra9fael/winshun-rename/releases/download/v0.5.5/ra9fael.rename-0.5.5.wsplugin) |
| [命令执行](https://github.com/ra9fael/winshun-shell) | `>` `cmd` `pwsh` `bash` `msys` `wsl` | 在搜索框里执行 shell 命令：手动输入或直接执行剪贴板内容，支持 cmd、PowerShell、Git Bash、MSYS2、WSL 和自定义 shell；普通命令结果在列表里实时刷新，Ctrl+Enter 在终端里打开；可经 UAC 确认以管理员在终端窗口执行（仅 cmd 和 PowerShell，窗口跑完留存）。 | ra9fael | **processes**、**clipboard:read**、**clipboard:write**、notifications | [0.2.2](https://github.com/ra9fael/winshun-shell/releases/download/v0.2.2/ra9fael.shell-0.2.2.wsplugin) |
| [系统信息](https://github.com/ra9fael/winshun-sysinfo) | `sys` `系统信息` `监视窗` | 可调网格、字体、液态玻璃与动态波形的桌面资源监视窗 | ra9fael | **clipboard:write**、**ui** | [1.6.5](https://github.com/ra9fael/winshun-sysinfo/releases/download/1.6.5/ra9fael.sysinfo-1.6.5.wsplugin) |
| [tio 串口终端](https://github.com/ra9fael/winshun-tio) | `tio` `串口` `serial` | 用嵌入包的 tio 打开串口终端：搜索框里选端口、按 Enter 启动、再 Enter 停止，波特率有快捷项；数据位、校验、停止位、流控、远程共享与默认值在独立窗口里。独立窗口可确认开启双向远程串口共享，局域网客户端可读写串口。 | ra9fael | **processes**、**clipboard:write**、**ui**、**network:listen** | [0.2.2](https://github.com/ra9fael/winshun-tio/releases/download/v0.2.2/ra9fael.tio-0.2.2.wsplugin) |
| [任务栏音量](https://github.com/ra9fael/winshun-volume) | `vol` `音量` | Ctrl+滚轮悬停任务栏图标调单个应用音量，Ctrl+滚轮音量图标调总音量，Ctrl+左键切换静音；也支持 vol 关键字用键盘完成同样的事 | ra9fael | **ui** | [0.1.9](https://github.com/ra9fael/winshun-volume/releases/download/v0.1.9/ra9fael.volume-0.1.9.wsplugin) |
| [这是什么](https://github.com/ra9fael/winshun-whatis) | `whatis` `这是什么` `窗口是谁` | 指向一个窗口，找到创建它的进程、EXE 路径与 PID；可复制路径、定位文件和查看窗口信息 | ra9fael | **clipboard:write**、**ui**、winshun:open | [0.1.2](https://github.com/ra9fael/winshun-whatis/releases/download/v0.1.2/ra9fael.whatis-0.1.2.wsplugin) |
| [Wi-Fi](https://github.com/ra9fael/winshun-wifi) | `wifi` `无线` | 管理已保存与附近的 Wi-Fi：连接、断开、查看密码、生成扫码连接二维码、忘记网络与复制配置 | ra9fael | **files:write**、**clipboard:write**、**ui**、**elevated** | [0.2.2](https://github.com/ra9fael/winshun-wifi/releases/download/v0.2.2/ra9fael.wifi-0.2.2.wsplugin) |
| [笔记搜索](https://github.com/tabortao/winshun-note-search) | `bjss` `biji` `notes` | 输入 bjss / biji / notes + 关键词，同时搜思源笔记、Obsidian 和 Dinox，结果合并成一个列表，Enter 在对应软件里打开 | tabortao | **processes**、**ui**、**network**、files:read | [0.1.1](https://github.com/tabortao/winshun-note-search/releases/download/v0.1.1/tabortao.note-search-0.1.1.wsplugin) |
| [思源笔记搜索](https://github.com/tabortao/winshun-siyuan-search) | `siyuan` `思源` | 输入 siyuan / 思源 + 关键词搜思源笔记的块和文档，Enter 在思源里跳到那一块 | tabortao | **processes**、**ui**、**network**、files:read | [0.4.2](https://github.com/tabortao/winshun-siyuan-search/releases/download/v0.4.2/tabortao.siyuan-search-0.4.2.wsplugin) |
| [日历笔记](https://github.com/TerryTeng-TTG/winshun-calendarnotes) | `calendarnotes` `日历笔记` | 点击日期格记录或查找笔记，查看农历、节气与节假日，并可导入导出 JSON 备份。 | terryteng | **files:write**、**ui**、files:read | [1.0.0](https://github.com/TerryTeng-TTG/winshun-calendarnotes/releases/download/v1.0.0/terryteng.calendarnotes-1.0.0.wsplugin) |
| [快捷启动](https://github.com/TerryTeng-TTG/winshun-exerunner) | `run` | 把程序和它的启动参数存成启动项：输入 run 名称，回车就按这些参数启动（例如带 /K 参数的 cmd.exe） | terryteng | **processes**、**ui** | [1.0.0](https://github.com/TerryTeng-TTG/winshun-exerunner/releases/download/v1.0.0/terryteng.exerunner-1.0.0.wsplugin) |
| [Trilium 笔记助手](https://github.com/TerryTeng-TTG/winshun-triliumnotehelper) | `tn` `trilium` `tnew` `tn+` `tday` `tjournal` | 在 Win顺 中搜索 TriliumNext 笔记、在 Trilium 里打开、新建笔记、打开日记和往日记里追加记录。 | terryteng | **processes**、**network** | [1.0.1](https://github.com/TerryTeng-TTG/winshun-triliumnotehelper/releases/download/v1.0.1/terryteng.triliumnotehelper-1.0.1.wsplugin) |
| [鼠标穿透](https://github.com/w3c0929/winshun-clickthrough) | `ct` `穿透` `鼠标穿透` `点击穿透` `clickthrough` | 把窗口变成鼠标穿透：鼠标点过去落到下面的窗口，同时按设置变淡；再次触发或退出时恢复 | w3c0929 | **ui**、**elevated** | [1.8.3](https://github.com/w3c0929/winshun-clickthrough/releases/download/v1.8.3/w3c0929.clickthrough-1.8.3.wsplugin) |
| [截图步骤管理](https://github.com/Weiking2019/winshun-stepmgt) | `step` | 管理一组截图，编排教程步骤，导出 Word/PDF | weiking2019 | **files:write**、**clipboard:read**、**ui**、winshun:open、files:read、notifications | [0.4.4](https://github.com/Weiking2019/winshun-stepmgt/releases/download/v0.4.4/wei.stepmgt-0.4.4.wsplugin) |
| [压缩包搜索](https://github.com/LingCore/WinShun/tree/main/src/archive-plugin) | `zip` `压缩包` | 按文件名找压缩包里的文件：zip、7z、rar、tar.gz 等。直接在搜索框里输入名字就能搜到，或输入 zip 加空格只看压缩包里的。后台只读文件列表，不解压 | LingCore | winshun:search、files:read | [1.0.4](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.archive-v1.0.4/winshun.archive-1.0.4.wsplugin) |
| [浏览器书签](https://github.com/LingCore/WinShun/tree/main/src/bookmarks-plugin) | `bm` `sq` `bh` | bm 词：搜 Chrome、Edge、Firefox 的书签（含账户书签），支持拼音，Enter 打开；在设置里打开后，bh 词 搜浏览历史 | LingCore | files:read | [2.3.0](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.bookmarks-v2.3.0/winshun.bookmarks-2.3.0.wsplugin) |
| [休息提醒](https://github.com/LingCore/WinShun/tree/main/src/break-plugin) | `休息` `break` | 定时提醒休息：小休看看远处，大休起来走走，可以设成必须休完 | LingCore | **ui** | [1.1.7](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.break-v1.1.7/winshun.break-1.1.7.wsplugin) |
| [截图与录屏](https://github.com/LingCore/WinShun/tree/main/src/capture-plugin) | `cap` | 截图、标注、贴图、长截图、识别文字、录屏和演示白板 | LingCore | **files:write**、**processes**、**clipboard:read**、**clipboard:write**、**ui**、winshun:open、notifications、**elevated** | [1.1.87](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.capture-v1.1.87/winshun.capture-1.1.87.wsplugin) |
| [云备份](https://github.com/LingCore/WinShun/tree/main/src/cloudbackup-plugin) | `cloud` `云备份` | 把 Win顺 的设置备份自动传到 WebDAV（坚果云、NAS 等）或 GitHub 私有仓库，几台电脑的收藏和设置也能通过它保持同步；输入 cloud 查看云端的备份，选内容恢复、存到本机或删除 | LingCore | **files:write**、**network**、notifications、**winshun:backup** | [1.3.1](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.cloudbackup-v1.3.1/winshun.cloudbackup-1.3.1.wsplugin) |
| [开发工具](https://github.com/LingCore/WinShun/tree/main/src/devtools-plugin) | `json` | 给开发的小工具，先有 JSON：格式化、压缩、转义，树形查看，搜索键名和值。日志里夹着的、转义过的、一行一段的 JSON 都能认出来。搜索框输入 json 加空格看剪贴板里的 JSON，也可以直接把 JSON 粘贴进搜索框；.json 文件右键「用 JSON 工具查看」。 | LingCore | **clipboard:read**、**clipboard:write**、**ui**、files:read | [1.0.27](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.devtools-v1.0.27/winshun.devtools-1.0.27.wsplugin) |
| [缩写展开](https://github.com/LingCore/WinShun/tree/main/src/expander-plugin) | `缩写` `expander` | 在任何地方打出缩写，再按空格或标点，就换成设好的文字：cmd 变成 command，;addr 变成你的地址。紧接着按退格可以撤回。管理员身份运行的窗口里用不了 | LingCore | **ui** | [1.1.0](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.expander-v1.1.0/winshun.expander-1.1.0.wsplugin) |
| [资源管理器标签页](https://github.com/LingCore/WinShun/tree/main/src/explorer-tabs-plugin) | `标签页` `tabs` | 新开的文件夹窗口并到已经开着的资源管理器里，成为一个标签页。需要 Windows 11 22H2 或更新 | LingCore | **ui**、**elevated** | [1.3.1](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.explorer-tabs-v1.3.1/winshun.explorer-tabs-1.3.1.wsplugin) |
| [鼠标手势](https://github.com/LingCore/WinShun/tree/main/src/gestures-plugin) | `手势` `划词` `gestures` | 按住右键、中键或侧键画一下，或配合另一个鼠标键做组合手势：后退、关窗口、切标签页；选中文字后弹出工具条、画一下或按快捷键：复制、搜索、翻译、生成二维码；画个圈、推到屏幕角落、在屏幕边上来回蹭、贴着屏幕边滚滚轮、按住手势键滚滚轮，都能设成按键、打开程序、输入文字或关机重启。可以只在某个程序里、某个角落里生效。要在管理员身份运行的窗口里用，让 Win顺 也以管理员身份运行 | LingCore | **processes**、**clipboard:write**、**ui**、winshun:open、**elevated**、**system:power**、**selection:read** | [2.11.1](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.gestures-v2.11.1/winshun.gestures-2.11.1.wsplugin) |
| [快捷跳转](https://github.com/LingCore/WinShun/tree/main/plugins/winshun.go)<br>（随 Win顺 自带） | `code` `np` `dl` `desk` `pdf` `img` `go` | 零代码示例：code 用 VS Code 打开、dl 下载文件夹、pdf 找 PDF、go 常用位置 | LingCore | **processes** | [1.2.0](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.go-v1.2.0/winshun.go-1.2.0.wsplugin) |
| [结束进程](https://github.com/LingCore/WinShun/tree/main/src/kill-plugin)<br>（随 Win顺 自带） | `kill` `jc` | kill 进程名或 PID：列出进程，Enter 结束，Ctrl+Enter 连同子进程 | LingCore | **ui**、**elevated** | [2.0.0](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.kill-v2.0.0/winshun.kill-2.0.0.wsplugin) |
| [本地模型](https://github.com/LingCore/WinShun/tree/main/src/localmodel-plugin) | `llm` `本地模型` | 离线的 AI 模型，内容不出本机。下好模型后：翻译、截图翻译、AI 词典选“本地模型”就离线用（翻译没填密钥时自动用它）；按意思找也能用；选 Qwen 就能在浏览器里聊天；别的软件可以连它的接口（OpenAI 兼容）。也能用自己的 .gguf 模型；有显卡就用显卡，不用时自动释放内存 | LingCore | **processes**、**network**、files:read、**network:listen** | [1.2.5](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.localmodel-v1.2.5/winshun.localmodel-1.2.5.wsplugin) |
| [局域网传输](https://github.com/LingCore/WinShun/tree/main/src/localsend-plugin) | `传` `ls` | 兼容 LocalSend，手机电脑互传文件 | LingCore | **files:write**、**clipboard:read**、**network**、notifications、**network:listen** | [1.0.13](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.localsend-v1.0.13/winshun.localsend-1.0.13.wsplugin) |
| [模型预览](https://github.com/LingCore/WinShun/tree/main/src/modelview-plugin) | `模型` `fbx` `obj` `model` | 打开 FBX、OBJ 模型看看：左键旋转、右键平移、滚轮缩放，多个模型各开一个标签页。右键模型文件选「预览模型」；想双击直接打开，在窗口右上角打开开关就行。 | LingCore | **ui**、files:read | [1.1.1](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.models-v1.1.1/winshun.models-1.1.1.wsplugin) |
| [图片文字搜索](https://github.com/LingCore/WinShun/tree/main/src/ocr-search-plugin) | `ocr` | 离线搜索图片、扫描与混排 PDF、Word / PPT / Excel 内嵌图片中的文字。选择目录，后台增量识别，预览高亮命中位置。建好索引后直接在搜索框输入图片里的文字即可搜到。 | LingCore | **processes**、**clipboard:write**、**ui**、files:read | [1.0.51](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.ocr-search-v1.0.51/winshun.ocr-search-1.0.51.wsplugin) |
| [按意思找](https://github.com/LingCore/WinShun/tree/main/src/semantic-plugin) | `?` `？` | ? 一句话：按文档讲的是什么来找，不用记得原词。用你选的模型（“本地模型”插件或 Ollama，都在本机、不上传；或云服务的密钥） | LingCore | **network**、**winshun:content** | [1.3.4](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.semantic-v1.3.4/winshun.semantic-1.3.4.wsplugin) |
| [剪贴板同步](https://github.com/LingCore/WinShun/tree/main/src/sync-plugin) | `同步` `sync` | 在自己的几台 Windows 电脑和 Mac（Mac顺）之间同步剪贴板：文字、图片、文件，端到端加密，不用账号 | LingCore | **files:write**、**clipboard:read**、**clipboard:write**、**network**、notifications、**network:listen** | [1.0.4](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.sync-v1.0.4/winshun.sync-1.0.4.wsplugin) |
| [窗口置顶](https://github.com/LingCore/WinShun/tree/main/src/topmost-plugin) | `置顶` `top` | 按一下快捷键，当前窗口就一直显示在其他窗口上面，再按一下取消；也可以在搜索框里输入“置顶”挑一个窗口。Win顺 以管理员身份运行时，管理员窗口也能置顶 | LingCore | **ui**、**elevated** | [1.2.2](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.topmost-v1.2.2/winshun.topmost-1.2.2.wsplugin) |
| [翻译](https://github.com/LingCore/WinShun/tree/main/src/translate-plugin) | `tr` `fy` `dict` `词典` `aidict` `dictai` `AI释义` `dictol` `在线词典` | tr 翻译、dict 离线英语、中文和日语词典及在线英语查词、aidict AI 释义。支持智谱 GLM、硅基流动、本地模型，以及 DeepL、微软翻译和 OpenAI 兼容服务 | LingCore | **network** | [2.11.0](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.translate-v2.11.0/winshun.translate-2.11.0.wsplugin) |
| [网页搜索](https://github.com/LingCore/WinShun/tree/main/src/web-plugin) | — | 用关键词打开网站或搜索网页，可自定义网站、图标和搜索建议；不运行额外进程 | LingCore | 无 | [2.0.2](https://github.com/LingCore/WinShun-plugins/releases/download/winshun.web-v2.0.2/winshun.web-2.0.2.wsplugin) |
| [劳务报酬计算器](https://github.com/Xhelyz/winshun-labor-tax) | `劳务` `lw` | 劳务报酬个税预扣预缴：税前算税后，税后反推税前 | Xhelyz | 无 | [1.0.0](https://github.com/Xhelyz/winshun-labor-tax/releases/download/v1.0.0/xhelyz.labor-tax-1.0.0.wsplugin) |
<!-- plugins:end -->

点名称看插件的源码。权限加粗的几项（联网、起子进程、写文件、开窗口、读文档文字、剪贴板、以管理员身份运行）值得多看一眼插件 README 里的说明。

## 随 Win顺 自带

表里标了“随 Win顺 自带”的 `winshun.go`、`winshun.kill`，Win顺 安装时就带着，源码在主仓库的 [plugins/](https://github.com/LingCore/WinShun/tree/main/plugins) 里。另外两个是 C++ 写的程序，也和 Win顺 一起装好，不在表里：

- [winshun.tools](https://github.com/LingCore/WinShun/tree/main/plugins/winshun.tools)：计算器、单位换算、颜色、时间戳、UUID、Base64、哈希。
- [winshun.switches](https://github.com/LingCore/WinShun/tree/main/src/switches-plugin)：系统开关，可在插件设置中启用或停用。

## 官方可选插件

Win顺 0.17.0 起，截图与录屏（`winshun.capture`）、局域网传输（`winshun.localsend`）、按意思找（`winshun.semantic`）、休息提醒（`winshun.break`）、翻译（`winshun.translate`）、浏览器书签（`winshun.bookmarks`）从插件库按需安装，最低要求 Win顺 **0.17.0**，标准、便携和完整离线安装包均不包含它们。源码位于主仓库的 `src/<名字>-plugin/`，包由本仓库分发，下载见上表。

升级时，原来开启的这些功能会尝试从插件库恢复，保留原有设置。暂时无法下载时，在设置 → 插件 → 已安装中重试恢复，或从本地 `.wsplugin` 包安装后启用。插件包需要修改时会发布新版本，保留旧附件。

## 安全

- 插件平时以你自己的普通权限运行，不是管理员。例外只有一种：插件声明了 `elevated`、你也确认过，而 Win顺 本身正以管理员身份运行，这时插件跟着以管理员身份运行；Win顺 不是管理员时它照样是普通权限，不会为插件弹 UAC。`elevated` 只给自带 exe 的官方插件（目前是资源管理器标签页），社区插件用不了。Win顺 能强制的权限（起子进程、剪贴板等）会强制；`network` 和 `files:read` 它拦不住，只能告诉你。
- "收录"的意思是：插件第一次收录时，维护者读过那个版本的代码；之后的新版本由机器检查（包没被换掉、`plugin.json` 合规、权限有没有变多），多要权限或者运行方式变了的新版本，维护者再看一遍才收录。它不是担保。只装你信得过的，装之前看一眼权限。
- 发现有问题的插件，请开 Issue。
- `index` 这个 Release 里除了 `index.json`，还有 `index.json.sig`，是维护者给列表盖的数字签名（公钥在 [keys/](keys/)）。Win顺 靠它确认列表没被中途换掉，通过的才会在后台自动更新已装的插件；没有签名或对不上，只提示有新版本，不会自动装。你不用管它。

## 想写一个插件

看 [CONTRIBUTING.md](CONTRIBUTING.md)：插件放在你自己的仓库里，打个标签发布，再来这里加一个条目。插件格式见 Win顺 的 [docs/plugins.md](https://github.com/LingCore/WinShun/blob/main/docs/plugins.md)。没有主意的话，可以开一个"想要一个插件"的 Issue。

以前直接提交到这里的插件在 [legacy/](legacy) 里，还在这里打包发布。

## 本仓库的许可证

仓库里的脚本和文档（`tools/`、`.github/`、`schema/`、`template/` 等）用 MIT。每个插件的许可证以它自己的 `license` 字段为准（`legacy/` 里的老插件也一样）。

---

## English

This is the index of official and community plugins for [Win顺 / WinShun](https://github.com/LingCore/WinShun), a Windows search launcher. Community plugins live in their authors' own GitHub repositories and are published there as `<id>-<version>.wsplugin` release assets. Official plugins have their source in the WinShun repository and their packages here. This repository keeps one entry per plugin, `plugins/<id>.json`, with the package's address and SHA-256. CI builds `index.json` from the entries and attaches it to the `index` release, which WinShun's in-app plugin library reads. In Settings → Plugins → Library, choose **Install and enable** and review the requested permissions; declining keeps the plugin installed and disabled. Downloads are checked for size and SHA-256 before installation, and updates preserve the enabled state. You can also download a package from the table and use Settings → Plugins → Install from archive, then enable it.

Since WinShun 0.17.0, screenshots and recording (`winshun.capture`), LAN transfer (`winshun.localsend`), semantic search (`winshun.semantic`), break reminders (`winshun.break`), translation (`winshun.translate`) and browser bookmarks (`winshun.bookmarks`) are optional downloads requiring **WinShun 0.17.0 or later**. They are separate from the standard, portable and offline packages. Previously enabled features are recovered from the library during upgrade while keeping their settings. If downloading fails, retry recovery in Settings → Plugins → Installed, or install a local `.wsplugin` and enable it. Package changes are published as new versions; existing assets are retained.

Plugins run with your own normal (non-admin) rights. The one exception: a plugin that declares `elevated`, once you have confirmed it, runs as administrator while WinShun itself runs as administrator; otherwise it runs with normal rights and never asks for UAC. Only official plugins that bring their own exe can use `elevated` (currently Explorer tabs), never community plugins. "Listed" means a maintainer read the code of the first listed version. Later versions are checked automatically (the package is unchanged, the manifest is valid), and a version that asks for more permissions or changes how it runs is reviewed again before it is listed. It is not a guarantee, so read the permissions first.

To submit a plugin, see [CONTRIBUTING.md](CONTRIBUTING.md) (in Chinese): put the plugin in your own repository, copy [template/release.yml](template/release.yml), push a `v<version>` tag, then open a PR that adds `plugins/<id>.json` (made by `python tools/entry.py <package URL>`, or copied from the release run's summary). The plugin format is in the [plugin docs](https://github.com/LingCore/WinShun/blob/main/docs/plugins.md). Plugins submitted earlier as folders live in `legacy/` and are still packed and released here. `winshun.go` and `winshun.kill` ship with WinShun, as do the C++ utility plugin `winshun.tools` and system-switch plugin `winshun.switches`.

## WinShun 0.18.0

网页搜索 2.0.0 和图片文字搜索 1.0.0 从插件库安装，最低要求 WinShun 0.18.0。网页搜索 2.x 由宿主提供网站管理，保留旧网站配置。截图插件 1.0.2 也需要 WinShun 0.18.0。休息提醒 1.0.1 增加一直暂停到手动恢复，翻译 2.1.0 增加 AI 词典、微软 Translator 和更多模型服务预设，并取消过期查询。

Web search 2.0.0 and image text search 1.0.0 are optional downloads requiring WinShun 0.18.0. Web search keeps existing sites and uses the host's site manager. Capture 1.0.2 also requires WinShun 0.18.0. Break reminder 1.0.1 supports pausing until resumed. Translation 2.1.0 adds an AI dictionary, Microsoft Translator and model-service presets, and cancels superseded queries.

图片文字搜索和社区 OCR Studio 默认都使用 `ocr`。同时安装时，在 Win顺 插件卡片更改其中一个关键字，例如 `imgocr`，卡片会显示占用提示。

Image text search and the community OCR Studio both default to `ocr`. When installing both, change one keyword in its WinShun plugin card, for example to `imgocr`. The card shows keyword conflicts.

## WinShun 0.19.0

截图 1.1.0 增加演示和白板（直接在桌面上画、激光笔、W 白板、K 黑板），贴图、保存和贴图窗口的按键可以在截图设置的“按键”页自己改；最低要求仍是 WinShun 0.18.0，用 `cap 白板` 这类搜索找到演示需要 0.19.0。图片文字搜索 1.0.3 只改了图标，最低要求 WinShun 0.19.0；还在用 0.18.0 的话，已经装好的 1.0.2 照常能用。新插件资源管理器标签页 1.0.0 把新开的文件夹窗口并成已开着的资源管理器里的标签页，最低要求 WinShun 0.19.0；它要 `ui` 和 `elevated` 两项权限，安装时确认，`elevated` 还要在插件卡片上点一次“确认”。

Capture 1.1.0 adds a presenter and whiteboard (draw on the live desktop, laser pointer, W / K white and black boards), and the pin, save and pin-window keys can be changed on the capture settings' Keys page; it still requires WinShun 0.18.0, and finding the presenter with searches such as `cap whiteboard` needs 0.19.0. Image text search 1.0.3 only changes icons and requires WinShun 0.19.0; on 0.18.0 an installed 1.0.2 keeps working. The new Explorer tabs 1.0.0 turns new folder windows into tabs of the File Explorer window already open and requires WinShun 0.19.0; it asks for `ui` and `elevated`, both confirmed when installing, and `elevated` needs one Confirm on the plugin card.
