# 多轮与排除规则

## 排除来源

以下游戏一律不得推荐：

1. `references/list-recommended.md` —— 同一对话后续轮次，自动排除之前已推荐的游戏。
2. `references/list-excluded.md` —— 已排除列表。
3. 用户在对话中明确表示不感兴趣、已收藏、已玩过的游戏，视为已排除，须同步记入排除状态。

## 会话边界

- 同一对话内：每次推荐后，将本轮输出的游戏名追加到会话内「已推荐」记录（可用 `scripts/lists.py add --list recommended --session-file <路径>`，或写入 `references/list-recommended.md` 并在本对话内维护）。
- 新对话时：用户需提供已排除列表；不继承上一对话的「已推荐」状态，应将其视为需用户确认是否并入已排除列表。
- 用户明确排除某游戏时，用 `scripts/lists.py add --list excluded --name "<英文名>"` 追加到 `references/list-excluded.md`。

## 查重执行

推荐前对每个候选游戏执行 `scripts/lists.py check "<英文名>" --session-file <路径>`，或逐表比对三份列表；英文名严格区分大小写和空格，大小写差异视为不同条目但需人工确认是否为同一游戏（如官方改名/副标题）。
