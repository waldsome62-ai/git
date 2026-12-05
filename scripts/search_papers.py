#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Local search, filter, stats, and BibTeX export CLI for the 3DGS x Human x Mesh paper database."""

import argparse
import json
import os
import re
import sys
from collections import Counter

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_JSON = os.path.join(ROOT_DIR, "data", "papers.json")


def load_papers(path=DATA_JSON):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def bib_escape(text):
    return str(text or "").replace("{", "\\{").replace("}", "\\}").replace("&", "\\&")


def to_bibtex(papers):
    blocks = []
    used = set()
    for p in papers:
        short = re.sub(r"[^A-Za-z0-9]+", "", p.get("short_name") or "")[:18] or "paper"
        aid = re.sub(r"[^0-9]+", "", p["arxiv_id"])
        key = "%s%s_%s" % (short.lower(), p["year"], aid[-4:])
        while key in used:
            key += "a"
        used.add(key)
        authors = " and ".join(p.get("authors") or [p.get("authors_short", "Unknown")])
        venue = p.get("venue") or ("arXiv preprint arXiv:%s" % p["arxiv_id"])
        blocks.append(
            "\n".join([
                "@article{%s," % key,
                "  title     = {{%s}}," % bib_escape(p["title"]),
                "  author    = {%s}," % bib_escape(authors),
                "  year      = {%s}," % p["year"],
                "  journal   = {%s}," % bib_escape(venue),
                "  eprint    = {%s}," % p["arxiv_id"],
                "  archivePrefix = {arXiv},",
                "  url       = {%s}" % p["abs_url"],
                "}",
            ])
        )
    return "\n\n".join(blocks) + ("\n" if blocks else "")


def print_stats(papers):
    print("Total papers: %d (landmarks: %d, with code/project URL: %d)" % (
        len(papers),
        sum(1 for p in papers if p.get("is_landmark")),
        sum(1 for p in papers if p.get("project_url")),
    ))
    print("\nBy year:")
    for y, c in sorted(Counter(p["year"] for p in papers).items()):
        print("  %d : %d" % (y, c))
    print("\nBy topic:")
    topic_counts = Counter((p["topic_id"], p["topic_zh"]) for p in papers)
    for (tid, tzh), c in sorted(topic_counts.items()):
        print("  %s (%s) : %d" % (tid, tzh, c))


def filter_papers(papers, args):
    res = []
    q = (args.query or "").strip().lower()
    topic_filter = (args.topic or "").strip().lower()
    prior_filter = (args.prior or "").strip().lower()
    for p in papers:
        if args.min_year and int(p["year"]) < args.min_year:
            continue
        if args.max_year and int(p["year"]) > args.max_year:
            continue
        if args.landmark and not p.get("is_landmark"):
            continue
        if args.has_code and not p.get("project_url"):
            continue
        if topic_filter and not (topic_filter in p["topic_id"].lower() or topic_filter in p["topic_zh"].lower()):
            continue
        if prior_filter and prior_filter not in (p.get("human_prior") or "").lower():
            continue
        if q:
            hay = " ".join([
                p.get("arxiv_id", ""),
                p.get("short_name", ""),
                p.get("title", ""),
                p.get("venue", ""),
                p.get("human_prior", ""),
                p.get("mesh_mechanism", ""),
                p.get("summary_zh", ""),
                " ".join(p.get("tags") or []),
            ]).lower()
            if q not in hay:
                continue
        res.append(p)
    return res


def main(argv=None):
    parser = argparse.ArgumentParser(description="Search and export 3DGS x Human x Mesh paper database")
    parser.add_argument("-q", "--query", help="Keyword filter (title, summary, mechanism, tags, arXiv ID)")
    parser.add_argument("-t", "--topic", help="Topic prefix or keyword (e.g. 01, 02, 04, head, garment)")
    parser.add_argument("--prior", help="Human/mesh prior filter (e.g. SMPL, SMPL-X, FLAME)")
    parser.add_argument("--min-year", type=int, help="Minimum year (e.g. 2025)")
    parser.add_argument("--max-year", type=int, help="Maximum year (e.g. 2026)")
    parser.add_argument("--landmark", action="store_true", help="Only show landmark papers")
    parser.add_argument("--has-code", action="store_true", help="Only show papers with project/code URL")
    parser.add_argument("--limit", type=int, default=30, help="Max items to print (default: 30, 0=all)")
    parser.add_argument("--stats", action="store_true", help="Show database summary statistics")
    parser.add_argument("--export-bib", help="Export matched papers to a BibTeX file")
    args = parser.parse_args(argv)

    papers = load_papers()
    if args.stats:
        print_stats(papers)
        return 0

    matched = filter_papers(papers, args)
    matched.sort(key=lambda x: (-int(x["year"]), -(1 if x.get("is_landmark") else 0), x["published"]))

    if args.export_bib:
        with open(args.export_bib, "w", encoding="utf-8") as fh:
            fh.write(to_bibtex(matched))
        print("Exported %d BibTeX entries to %s" % (len(matched), args.export_bib))

    print("Matched: %d / %d papers" % (len(matched), len(papers)))
    shown = matched if args.limit == 0 else matched[: args.limit]
    for p in shown:
        star = "⭐" if p.get("is_landmark") else "  "
        print("%s [%d | %s | %s] %s — %s" % (
            star, p["year"], p["arxiv_id"], p["venue"], p["short_name"], p["mesh_mechanism"]
        ))
        print("     %s" % p["title"])
        links = [p["abs_url"]]
        if p.get("project_url"):
            links.append("Code: " + p["project_url"])
        print("     %s" % " | ".join(links))
    if args.limit and len(matched) > args.limit:
        print("... (%d more; pass --limit 0 to show all)" % (len(matched) - args.limit))
    return 0


if __name__ == "__main__":
    sys.exit(main())
