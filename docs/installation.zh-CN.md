# 安装、规则合并、更新与卸载

新用户先走 [给 agent 的一行安装入口](../INSTALL.zh-CN.md)。下文保留 Codex 命令、旧选择与进阶用法。

仓库已更名为 `new-eight-honors-skill`，展示名为“新八荣八耻”。为兼容现有项目，调用名 `$eight-honors`、安装目录、规则标记和安装所有权格式保持不变。已用旧版安装实际验证升级，块外规则保留。

## 先预览，再安装

这份指南适用于**已配置好的项目型 agent**，不是账号、联网或桌面软件安装指南。仅想试一件事，可以走[不用安装的粘贴路线](../INSTALL.zh-CN.md#读不到文件或第一次没起效)。

先选一个已经存在的项目根目录，不选只存放资料的子文件夹。在本仓库的已审查 checkout 根目录打开终端，查看 [`scripts/install.py`](../scripts/install.py)，再把下方的示例路径换成目标项目：

```sh
python -B scripts/install.py --source "." --project "/path/to/test-project" --dry-run
```

预览只列要操作的项目、skill 目录、规则位置和明确选择的偏好，不提供逐行 diff。此时不写入；范围与偏好确认后，用完全相同的参数去掉 `--dry-run`：

```sh
python -B scripts/install.py --source "." --project "/path/to/test-project"
```

这两条命令不改已经选好的偏好。新装采用默认值。只有明确要改某项，才在预览和执行两条命令中加同一个参数，例如 `--quota-mode api`。Python 3.9+，无需额外库；本地来源不下载代码。只有 `python3` 的环境就替换命令名。

## 先选习惯，再装规则

agent 代装按 [新安装入口](../INSTALL.zh-CN.md) 核对项目范围；新装 Codex 默认文末折叠，用户想改时才询问汇报样式。以前选的额度和语气继续沿用。手工向导用`--configure`，脚本化安装用下面的参数。去掉`--configure`且未传偏好时，新安装采用作者默认，已有安装保留原选择。

| 参数 | 选项与默认 |
| --- | --- |
| `--quota-mode` | `auto`（默认）、`subscription`、`api`、`off` |
| `--report-mode` | `full`（文末完整八条，兼容旧选择）、`milestones`（旧选择：阶段/最终八条）、`concise`（不附八条）、`folded`（新装默认，文末折叠；不支持就不附） |
| `--tone` | `direct`（默认：直接有主见）、`neutral`（中性平实）；都少免责、主动给建议 |
| `--five-hour-closeout-percent` | 五小时等效余量预留线，默认30；按min(五小时%, 周%×6)判断，用户选10时传10 |

例如已克隆后在项目安装API、轻量汇报模式：

```sh
python path/to/new-eight-honors-skill/scripts/install.py --source path/to/new-eight-honors-skill --project path/to/project --quota-mode api --report-mode folded --tone direct
```

实际选项写在项目 `AGENTS.md` 的管理块中，优先于通用默认；英文版用 `five_hour_closeout_percent` 记录预留线，安装器也能识别旧中文标题。让 agent 带对应参数更新，普通升级保留选择，显式参数只覆盖对应项。若手工改了可见的参数值，请先不带偏好参数重跑安装器，让它同步旁边的规则文字，再开新会话；不要让新值和旧说明同时生效。安装后读回选择，验证规则确实写进了正确的项目；不把一次试跑当成长期习惯已生效。

它会完成：

1. 从审查过的本地来源读取，只将需要的中英文运行文件安装到项目 `.agents/skills/eight-honors`，不会把宣传图片和测试装进去。
2. 已有 `AGENTS.md` 要修改时，先备份原始字节到项目 `.eight-honors-backups/` 下的独立时间目录。该目录在 Windows 隐藏，且内部有 Git 忽略规则。
3. 在 `AGENTS.md` 添加或替换 `EIGHT-HONORS:START/END` 标记块，保留块外内容、UTF-8 BOM 与原有换行方式。
4. 读回规则、运行文件与偏好，输出实际位置、所选习惯及备份路径。

在同一个项目开新会话，照常交代任务。项目规则正常加载就不需要反复调用；想显式使用完整规则时可以用 `$eight-honors`，也可以请 agent 说明它实际读到了什么。文件写入与客户端实际加载是两个检查。

## 预览、指定项目与 Claude Code

在同一条命令最后追加参数即可：

- `--dry-run`：预览变化，零文件写入，不创建目录、锁或备份。
- `--project "C:/Projects/my-project"`：选择另一个已存在的项目。
- `--agent claude`：使用项目 `.claude/skills/eight-honors` 和 `CLAUDE.md`。

Claude Code 中调用 `/eight-honors`。安装器的路径和文件合并行为有测试；实际 Claude 会话加载未实机验收。额度工具仍针对 Codex。

没有本地写文件能力时，请使用[不安装的粘贴路线](../INSTALL.zh-CN.md#读不到文件或第一次没起效)，不要把一段对话当成安装成功。

## 保护已有内容的方式

重复安装相同版本不会追加第二份规则。由安装器管理、且没有手工修改的旧版本可以更新；已修改的 skill 文件、未知额外文件会被保留并使安装停止。两个额度模块正常产生的 CPython 缓存被识别为可再生文件，不会妨碍重复安装或更新。

规则标记损坏、出现多份标记、目标为符号链接/Windows junction，或存在会覆盖 `AGENTS.md` 的同层 `AGENTS.override.md` 时，安装器明确停止。它不会擅自改写覆盖规则。

脚本只能识别自己的标记块。如果已经手工写过未标记的八条，请先让 agent 阅读并合并重复含义，不要机械追加。备份含原始私人内容，应按项目资料保护，不要上传。

写入使用锁、临时文件和替换；捕获到写入或核对失败时恢复先前规则和 skill。突然断电等仍可能留下锁或恢复目录，先检查是否存在运行实例和已输出的恢复路径，不要删除另一实例的锁。

## 只安装 skill，不改项目规则

仍可手动克隆：

```sh
git clone https://github.com/Cyh29hao/new-eight-honors-skill .agents/skills/eight-honors
```

这种方式只安装目录，需另行合并 [AGENTS.fragment.md](../references/AGENTS.fragment.md)。手动克隆没有安装器的所有权清单，命令安装器不会直接覆盖它；保留旧目录、核对修改后再选择迁移方式。

## 全局偏好

命令安装器只改所选项目。全局使用时，Codex 用户级 skill 目录是 `~/.agents/skills`；全局规则在 `$CODEX_HOME/AGENTS.md`，未设置时是 `~/.codex/AGENTS.md`。先备份，再手动或由 agent 合并规则，避免项目与全局重复。

Codex 默认发现 `AGENTS.md`；同层 `AGENTS.override.md` 优先，项目层级也影响结果。规则默认合并体积有上限。安装器只知道本项目合并后文件的字节数；超过 Codex 默认 32 KiB 会提示，实际仍看项目说明的合并范围和 `project_doc_max_bytes`。没有提示也不等于已全部加载。详见 [官方说明](https://learn.chatgpt.com/docs/agent-configuration/agents-md)。

## 更新与卸载

新版可以从前两种由安装器管理的旧版布局升级，保留已有选项的确切值。旧安装器不会识别新版的额外参考文件，不能直接用它降级；需要回退时，先确认目标项目与对应私有备份，再恢复那次备份里的规则和 skill。不要靠删除参考文件绕过检查。

自己写的项目约定放在安装器标记块外。升级保留块外原文和支持的项目选项；手工写进块内的其它文字只留在备份，不作为新版生效内容保留。

命令安装的版本：重复运行安装命令即可核对并更新；手工修改会使它停止，不会覆盖。Git 克隆的版本：检查 `git status` 后使用 `git pull --ff-only`，规则片段需另行比较合并。

**撤回时保留装了以后自己写的内容。** 先核对项目绝对路径、该宿主实际的 skill 目录与规则文件。确认文件仍属该安装、没有手工内容混入，并私下备份当前规则与 skill，再移走本 skill 目录、移除 `EIGHT-HONORS:START/END` 之间的管理块，保留其他规则与项目资料。发现已有自定义改动、未知文件或没有足够权限时，不自动删除，先指出要保留什么。不要用旧备份替换整份规则去撤回，否则可能抹掉安装后新增的项目要求。最后读回规则，并在同一项目的新会话确认不再加载它；用户级另装的一份不在这次撤回范围内。



> 历史上曾提供“下载后立即执行”的一行命令。它不是预览，且会随远端分支变化，已从当前输出与历史说明中移除；现在只推荐上面的已审查本地来源。

安装器使用英文规则片段，运行入口是英文 `SKILL.md`。可以读[中文版规则片段](../references/AGENTS.fragment.zh-CN.md)和[中文版 skill](../SKILL.zh-CN.md)；Codex 不会自动合并或同时读取中文版。

[English](installation.md)
