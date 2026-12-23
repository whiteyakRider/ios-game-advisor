# 功能二：主动推荐

触发：用户要求推荐游戏，或新对话开始执行推荐。

## 流程

1. **过滤**：按 `references/exclusion-rules.md` 建立排除集合，读三份列表（`list-excluded.md`、`list-recommended.md`、`list-collection.md` 仅作基准不作来源），并对候选执行 `scripts/lists.py check` 去重。自动排除本对话已推荐过的游戏与已排除列表中的游戏；用户明确不感兴趣/已收藏/已玩过的同样排除。
2. **候选**：读取 `references/list-collection.md` 提炼用户在各分类下的偏好与画面/品质基准，从六类中挑选未命中排除集合的候选游戏，覆盖或侧重用户偏好分类。
3. **核验**：确认候选为 iOS 美区 App Store 英文名、买断制、支持离线（不确定项标注 ⚠️）；核对价格与 HowLongToBeat 通关时间。
4. **按类说明**：读取 `references/categories.md`，**严格使用对应分类的独立评价标准**撰写推荐理由；禁止跨分类套用标准。
5. **输出**：按 `references/output-format.md` 逐款输出游戏名、分类、【无剧透】简介与玩法、平均通关时间三档与游玩节奏、推荐理由（不评分）；不确定项加注 ⚠️。
6. **登记**：按 `references/exclusion-rules.md` 将本轮推荐的游戏名记入会话内「已推荐」，供后续轮次自动排除。

## 维护提示

新增或调整候选池时，不要直接改本文件；列表变更统一落到 `references/list-*.md`。
