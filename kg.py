#!/usr/bin/env python3
"""
轻量知识图谱引擎 — 为 structured-learning 提供跨主题知识激活。
基于输出仓库中的 frontmatter + [[wikilinks]]，零外部依赖。

用法：
  python3 kg.py scan          # 扫描 outputs/ 建图
  python3 kg.py activate <topic_slug>  # 激活关联知识
  python3 kg.py stats         # 图谱统计
"""
import json, os, re, sys
from pathlib import Path
from datetime import datetime
from collections import defaultdict

LEARNING_DIR = Path.home() / ".hermes" / "learning"
OUTPUTS_DIR = LEARNING_DIR / "outputs"
GRAPH_FILE = LEARNING_DIR / "knowledge_graph.json"

def extract_frontmatter(text: str) -> dict:
    """从 Markdown 提取 YAML frontmatter"""
    m = re.match(r'^---\s*\n(.*?)\n---', text, re.DOTALL)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).strip().split('\n'):
        if ':' in line:
            key, _, val = line.partition(':')
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            # 解析列表
            if val.startswith('[') and val.endswith(']'):
                val = [v.strip().strip('"').strip("'") for v in val[1:-1].split(',') if v.strip()]
            fm[key] = val
    return fm

def extract_wikilinks(text: str) -> list:
    """提取 [[wikilinks]]"""
    return re.findall(r'\[\[([^\]]+)\]\]', text)

def scan_outputs():
    """扫描所有输出文件，构建知识图谱"""
    nodes = {}
    edges = defaultdict(set)  # source_slug -> {target_slugs}
    tag_index = defaultdict(set)  # tag -> {slugs}

    if not OUTPUTS_DIR.exists():
        return nodes, edges, tag_index

    for md_file in OUTPUTS_DIR.rglob("*.md"):
        if md_file.name == "INDEX.md":
            continue
        try:
            text = md_file.read_text()
            fm = extract_frontmatter(text)
            topic_slug = fm.get("topic_slug", "")
            if not topic_slug:
                continue

            # 节点
            nodes[topic_slug] = {
                "file": str(md_file.relative_to(LEARNING_DIR)),
                "topic": fm.get("topic", ""),
                "level": fm.get("level", ""),
                "score": fm.get("score", ""),
                "date": fm.get("date", ""),
                "tags": fm.get("tags", []) if isinstance(fm.get("tags"), list) else [],
                "cross_refs": fm.get("cross_refs", []) if isinstance(fm.get("cross_refs"), list) else [],
            }

            # 交叉引用边
            for ref in nodes[topic_slug]["cross_refs"]:
                edges[topic_slug].add(ref)

            # wikilinks 边
            for link in extract_wikilinks(text):
                edges[topic_slug].add(link)

            # 标签索引
            for tag in nodes[topic_slug]["tags"]:
                tag_index[tag].add(topic_slug)

        except Exception as e:
            print(f"  ⚠️ 跳过 {md_file}: {e}", file=sys.stderr)

    # 转 edges 为可序列化格式
    edges_serializable = {k: list(v) for k, v in edges.items()}
    return nodes, edges_serializable, {k: list(v) for k, v in tag_index.items()}

def build_graph():
    """构建并持久化知识图谱"""
    nodes, edges, tag_index = scan_outputs()
    graph = {
        "built_at": datetime.now().isoformat(),
        "total_nodes": len(nodes),
        "total_edges": sum(len(v) for v in edges.values()),
        "total_tags": len(tag_index),
        "nodes": nodes,
        "edges": edges,
        "tag_index": tag_index,
    }
    GRAPH_FILE.write_text(json.dumps(graph, ensure_ascii=False, indent=2))
    return graph

def load_graph():
    """加载已有图谱"""
    if GRAPH_FILE.exists():
        return json.loads(GRAPH_FILE.read_text())
    return None

def activate(topic_slug: str):
    """
    给定新主题的 topic_slug，找到所有关联的已学知识。
    关联来源：cross_refs、tags 共享、wikilinks。
    返回格式化的激活报告。
    """
    graph = load_graph()
    if not graph:
        graph = build_graph()
    
    nodes = graph.get("nodes", {})
    edges = graph.get("edges", {})
    tag_index = graph.get("tag_index", {})

    if topic_slug in nodes:
        print(f"\n🧠 跨主题知识激活\n")
        print(f"新主题「{nodes[topic_slug]['topic']}」与你学过的内容有关联：\n")
    else:
        print(f"\n🧠 知识图谱扫描（新主题：{topic_slug}）\n")

    related = set()

    # 方法1：cross_refs
    for slug, node in nodes.items():
        if topic_slug in node.get("cross_refs", []):
            related.add(slug)
        if topic_slug in edges.get(slug, []):
            related.add(slug)

    # 方法2：tags 共享
    if topic_slug in nodes:
        my_tags = set(nodes[topic_slug].get("tags", []))
        for slug, node in nodes.items():
            if slug == topic_slug:
                continue
            shared = my_tags & set(node.get("tags", []))
            if shared:
                related.add(slug)

    if not related:
        print("  (暂无关联的已学知识 — 这是你的第一个主题吗？)\n")
        return

    for slug in sorted(related):
        node = nodes[slug]
        print(f"  📎 {node['topic']} (L{node['level']}) — {node['date']}")
        print(f"     {node['file']}")
        print()

    print(f"💡 共 {len(related)} 个关联输出，建议回顾后再开始新主题的 Phase 1。\n")

def stats():
    """图谱统计"""
    graph = load_graph()
    if not graph:
        print("📊 知识图谱：暂无数据（还没有学习输出）")
        return
    
    nodes = graph.get("nodes", {})
    print(f"\n📊 知识图谱统计")
    print(f"  节点：{graph['total_nodes']}")
    print(f"  边：   {graph['total_edges']}")
    print(f"  标签：{graph['total_tags']}")
    print(f"  时间：{graph['built_at']}")
    
    # 孤岛检测
    edges = graph.get("edges", {})
    tag_index = graph.get("tag_index", {})
    isolated = []
    for slug, node in nodes.items():
        out_degree = len(edges.get(slug, []))
        in_degree = sum(1 for s, targets in edges.items() if slug in targets)
        tag_connections = sum(1 for tag in node.get("tags", []) if len(tag_index.get(tag, [])) > 1)
        if out_degree == 0 and in_degree == 0 and tag_connections == 0:
            isolated.append(slug)
    
    if isolated:
        print(f"\n  ⚠️ 孤岛节点（{len(isolated)}个）：")
        for slug in isolated:
            print(f"    · {nodes[slug]['topic']} ({nodes[slug]['date']})")
    
    print()

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "stats"
    if cmd == "scan":
        graph = build_graph()
        print(f"✅ 图谱已构建：{graph['total_nodes']} 节点, {graph['total_edges']} 边, {graph['total_tags']} 标签")
    elif cmd == "activate":
        slug = sys.argv[2] if len(sys.argv) > 2 else ""
        activate(slug)
    elif cmd == "stats":
        stats()
    else:
        print(f"未知命令: {cmd}\n用法: scan | activate <slug> | stats")
