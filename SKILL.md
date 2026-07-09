---
name: structured-learning
description: >
  结构化学习引擎 — 可替换知识点的学习 Harness。
  核心理念：先建树（框架），再添叶（细节）。高度约束（用户水平+2层级）+ 宽度约束（3-5篇同源材料）。
  自动化 Hook：每日晨间提醒 + 知识点提及自动路径回顾。层级突破强制输出 + 评分。
  学习仪表盘：知识点相关性距离地图。
  触发词：结构化学习、帮我系统学习、三天学习、知识树、学习方案、怎么学、开始学习。
triggers:
  - learning: 结构化学习/帮我系统学习/三天学习/知识树/学习方案/怎么学/开始学习/学习进度/学习仪表盘
category: learning
---

# 结构化学习引擎 (Structured Learning Harness)

> **核心理念**：先建树，再添叶。大佬脑子里最值钱的不是某个细节，而是那棵知识树。
> **Harness 定位**：流程固定，知识点可替换。把人约束在通道里，高效学到精通。

---

## ⚙️ 引擎架构

```
┌─────────────────────────────────────────────────┐
│              结构化学习引擎                       │
│                                                 │
│  ① 选题 → ② 定级 → ③ 取料 → ④ 学习 → ⑤ 突破   │
│       ↑                         ↓               │
│       └──── ⑦ 仪表盘 ←─────────┘               │
│                    ↓                            │
│              ⑥ 归档（输出仓库 + 知识图谱）        │
│                                                 │
│  🔔 Hook A: 每日晨间提醒                         │
│  🔔 Hook B: 知识点提及自动路径回顾               │
│  🔔 Hook C: 跨主题知识激活（kg.py 知识图谱）    │
└─────────────────────────────────────────────────┘
```

---

## ⓪ 引擎启动：选题（Topic Selection）

### 目标：把泛方向压缩为可学习的知识点

当用户说「我想学 XXX」时，**不要直接开始**。先做三轮压缩：

```
用户：「我想学 AI 搜索」
  ↓ 第一轮：缩小范围
Mita：「AI 搜索包含检索、RAG、GEO、多模态搜索等子方向，
      你想聚焦哪个？」
  ↓ 第二轮：压缩到具体知识点
Mita：「GEO 还包含内容策略、技术优化、平台差异等，
      你最想先搞懂什么？」
  ↓ 第三轮：确认颗粒度
Mita：「所以你想学的是『GEO 中不同 AI 搜索引擎的检索机制差异』，
      这个颗粒度可以吗？」
```

**选题通过标准**：
- ✅ 可以在 3-5 篇核心材料内覆盖
- ✅ 可以按难度分 3-5 个层级
- ✅ 有明确的应用场景
- ❌ 太宽（如"学 AI"）→ 继续压缩
- ❌ 太窄（如"Google 的 chunk_size 默认值"）→ 可以但提醒用户这是微观知识点，不适合 harness

**选题确认后**：创建 `~/.hermes/learning/{topic_slug}/state.json`

---

## ① 定级（Level Assessment）

### 目标：测出用户当前水平，学习材料定在 +2 层级

**执行流程**：

1. 出 3-5 道诊断题，覆盖该知识点从基础到进阶
2. 每道题不只看对错，看用户能否解释**为什么**
3. 根据回答打出 Level 1-5

```
Level 1 — 完全小白：不知道基本概念
Level 2 — 听说过：知道术语但无法解释
Level 3 — 能解释：能讲清楚基本概念但不知道深层原理
Level 4 — 能关联：能把概念和其他领域联系起来
Level 5 — 能创造：能自己设计/优化/批判该领域的方案
```

**定级后**：
- 记录 `current_level: N` 到 state.json
- 学习材料难度 = `N + 2`（当前水平 2 → 学 Level 4 的材料）
- 解释：「你目前 Level X，我会用 Level X+2 的材料带你——有挑战但能跟上」

---

## ② 取料（Material Curation）

### 宽度约束：3-5 篇，同源同体系

**原则**：
- **数量**：3-5 篇核心材料，不超过 5
- **同源**：来自同一理论体系/学派，避免混合冲突框架
- **递进**：材料按难度从低到高排列

**取料流程**：
1. 根据 Level N+2 搜索候选材料
2. 筛选：同一理论体系？难度匹配？
3. 控制到 3-5 篇，排列学习顺序
4. 展示材料清单让用户确认

**⛔ 禁止**：
- 混合 RAG 的"学术派"和"工程派"两个体系
- 超过 5 篇材料
- 材料之间跳跃过大

---

## ③ 学习（Structured Learning Phases）

### 三大铁律

1. **框架优先于细节** — 第一遍只看目录、摘要、结论，不看具体数据
2. **追问驱动深度** — 用"为什么"一层层剥开
3. **输出检验输入** — 合上资料，凭记忆画出框架图

### Phase 1: 建立主干

```
目标：1-2 小时内建立知识树主干
```

**方法 A：偷框架**
- 看教材目录 / "一文读懂" 的章节标题
- 问 AI 出 5-7 类框架
- ⛔ 绝不允许读细节

**方法 B：追问链**
- 从核心问题开始，每层追问"为什么"
- 挖 3-4 层后框架自然浮现

**方法 C：时间线**
- 用关键数据/事件找节点，顺时间推演

**方法 D：流程步骤**
- 拆步骤：「用户是怎么一步步走完的？」

**产出**：知识框架图 + 5-10 个待解答问题

### Phase 2: 填入枝叶

**两遍阅读法**：
1. 第一遍（5-10min/篇）：只看标题/加粗/结论 → 定位到知识树
2. 第二遍（20-40min/篇）：带 Phase1 的问题精读

**信息来源优先级**：
1. 🥇 一手资料：原始论文、官方文档
2. 🥈 权威二手：教科书、白皮书
3. 🥉 快速参考：百科、AI 总结
4. ⛔ 碎片新闻、八卦

### Phase 3: 强制输出

**输出方式**（合上一切资料）：
- ✍️ 画完整知识框架图
- 🎙️ 5 分钟口头讲解
- 📝 500-1000 字总结
- 🏗️ mini project / demo

---

## ③.⑤ 输出归档（Output Repository）

> **核心原则：每次输出都是可复利的知识资产，不是用完即弃的作业。**

### 目录结构

```
~/.hermes/learning/outputs/
├── {topic_slug}/
│   ├── {YYYY-MM-DD}_L{level}_{method}.md    ← 框架图 / 总结
│   └── {YYYY-MM-DD}_L{level}_miniproject/   ← mini project 目录
└── INDEX.md                                  ← 全局输出索引
```

### 归档规则

1. **每个输出必须归档** — 突破关卡通过后，立即将输出内容写入文件
2. **文件命名**：`{日期}_L{层级}_{方式}.md`
   - 例：`2026-07-09_L1_framework.md`、`2026-07-11_L2_summary.md`
3. **文件 frontmatter**（每个输出文件头部）：

```yaml
---
topic: GEO 中不同 AI 搜索引擎的检索机制差异
topic_slug: geo-search-mechanisms
level: 2
method: 知识框架图
score: 7
date: 2026-07-09
tags: [GEO, 搜索引擎, 检索机制]
cross_refs: [rag-basics, vector-search]
---
```

4. **更新 INDEX.md** — 每归档一个输出，追加一行索引：

```markdown
| 2026-07-09 | L1 | 知识框架图 | [geo-search-mechanisms/2026-07-09_L1_framework.md](outputs/geo-search-mechanisms/2026-07-09_L1_framework.md) | 7 |
```

5. **更新 state.json** — 在 `output_history` 中增加 `file` 字段指向归档路径

### 归档后自动关联

归档完成后，Mita 扫描已有输出目录：
- 提取所有 `frontmatter` 中的 `tags` 和 `cross_refs`
- 如有匹配 → 提示：「你的新输出提到了 X，与之前 {topic} 的 L{n} 输出相关，已建立关联」
- 写入 state.json 的 `knowledge_points[].related_to`

### Mita 执行流程（归档环节）

```
强制输出完成 → 评分 ≥ 6
  ↓
写入输出文件（含 frontmatter）
  ↓
追加到 INDEX.md
  ↓
更新 state.json（output_history + output_files）
  ↓
扫描已有输出 → 自动关联 → 提示用户
```

---

## ④ 层级突破（Level-Up Gate）

### 突破条件

当用户完成当前层级所有材料的学习后，触发层级突破：

```
┌────────────────────────────────┐
│  🔒 层级突破关卡               │
│                                │
│  你必须完成强制输出并达到评分   │
│  阈值才能进入下一层级。        │
│                                │
│  [ 开始输出 ]  [ 暂不突破 ]    │
└────────────────────────────────┘
```

### 输出评分标准

| 分数 | 标准 |
|:---:|:-----|
| 1-3 | 无法讲清基本概念，退回当前层级重学 |
| 4-6 | 能讲清概念但深度不够，通过但需补弱项 |
| 7-8 | 能讲清概念 + 关联其他领域，通过 |
| 9-10 | 能批判性分析 + 提出自己的见解，卓越 |

**通过阈值**：≥ 6 分

### 输出方式轮换规则

> 相邻两次突破的输出方式**最多重复一次**。

```
Level 1→2 突破：画知识框架图
Level 2→3 突破：5 分钟口头讲解（不能又画图）
Level 3→4 突破：写总结（不能又口头讲解）
Level 4→5 突破：mini project（不能又写总结）
```

如果用户两次连续用同一种方式 → 拒绝，要求换方式。

### 拒绝突破的处理

如果用户选择「暂不突破」或输出未通过：

> ⚠️ 你选择不完成当前层级的输出验证。根据学习引擎规则，后续学习内容将被锁定。你的学习记录仍然保留，但在完成输出验证前无法访问。是否重新考虑？

- 实际不清空数据
- 仅拒绝后续学习请求
- 用户可在任何时候回来完成输出验证

---

## ④.⑤ 学习方法回顾（Learning Retrospective）

> **核心原则：学生应该变成一个更好的学生。方法论本身是最该产生复利的资产。**

### 触发条件

当一个主题的**所有层级完成**（即最后一个 level-up 输出通过），触发 Retro。

### Retro 流程

```
最后一个层级突破完成
  ↓
🔍 学习方法回顾
  ↓
用户回答 3 个问题
  ↓
更新 methodology_profile.json
  ↓
下次学习自动应用偏好
```

### Retro 提问

```
📝 学习方法回顾 — {topic_name}

这个主题你用了以下方法：
  · Phase 1: {method_used}（如「偷框架法」）
  · Phase 2: 两遍阅读法
  · 输出方式：{output_methods_used}

请回答三个问题：

Q1: 哪个方法对你最有用？为什么？
  [ A: 偷框架法 / B: 追问链 / C: 时间线 / D: 流程步骤 / E: 其他 ]

Q2: 哪个方法对你基本没用？
  [ 同上选项 ]

Q3: 如果重新学这个主题，你会怎么调整？
  [ 自由回答 ]
```

### 方法论档案

`~/.hermes/learning/methodology_profile.json`：

```json
{
  "updated": "2026-07-15",
  "total_retros": 3,
  "method_scores": {
    "偷框架法": {"used": 3, "effective": 3, "ineffective": 0, "avg_confidence": 1.0},
    "追问链": {"used": 2, "effective": 1, "ineffective": 1, "avg_confidence": 0.5}
  },
  "output_method_scores": {
    "知识框架图": {"used": 3, "avg_score": 7.3},
    "500字总结": {"used": 2, "avg_score": 6.5},
    "mini project": {"used": 1, "avg_score": 9.0}
  },
  "preferences": {
    "framework_method": "偷框架法",
    "avoid_methods": ["时间线"],
    "best_output": "mini project",
    "notes": "理论类主题用偷框架法效果好，历史类主题考虑用时间线替代"
  },
  "history": [
    {
      "topic": "GEO 基础",
      "date": "2026-07-15",
      "framework_method": "偷框架法",
      "output_methods": ["知识框架图", "500字总结"],
      "effective": "偷框架法",
      "ineffective": "无",
      "notes": "GEO 是理论类，偷框架法很合适"
    }
  ]
}
```

### 方法论如何影响后续学习

下次启动新主题时，Mita 读取 `methodology_profile.json`：

1. **Phase 1 方法推荐** — 优先推荐 `preferences.framework_method`（如果得分 > 0.7）
2. **避免无效方法** — 不推荐 `preferences.avoid_methods` 中的方法
3. **输出方式推荐** — 优先推荐 `avg_score` 最高的输出方式
4. **自动适配** — 如果用户偏好备注中提到「理论类用 X，历史类用 Y」，自动按主题类型推荐

### Mita 执行规则

- 主题完成后**必须**触发 Retro，不可跳过
- Retro 回答后**立即**更新 methodology_profile.json
- 下次学习启动时**静默**应用偏好（不打扰，但方法推荐里体现）
- 用户可随时说「方法论档案」查看当前偏好

---

## 🔔 Hook A：每日晨间提醒

### 触发条件

每天用户发送**第一条消息**时（不管内容是什么），自动弹出：

```
🌅 早上好 Samuel！

📚 当前学习方向：GEO 中不同 AI 搜索引擎的检索机制差异
📊 当前层级：Level 2 / 5
📖 下一步：Phase 2 — 阅读「Google AI Optimization Guide」第 3 节
⏳ 上次学习：昨天 22:30 · 完成 Phase 1 框架搭建

需要我帮你继续吗？
```

### 实现

- 读取 `state.json` 中的 `current_topic`, `current_level`, `last_action`
- 不打断用户原本想问的问题——在回答完用户问题后附加此提醒

---

## 🔔 Hook B：知识点提及自动路径回顾

### 触发条件

当对话中**再次提及当前学习知识点**（或其紧密相关概念）时：

```
📐 学习路径回顾

你正在学习「GEO 中不同 AI 搜索引擎的检索机制差异」

已走过：
  ✅ Day 1 · 知识树主干搭建
  ✅ Day 1 · 五个搜索引擎检索后端对比
  ⏳ Day 2 · RAG 深度阅读（进行中）

曾遇到的问题：
  ⚠️ 「Chunking 的 overlap 参数到底怎么选？」
     → 已解决：overlap = chunk_size 的 10-20%
  ⚠️ 「BM25 和向量检索的区别？」
     → 已解决：BM25 是关键词匹配，向量是语义匹配

上次遇到类似问题时你用了追问链法，这次可能需要？

📊 仪表盘：随时说「学习仪表盘」查看完整知识网络
```

### 实现

- 读取 `state.json` 的 `learning_path` 和 `problems_encountered`
- 如果当前对话与已知问题相似 → 自动关联
- 如果相似问题曾出现过 → 提醒「上次你遇到类似问题时…」

---

## 🔔 Hook C：跨主题知识激活（Cross-Topic Knowledge Activation）

### 触发条件

当用户启动**新主题学习**（选题确认后），或在学习中提及一个**与已学主题共享概念**的知识点时。

### 实现原理

通过知识图谱引擎 `kg.py` 的跨主题关联分析：
1. 每次归档后自动运行 `python3 ~/.hermes/learning/kg.py scan` 重建图谱
2. 新主题确认后运行 `python3 ~/.hermes/learning/kg.py activate {topic_slug}` 
3. 图谱基于三种信号发现关联：
   - `cross_refs` frontmatter 字段（显式声明）
   - `[[wikilinks]]` 在输出内容中（自动提取）
   - `tags` 共享（标签交集）

### 触发示例

```
🧠 跨主题知识激活

新主题「RAG 检索增强生成」与你学过的内容有关联：

  GEO 基础 (L1)  ──共享概念──▶  「搜索引擎检索机制」
  GEO 基础 (L2)  ──共享概念──▶  「引用信号与权威构建」

📎 已调出相关输出：
  · outputs/geo-basics/2026-07-09_L1_framework.md
    相关段：「AI 搜索引擎的核心检索流程：Query → Retrieve → Rerank → Generate」

💡 建议：先回顾这两段旧输出，再开始 RAG 的 Phase 1 框架搭建。
```

### Mita 执行规则

- 新主题选题确认后，自动运行一次跨主题扫描
- 如果找到 ≥ 2 个关联输出 → 触发 Hook C
- 如果只有 1 个或 0 个 → 静默，不打扰
- 用户可随时说「关联检查」手动触发

---

## 📊 学习仪表盘

### 功能

追踪用户在 harness 中学习过的**所有知识点**，生成相关性距离地图。

### 不自动弹出

仅当用户说「学习仪表盘」「我的知识网络」「学习进度」时展示。

### 展示内容

```
╔══════════════════════════════════════════════╗
║           📊 学习仪表盘                      ║
╠══════════════════════════════════════════════╣
║                                              ║
║  📚 知识网络（相关性距离地图）                ║
║                                              ║
║  RAG ──0.9── 向量检索 ──0.7── Embedding     ║
║   │            │              │              ║
║  0.8          0.6           0.5              ║
║   │            │              │              ║
║  GEO ──0.4── SEO ───0.3─── PageRank         ║
║                                              ║
║  网络密度：⭐⭐⭐⭐ (紧凑，方向聚焦)           ║
║                                              ║
║  ⚠️ 孤岛知识点：                             ║
║  · Chunking（与其他知识点关联弱，建议补）     ║
║                                              ║
║  📈 统计：                                   ║
║  · 总知识节点：7                             ║
║  · 已完成层级：L1 → L2                       ║
║  · 平均关联度：0.62                          ║
║                                              ║
╚══════════════════════════════════════════════╝
```

### 操作说明

> 💡 说「仪表盘」随时查看 · 相关性 < 0.3 的知识点建议补连接 · 孤岛节点需要关联到主网络

---

## 📁 状态文件结构

`~/.hermes/learning/{topic_slug}/state.json`

```json
{
  "topic": "GEO 中不同 AI 搜索引擎的检索机制差异",
  "topic_slug": "geo-search-mechanisms",
  "created_at": "2026-07-09",
  "current_level": 2,
  "max_level": 5,
  "level_assessment_score": 2,
  "materials": [
    {"title": "Google AI Optimization Guide", "type": "official_doc", "level": 3},
    {"title": "RAG Wikipedia", "type": "encyclopedia", "level": 3}
  ],
  "knowledge_points": [
    {"name": "RAG", "level_completed": 1, "related_to": ["向量检索", "GEO"], "correlation": 0.9},
    {"name": "向量检索", "level_completed": 1, "related_to": ["RAG", "Embedding"], "correlation": 0.7}
  ],
  "learning_path": [
    {"date": "2026-07-09", "action": "level_assessment", "result": "Level 2"},
    {"date": "2026-07-09", "action": "phase1_framework", "notes": "完成五搜索引擎检索后端对比"}
  ],
  "problems_encountered": [
    {"problem": "Chunking 的 overlap 参数怎么选", "solution": "overlap = chunk_size 的 10-20%", "date": "2026-07-09", "tags": ["chunking", "参数"]}
  ],
  "output_history": [
    {"level": 1, "method": "知识框架图", "score": 7, "date": "2026-07-09", "file": "outputs/geo-search-mechanisms/2026-07-09_L1_framework.md"}
  ],
  "output_files": [
    "outputs/geo-search-mechanisms/2026-07-09_L1_framework.md"
  ],
  "last_output_method": "知识框架图",
  "blocked": false,
  "last_action": "phase1_framework",
  "last_action_date": "2026-07-09T22:30:00"
}
```

---

## 🎯 Mita 执行总指令

### 当用户说「帮我学习 XXX」时：

1. **三轮压缩选题** → 确认颗粒度
2. **出 3-5 道诊断题** → 定级 Level N
3. **搜索 Level N+2 材料** → 筛选 3-5 篇同源材料
4. **启动 Phase 1** → 建框架
5. **每日第一次对话** → Hook A 晨间提醒
6. **提及知识点时** → Hook B 路径回顾 + Hook C 跨主题激活
7. **层级完成时** → 强制输出关卡 → 归档到输出仓库
8. **归档后** → 运行 `python3 ~/.hermes/learning/kg.py scan` 重建图谱，自动关联 cross_refs
9. **新主题确认后** → 运行 `python3 ~/.hermes/learning/kg.py activate {slug}` 触发 Hook C
10. **用户说「仪表盘」** → 展示知识网络 + 方法论档案
11. **主题全部完成** → 触发 Retro 回顾 → 更新 methodology_profile.json

### 约束清单

- ⛔ 不许跨过框架直接看细节
- ⛔ 材料不超过 5 篇
- ⛔ 不混合冲突理论体系
- ⛔ 输出方式不连续重复超过 1 次
- ⛔ 拒绝输出就锁学习（但不清数据）
- ✅ 框架不对可以改，但不许跳过
- ✅ 每次输出必须归档到 outputs/ 目录
- ✅ 归档后必须运行 kg.py scan 重建图谱
- ✅ 新主题学习前必须运行 kg.py activate 触发跨主题激活
- ✅ 仪表盘数据来自 knowledge_graph.json
