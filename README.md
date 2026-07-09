# Structured Learning Harness

> **Your knowledge should compound. Most learning tools make sure it doesn't.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Hermes Skill](https://img.shields.io/badge/Hermes-Skill-8A2BE2)](https://github.com/openclawagents/hermes)

---

## The Problem

You've used Anki. You've used Notion. You've asked ChatGPT to explain things. And yet—

When you start learning a new topic, **you start from zero**. Every. Single. Time.

The notes you took last month? Buried in a folder. The framework diagram you spent an hour on? You don't remember where you saved it. The insight about *why* the timeline method didn't work for you? Lost to the chat scroll.

**This is not a tooling problem. It's an architecture problem.**

Most learning tools optimize for *this session*. They help you understand something *right now*. But they have no answer to the question: *"how does what I'm learning now connect to what I learned three topics ago?"*

---

## The Insight: Learning Needs a Compound Interest Architecture

> **Compound interest = deposit × reuse × iteration. Break any link, and you get zero.**

The Harness is built on a single conviction: **a learning system that doesn't compound is broken by design.** Every feature flows from this.

Here's what compounding actually requires:

| Requirement | What It Means | Most Tools |
|-------------|---------------|------------|
| **Deposit** | Every output becomes a permanent, searchable asset | ❌ Outputs are ephemeral |
| **Reuse** | Old knowledge is automatically activated when learning something new | ❌ Cross-topic connections are manual |
| **Iterate** | The learning *method itself* improves over time | ❌ Nobody asks "did this approach work for you?" |

---

## The Architecture: Three Patches, One Closed Loop

```
     LEARN ──→ OUTPUT ──→ ARCHIVE
        ↑                     ↓
        │              KNOWLEDGE GRAPH
        │                     ↓
        └──── METHODOLOGY ────┘
              EVOLUTION
```

### Patch ① — Output Repository *(the "deposit")*

Every framework diagram, every 500-word summary, every mini-project you produce during learning gets archived with structured frontmatter—not thrown away after scoring.

```
outputs/
├── geo-basics/
│   ├── 2026-07-09_L1_framework.md    # "GEO Core Framework: 5-axis comparison"
│   └── 2026-07-11_L2_summary.md      # "AI Search Engine Retrieval Mechanisms"
├── rag/
│   └── 2026-08-01_L1_framework.md    # "RAG Pipeline Architecture"
```

Six months later, you start learning "SearchGPT Optimization." The Harness scans your archive and finds `geo-basics/L2_summary.md` and `rag/L1_framework.md` — both directly relevant. **Your past self just did half the work for your present self.**

### Patch ② — Knowledge Graph *(the "reuse")*

A lightweight Python engine (`kg.py`) that builds a cross-topic knowledge graph from your outputs, using three signals:

- **`cross_refs`** in frontmatter (explicit declarations)
- **`[[wikilinks]]`** in output content (auto-extracted)
- **Shared `tags`** (tag intersections)

When you start a new topic, `kg.py activate <topic_slug>` finds every related output you've ever created — not with expensive vector search, but with a zero-cost graph traversal that works on plain Markdown files.

```
🧠 Cross-Topic Knowledge Activation

New topic "RAG" is connected to your prior learning:

  GEO Basics (L1)  ──shared concept──▶  "Search Engine Retrieval Mechanisms"
  GEO Basics (L2)  ──shared concept──▶  "Citation Signals & Authority Building"

📎 Related outputs surfaced:
  · outputs/geo-basics/2026-07-09_L1_framework.md
  · outputs/geo-basics/2026-07-11_L2_summary.md

💡 Suggestion: review these before starting RAG Phase 1.
```

### Patch ③ — Methodology Evolution *(the "iterate")*

After each completed topic, a Retrospective asks three questions:

1. Which learning method worked best for you?
2. Which method was useless?
3. What would you do differently?

The answers accumulate in `methodology_profile.json`. Next time you start a topic, the Harness silently applies your preferences—recommending the framework method that scored 1.0 confidence and avoiding the timeline method that failed twice.

**The student becomes a better student. This is the compound interest on *how* you learn, not just *what* you learn.**

---

## Why This Is Different

| Approach | What It Does | Where It Fails |
|----------|-------------|----------------|
| **Spaced Repetition (Anki)** | Optimizes memory retention | Only works for atomic facts; can't handle conceptual frameworks |
| **Note-taking (Notion/Obsidian)** | Stores information | Manual linking doesn't scale; no cross-topic activation |
| **RAG (vector search)** | Finds semantically similar chunks | Rediscovers from scratch per query; doesn't *compound* |
| **AI Tutors** | Explains things in real-time | Session-scoped; nothing persists across topics |
| **This Harness** | Structures the entire learning lifecycle into a compounding system | — |

The key difference: RAG and AI tutors are **reactive** — they answer "what do I need right now?" The Harness is **accumulative** — it answers "how does everything I've learned connect, and how can I learn the next thing faster?"

---

## Quick Start

### Prerequisites

- [Hermes Agent](https://github.com/openclawagents/hermes) (or any agent that reads SKILL.md)

### Install

```bash
git clone https://github.com/Howl912/structured-learning-harness.git
cp structured-learning-harness/SKILL.md ~/.hermes/skills/structured-learning/SKILL.md
mkdir -p ~/.hermes/learning/outputs
cp structured-learning-harness/kg.py ~/.hermes/learning/kg.py
cp structured-learning-harness/outputs/INDEX.md ~/.hermes/learning/outputs/INDEX.md
cp structured-learning-harness/methodology_profile.json ~/.hermes/learning/methodology_profile.json
```

### Optional: GBrain Integration

For full vector + graph hybrid search (free, local):

```bash
bun install -g github:garrytan/gbrain
ollama pull nomic-embed-text
gbrain init --pglite --embedding-model ollama:nomic-embed-text --embedding-dimensions 768
gbrain config set search.mode balanced
```

### Use

In Hermes, just say:

```
帮我系统学习 GEO 技术优化
```

The agent handles everything — topic compression, level assessment, material curation, phased learning, forced output, archiving, graph building, cross-topic activation, and methodology retrospectives.

---

## The Engine

```
┌──────────────────────────────────────────────────────┐
│              Structured Learning Harness              │
│                                                      │
│  ① Scope → ② Assess → ③ Curate → ④ Learn → ⑤ Break  │
│       ↑                            ↓                 │
│       └─────── ⑦ Dashboard ←──────┘                 │
│                       ↓                              │
│           ⑥ Archive (Output Repo + Knowledge Graph)   │
│                                                      │
│  🔔 Hook A: Daily morning reminder                   │
│  🔔 Hook B: Knowledge-point path review              │
│  🔔 Hook C: Cross-topic activation (kg.py)           │
└──────────────────────────────────────────────────────┘
```

### Learning Phases

| Phase | What | Rule |
|-------|------|------|
| **Phase 1: Scaffold** | Build the knowledge tree trunk | **No details allowed.** Only structure, outlines, conclusions. |
| **Phase 2: Fill** | Two-pass reading with Phase 1 questions | First pass: 5-10 min (headings/bold/conclusions). Second pass: deep read. |
| **Phase 3: Output** | Produce from memory | Framework diagram / 500-word summary / mini-project. **Materials closed.** |

### Level Gates

Every level requires a scored output before unlocking the next. Output methods rotate (framework → verbal explanation → written summary → mini-project). Score ≥ 6 to pass. Refuse to output? Learning is locked until you come back.

---

## Design Principles

- **Framework before details.** You can't hang leaves on branches that don't exist.
- **Question-driven depth.** Every answer opens a deeper "why."
- **Output verifies input.** If you can't produce it from memory, you didn't learn it.
- **Knowledge as capital.** Every output is a compound interest-bearing asset.
- **The student must improve.** The methodology that worked once might not work twice—so we measure it.

---

## File Map

| File | Role |
|------|------|
| `SKILL.md` | Complete engine specification (the agent's instruction set) |
| `kg.py` | Knowledge graph engine (`scan` / `activate` / `stats`) |
| `outputs/INDEX.md` | Global output index template |
| `methodology_profile.json` | Learning methodology preference archive |

---

## License

MIT — take it, fork it, make your agent smarter.
