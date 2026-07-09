# Structured Learning Harness

> **先建树，再添叶。** 一个为 AI Agent 设计的结构化学习引擎，确保知识产生复利效应。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Hermes Skill](https://img.shields.io/badge/Hermes-Skill-8A2BE2)](https://github.com/openclawagents/hermes)

## 核心理念

大佬脑子里最值钱的不是某个细节，而是那棵**知识树**。

这个 Harness 把人约束在高效学习通道里——流程固定，知识点可替换。三个补丁构成完整复利闭环：

```
学习 → 输出 ──→ 归档 (输出仓库)
         ↓
     知识图谱 ←── 跨主题激活
         ↓
     方法论进化 ←── Retro 反思
         ↓
     下次学得更快更好
```

## 安装

### 作为 Hermes Skill

```bash
# 复制到 skills 目录
cp SKILL.md ~/.hermes/skills/structured-learning/SKILL.md

# 创建学习目录
mkdir -p ~/.hermes/learning/outputs
cp kg.py ~/.hermes/learning/kg.py
cp outputs/INDEX.md ~/.hermes/learning/outputs/INDEX.md
cp methodology_profile.json ~/.hermes/learning/methodology_profile.json
```

### 可选：GBrain 知识图谱增强

```bash
# 安装 GBrain（需要 Bun）
bun install -g github:garrytan/gbrain

# 使用本地 Ollama embedding（免费）
ollama pull nomic-embed-text
gbrain init --pglite --embedding-model ollama:nomic-embed-text --embedding-dimensions 768
gbrain config set search.mode balanced
```

## 使用

在 Hermes 中对 Agent 说：

```
帮我系统学习 GEO 技术优化
```

Agent 会自动：
1. 三轮压缩选题 → 确认学习颗粒度
2. 出诊断题定级 → Level N
3. 搜索 Level N+2 材料 → 筛选 3-5 篇同源
4. Phase 1 建框架 → Phase 2 填枝叶 → Phase 3 强制输出
5. 归档输出 → 知识图谱自动关联
6. 主题完成后 Retro 回顾 → 方法论自我进化

## 架构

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
│  🔔 Hook C: 跨主题知识激活（kg.py 知识图谱）     │
└─────────────────────────────────────────────────┘
```

## 核心文件

| 文件 | 作用 |
|------|------|
| `SKILL.md` | Hermes Skill 定义（完整引擎规范） |
| `kg.py` | 知识图谱引擎（`scan` / `activate` / `stats`） |
| `outputs/INDEX.md` | 全局输出索引模板 |
| `methodology_profile.json` | 学习方法论档案模板 |

## 设计原则

- **框架优先于细节** — 第一遍只看结构，不看数据
- **追问驱动深度** — 用"为什么"一层层剥开
- **输出检验输入** — 合上资料，凭记忆画出框架图
- **知识资本化** — 每次输出都是可复利的知识资产
- **方法论自我进化** — 学生应该变成一个更好的学生

## License

MIT
