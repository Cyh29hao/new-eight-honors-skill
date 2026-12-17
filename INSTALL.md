# 开始用新八荣八耻

把 [README 上那一行](README.md#把这一行发给你的助手)发给助手。Dot 就在发指令的这次对话里试；Codex 等装好，再在同一项目开个新会话。接下来照常交代任务。

从 README 来的 Agent：按当前宿主分流。**Dot 默认只启用当前对话，不安装、不读写长期设置；Codex 默认装进当前项目，新装选 B，已有选择原样保留。** 用户说要改时，再给对应选项。没有要求就不要问语气、模板、额度或其他设置。

> 以后做完一件工作，你想看我怎么用这八条吗？
>
> - **A** 不附八条，正常汇报就行。
> - **B** 只有能折叠时才附在文末；不支持折叠就只给正文（新装 Codex 默认）。
> - **C** 放文末，逐条讲清本次的做法。
>
> 以后直接说「改成 A / B / C」即可。不影响开工、进度和结果的正常汇报。

## Dot / 个人助理

**默认到这里就可以开始工作：**采用 [个人助手短版](references/personal-agent.md)，只在当前对话，不安装、不要求打开任何设置，也不附八条。用户没有明确要求跨会话启用时，不做下面的步骤。

只有用户明确要求长期保存时：

1. 看当前助手能不能保存长期指令。已有规则先读，只有临时试用不必改设置。读当前的设置时遵循宿主要求；需要用户确认时，给出将保存的准确文本，按宿主流程确认。不要为了安装额外授权邮箱、浏览器、发送、自动跟进或任何别的权限。
2. 以 [个人助手短版](references/personal-agent.md) 为底稿，在本人长期指令中只合并一段名为「新八荣八耻」的约定。重装只替换这段；以前自己积累的规则和无关设置留着。已有一段但名字不同，要先找同义和冲突，不盲目追加。若长期指令不能自行打开仓库文件，把必要之处直接并入生效文本，不只存一个 URL。这里的 A / B / C 不是平台通用的设置名。
3. 能写则按确认范围写；能读回就读回。告诉用户规则具体在哪生效。没有持久化能力，给他按语言和选项填好的短文，说明只能本次采用或需要他手动保存。若不方便复制，可按普通对话先执行这些工作习惯，但不要称作已安装。宿主如果不支持折叠，不发八条简记，也不发原样的 HTML 标记；用户明确要看时再展开。

## Codex / 项目助手

1. 确认当前项目，并读它已有的 `AGENTS.md` 和本 skill 的选择。用户没要求全局安装，不改全局。若手头只有 GitHub 链接，从 `Cyh29hao/new-eight-honors-skill` 克隆到**目标项目之外**的单独目录，核对来源和当前提交，先读这份说明和 `scripts/install.py`。如果拿到的是完整本地评审版，直接用该版本，不换回线上版。没法读取或运行已核对的安装源，就交代限制并走短版，不报已安装。
2. 用户选 A 对应 `--report-mode concise`，B 对应 `--report-mode folded`，C 对应 `--report-mode full`。旧安装若选了 `milestones`（仅阶段和交付附八条），继续保留，直到用户想改。
3. 从安装源目录先预览。下例采用**新装 Codex 的默认 B**，把示例路径换成已有项目；普通更新不传 `--report-mode`，只改汇报方式时才传新值。预览范围符合用户请求后执行同一命令，去掉 `--dry-run`。无需给新用户新设额度或语气；已有偏好照用。已有代码或规则发生冲突时先说明，别覆盖。

```sh
python -B scripts/install.py --source "." --project "/path/to/project" --report-mode folded --dry-run
```

4. 安装器会备份项目原规则、保留专属区块之外的文字。读回实际配置和规则位置；区分「文件已写」和「新会话已读取」。下一次打开同一项目，直接交代一件活即可；项目规则确实加载，就不需要重复贴。想明确调用完整 skill 时，在新会话用 `$eight-honors`。以后只改汇报方式，重新用对应参数即可；不带选择的普通升级沿用已存偏好。

## 读不到文件，或第一次没起效？

- **助手读不到仓库或桌面目录**：把 [个人助手短版](references/personal-agent.md) 的正文复制给它先用。在只能聊天的地方，这不等于长期安装。
- **写入了，下次却像没装**：核对下次是否还在同一个 Dot 或同一个项目，以及实际读到了哪条规则。别先重装或清空已有指令。
- **读到了，却没采用你的做法**：问它用了哪一份旧作、为什么适合这次；没读到，就把一个可读的成品或偏好入口留在实际会加载的位置。
- **说记下了，但下次没有**：请它指出实际写入的位置和适用范围；写不到就说明，别假定换宿主也能带上。

[安装器高级用法、更新和卸载](docs/installation.md) · [核心规则](SKILL.md)

## For English-speaking agents

**Dot defaults to this conversation only:** read the [short rules](references/personal-agent.md#english-fallback) and continue with the task. Nothing is installed or saved, and there’s no eight-point appendix. Only write standing instructions when the person specifically asks to make it permanent, following the host’s confirmation process.

**Codex defaults to an installation in the current project**, with a folded appendix when the host can fold it, otherwise normal reporting with no appendix. Preserve any existing choice. Read the source, preview the change, then read back the actual setting. If you can't install it, give the person a short version they can use in the conversation and say what didn't get installed.

If the person wants to change report style, explain the three choices: **A** no appendix; **B** folded at the end, otherwise omit it; **C** detailed at the end. No option is permission to change unrelated settings.
