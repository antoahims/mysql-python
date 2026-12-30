#!/usr/bin/env python3
"""
build_site.py — Zero-dependency static OLED website generator
for the MySQL (75%) & Python (25%) 7-Day Interview Prep Suite.

Converts all study .md, .sql, and .py files into matching OLED-themed
pure-black / warm ivory / champagne-gold HTML reader pages with:
  - Sticky top navigation (Tracker, Start Guide, Day 1–7 pills, Theme toggle, Raw link)
  - Collapsible <details> "Show Answer" cards
  - Offline SQL & Python syntax highlighting + one-click Copy buttons
  - Interactive localStorage-persisted checklists on START_HERE_TODAY pages
  - Synced dark/light theme sharing study_tracker.html's localStorage key
  - Previous / Next file navigation inside each Day folder
  - Root index.html redirect -> study_tracker.html

Usage:
  python3 build_site.py
"""

from __future__ import annotations

import html
import json
import os
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent

DAY_FOLDERS = {
    1: {
        "folder": "Day 1",
        "label": "Day 1",
        "track": "mysql",
        "files": [
            "START_HERE_TODAY.md",
            "01_schema_25tables.sql",
            "02_schema_map_and_er.md",
            "03_day1_joins_practice.md",
        ],
    },
    2: {
        "folder": "Day 2",
        "label": "Day 2",
        "track": "mysql",
        "files": [
            "START_HERE_TODAY.md",
            "01_group_by_and_having_guide.md",
            "02_day2_queries_practice.md",
            "03_paper_drill.md",
        ],
    },
    3: {
        "folder": "Day 3",
        "label": "Day 3",
        "track": "mysql",
        "files": [
            "START_HERE_TODAY.md",
            "01_subqueries_cte_union_guide.md",
            "02_day3_queries_practice.md",
            "03_core6_speed_test.md",
        ],
    },
    4: {
        "folder": "Day 4",
        "label": "Day 4",
        "track": "mysql",
        "files": [
            "START_HERE_TODAY.md",
            "01_window_and_functions_guide.md",
            "02_day4_queries_practice.md",
        ],
    },
    5: {
        "folder": "Day 5",
        "label": "Day 5",
        "track": "mysql",
        "files": [
            "START_HERE_TODAY.md",
            "01_day5_remaining_tables_queries.md",
            "02_mysql_theory_cheatsheet.md",
            "03_sql_mock_exam_75min.md",
        ],
    },
    6: {
        "folder": "Day 6",
        "label": "Day 6",
        "track": "python",
        "files": [
            "START_HERE_TODAY.md",
            "01_python_quick_refresher.md",
            "02_day6_programs_guide.md",
            "03_day6_practice.py",
        ],
    },
    7: {
        "folder": "Day 7",
        "label": "Day 7",
        "track": "python",
        "files": [
            "START_HERE_TODAY.md",
            "01_day7_programs_guide.md",
            "02_day7_practice.py",
            "03_final_mock_exam_90min.md",
        ],
    },
}

ROOT_STUDY_FILES = [
    "README_START_HERE.md",
    "mysql_python_timetable.md",
    "mysql_25table_schema_and_qa.md",
    "schema_25tables.sql",
    "python_solved_official_order.md",
    "python_44_programs.py",
]


def output_name_for(src_name: str) -> str:
    """Map source filename -> generated HTML filename."""
    if src_name.endswith(".md"):
        return src_name[:-3] + ".html"
    if src_name.endswith(".sql") or src_name.endswith(".py"):
        return src_name + ".html"
    return src_name + ".html"


def url_rel(target_rel_posix: str) -> str:
    """URL-encode path segments while preserving slashes and fragments."""
    frag = ""
    if "#" in target_rel_posix:
        target_rel_posix, frag = target_rel_posix.split("#", 1)
        frag = "#" + frag
    parts = target_rel_posix.split("/")
    encoded = "/".join(quote(p, safe="._-") if p not in ("", ".", "..") else p for p in parts)
    return encoded + frag


# Build canonical map of relative source paths -> relative HTML paths
ALL_TARGETS: list[tuple[Path, str, str, int | None]] = []
SOURCE_TO_HTML: dict[str, str] = {}

for fname in ROOT_STUDY_FILES:
    src = ROOT / fname
    if src.exists():
        out_rel = output_name_for(fname)
        SOURCE_TO_HTML[fname] = out_rel
        ALL_TARGETS.append((src, fname, out_rel, None))

for day_num, meta in DAY_FOLDERS.items():
    for fname in meta["files"]:
        rel_src = f"{meta['folder']}/{fname}"
        src = ROOT / meta["folder"] / fname
        if src.exists():
            out_rel = f"{meta['folder']}/{output_name_for(fname)}"
            SOURCE_TO_HTML[rel_src] = out_rel
            ALL_TARGETS.append((src, rel_src, out_rel, day_num))


# ── Lightweight Offline Syntax Highlighting (OLED Warm Palette) ──

SQL_KEYWORDS = (
    r"\b(?:SELECT|DISTINCT|FROM|WHERE|GROUP|BY|HAVING|ORDER|ASC|DESC|LIMIT|OFFSET|"
    r"INSERT|INTO|VALUES|UPDATE|SET|DELETE|CREATE|TABLE|DROP|ALTER|TRUNCATE|INDEX|"
    r"PRIMARY|KEY|FOREIGN|REFERENCES|UNIQUE|NOT|NULL|DEFAULT|AUTO_INCREMENT|CHECK|"
    r"CONSTRAINT|ON|DELETE|CASCADE|RESTRICT|ENGINE|InnoDB|CHARSET|COLLATE|USE|DATABASE|"
    r"IF|EXISTS|INNER|LEFT|RIGHT|FULL|OUTER|CROSS|JOIN|UNION|ALL|WITH|AS|RECURSIVE|"
    r"CASE|WHEN|THEN|ELSE|END|AND|OR|IN|BETWEEN|LIKE|IS|OVER|PARTITION|ROWS|RANGE|"
    r"UNBOUNDED|PRECEDING|FOLLOWING|CURRENT|ROW|EXPLAIN|ANALYZE|SHOW|DESCRIBE|BEGIN|"
    r"COMMIT|ROLLBACK|TRANSACTION|VIEW|TRIGGER|PROCEDURE|FUNCTION|RETURNS|RETURN|"
    r"DECIMAL|INT|BIGINT|SMALLINT|TINYINT|VARCHAR|CHAR|TEXT|DATE|DATETIME|TIMESTAMP|"
    r"BOOLEAN|JSON|ENUM|FLOAT|DOUBLE|UNSIGNED|COMMENT|DATEDIFF|TIMESTAMPDIFF|DATE_FORMAT|"
    r"DATE_SUB|DATE_ADD|CURDATE|NOW|YEAR|MONTH|DAY|STR_TO_DATE|COALESCE|IFNULL|NULLIF|"
    r"CONCAT|SUBSTRING|TRIM|LOWER|UPPER|LENGTH|REPLACE|ROUND|CEIL|FLOOR|ABS|"
    r"COUNT|SUM|AVG|MIN|MAX|ROW_NUMBER|RANK|DENSE_RANK|NTILE|LAG|LEAD|FIRST_VALUE|"
    r"LAST_VALUE|JSON_OBJECT|JSON_EXTRACT|INTERVAL)\b"
)

PY_KEYWORDS = (
    r"\b(?:False|None|True|and|as|assert|async|await|break|class|continue|def|del|"
    r"elif|else|except|finally|for|from|global|if|import|in|is|lambda|nonlocal|not|"
    r"or|pass|raise|return|try|while|with|yield)\b"
)

PY_BUILTINS = (
    r"\b(?:print|len|range|int|str|float|bool|list|dict|set|tuple|sum|min|max|abs|"
    r"sorted|reversed|enumerate|zip|map|filter|any|all|ord|chr|isinstance|type|"
    r"input|round|open|frozenset|ValueError|TypeError|IndexError|KeyError|Exception)\b"
)

SQL_TOKEN_RE = re.compile(
    r"(?P<comment>--[^\n]*|/\*[\s\S]*?\*/)"
    r"|(?P<string>'(?:\\.|''|[^'])*'|\"(?:\\.|[^\"])*\")"
    r"|(?P<ident>`[^`]+`)"
    r"|(?P<kw>" + SQL_KEYWORDS + r")"
    r"|(?P<num>\b\d+(?:\.\d+)?\b)",
    re.IGNORECASE,
)

PY_TOKEN_RE = re.compile(
    r"(?P<comment>#[^\n]*)"
    r"|(?P<string>\"\"\"[\s\S]*?\"\"\"|'''[\s\S]*?'''|f?\"(?:\\.|[^\"\\])*\"|f?'(?:\\.|[^'\\])*')"
    r"|(?P<kw>" + PY_KEYWORDS + r")"
    r"|(?P<bi>" + PY_BUILTINS + r")"
    r"|(?P<num>\b\d+(?:\.\d+)?\b)"
)


def highlight_code(code: str, lang: str) -> str:
    lang_l = (lang or "").lower().strip()
    if lang_l in ("sql", "mysql"):
        pat = SQL_TOKEN_RE
    elif lang_l in ("py", "python", "python3"):
        pat = PY_TOKEN_RE
    else:
        return html.escape(code)

    out: list[str] = []
    pos = 0
    for m in pat.finditer(code):
        if m.start() > pos:
            out.append(html.escape(code[pos : m.start()]))
        kind = m.lastgroup
        tok = html.escape(m.group(0))
        if kind == "comment":
            out.append(f'<span class="tok-cm">{tok}</span>')
        elif kind == "string":
            out.append(f'<span class="tok-str">{tok}</span>')
        elif kind == "kw":
            out.append(f'<span class="tok-kw">{tok}</span>')
        elif kind == "bi":
            out.append(f'<span class="tok-bi">{tok}</span>')
        elif kind == "ident":
            out.append(f'<span class="tok-id">{tok}</span>')
        elif kind == "num":
            out.append(f'<span class="tok-num">{tok}</span>')
        else:
            out.append(tok)
        pos = m.end()
    if pos < len(code):
        out.append(html.escape(code[pos:]))
    return "".join(out)


def render_code_block(code: str, lang: str) -> str:
    lang_label = (lang or "text").strip()
    if lang_label.lower() == "mermaid":
        return (
            '<div class="code-card mermaid-card">'
            '<div class="code-head">'
            '<span class="code-lang">mermaid · ER diagram source</span>'
            '<button type="button" class="copy-btn" data-copy>Copy</button>'
            "</div>"
            f'<pre class="code-pre"><code>{html.escape(code)}</code></pre>'
            '<p class="mermaid-note">Offline viewer: paste this diagram into GitHub or mermaid.live for an interactive graph, or follow the FK Cheat Sheet table below.</p>'
            "</div>"
        )
    highlighted = highlight_code(code, lang_label)
    return (
        '<div class="code-card">'
        '<div class="code-head">'
        f'<span class="code-lang">{html.escape(lang_label)}</span>'
        '<button type="button" class="copy-btn" data-copy>Copy</button>'
        "</div>"
        f'<pre class="code-pre"><code class="lang-{html.escape(lang_label.lower())}">{highlighted}</code></pre>'
        "</div>"
    )


# ── Markdown Parser (Zero External Dependencies) ──

def slugify(text: str) -> str:
    plain = re.sub(r"`([^`]+)`", r"\1", text)
    plain = re.sub(r"<[^>]+>", "", plain)
    plain = re.sub(r"[^a-zA-Z0-9\s-]", "", plain).strip().lower()
    plain = re.sub(r"[\s-]+", "-", plain)
    return plain or "section"


def resolve_link(href: str, current_src_rel: str) -> str:
    """Rewrite internal .md/.sql/.py links (and local file:// links) to generated .html reader pages."""
    if not href or href.startswith(("#", "http://", "https://", "mailto:", "tel:")):
        return href

    from urllib.parse import unquote

    frag = ""
    raw_path = href
    if "#" in raw_path:
        raw_path, frag = raw_path.split("#", 1)
        frag = "#" + frag

    cur_dir = Path(current_src_rel).parent
    if raw_path.startswith("file://"):
        local_abs = unquote(raw_path[len("file://"):])
        resolved = Path(local_abs).resolve()
    else:
        decoded_path = unquote(raw_path)
        resolved = (ROOT / cur_dir / decoded_path).resolve()

    try:
        rel_to_root = resolved.relative_to(ROOT).as_posix()
    except ValueError:
        return href

    if rel_to_root in SOURCE_TO_HTML:
        target_html = ROOT / SOURCE_TO_HTML[rel_to_root]
        rel_href = os.path.relpath(target_html, (ROOT / cur_dir)).replace(os.sep, "/")
        if not rel_href.startswith((".", "/")):
            rel_href = "./" + rel_href
        return url_rel(rel_href) + frag

    # Keep direct HTML / raw asset links URL-encoded cleanly
    if resolved.exists():
        rel_href = os.path.relpath(resolved, (ROOT / cur_dir)).replace(os.sep, "/")
        if not rel_href.startswith((".", "/")):
            rel_href = "./" + rel_href
        return url_rel(rel_href) + frag

    return href


class MarkdownConverter:
    def __init__(self, current_src_rel: str, page_key: str):
        self.current_src_rel = current_src_rel
        self.page_key = page_key
        self.toc: list[tuple[int, str, str]] = []
        self.used_slugs: dict[str, int] = {}
        self.check_idx = 0

    def unique_slug(self, text: str) -> str:
        base = slugify(text)
        n = self.used_slugs.get(base, 0)
        self.used_slugs[base] = n + 1
        return base if n == 0 else f"{base}-{n}"

    def inline(self, text: str) -> str:
        # Stash inline code spans first so formatting doesn't touch them
        code_spans: list[str] = []

        def save_code(m: re.Match[str]) -> str:
            ticks = m.group(1)
            body = m.group(2)
            idx = len(code_spans)
            code_spans.append(f'<code class="inline-code">{html.escape(body)}</code>')
            return f"\x00CODE{idx}\x00"

        s = re.sub(r"(`+)([^`]+?)\1", save_code, text)

        # Preserve harmless inline HTML like <br>, <em>, <strong>, <code>, <b>, <i>
        html_tokens: list[str] = []

        def save_html(m: re.Match[str]) -> str:
            idx = len(html_tokens)
            html_tokens.append(m.group(0))
            return f"\x00HTML{idx}\x00"

        s = re.sub(r"</?(?:br|em|strong|code|b|i|sup|sub|kbd|mark)\b[^>]*>", save_html, s, flags=re.IGNORECASE)

        # Escape remaining raw HTML characters safely
        s = html.escape(s, quote=False)

        # Links: [label](url)
        def repl_link(m: re.Match[str]) -> str:
            label = m.group(1)
            url = html.unescape(m.group(2).strip())
            # Strip optional markdown title
            url = re.split(r'\s+"', url, maxsplit=1)[0].strip()
            final_href = resolve_link(url, self.current_src_rel)
            ext = ' target="_blank" rel="noopener"' if url.startswith(("http://", "https://")) else ""
            return f'<a href="{html.escape(final_href, quote=True)}"{ext}>{label}</a>'

        s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, s)

        # Bold+italic, bold, italic, strikethrough
        s = re.sub(r"\*\*\*([^*]+?)\*\*\*", r"<strong><em>\1</em></strong>", s)
        s = re.sub(r"\*\*([^*]+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"__([^_]+?)__", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<!\w)\*([^*\n]+?)\*(?!\w)", r"<em>\1</em>", s)
        s = re.sub(r"(?<!\w)_([^_\n]+?)_(?!\w)", r"<em>\1</em>", s)
        s = re.sub(r"~~([^~]+?)~~", r"<del>\1</del>", s)

        # Restore stashed HTML & inline code spans
        for i, tok in enumerate(html_tokens):
            s = s.replace(f"\x00HTML{i}\x00", tok)
        for i, tok in enumerate(code_spans):
            s = s.replace(f"\x00CODE{i}\x00", tok)
        return s

    def parse_table(self, lines: list[str]) -> str:
        def split_row(row: str) -> list[str]:
            r = row.strip()
            if r.startswith("|"):
                r = r[1:]
            if r.endswith("|"):
                r = r[:-1]
            # Split on unescaped |
            cells: list[str] = []
            cur: list[str] = []
            in_code = False
            i = 0
            while i < len(r):
                ch = r[i]
                if ch == "`":
                    in_code = not in_code
                    cur.append(ch)
                elif ch == "\\" and i + 1 < len(r) and r[i + 1] == "|":
                    cur.append("|")
                    i += 1
                elif ch == "|" and not in_code:
                    cells.append("".join(cur).strip())
                    cur = []
                else:
                    cur.append(ch)
                i += 1
            cells.append("".join(cur).strip())
            return cells

        headers = split_row(lines[0])
        align_raw = split_row(lines[1])
        aligns: list[str] = []
        for a in align_raw:
            a = a.strip()
            if a.startswith(":") and a.endswith(":"):
                aligns.append("center")
            elif a.endswith(":"):
                aligns.append("right")
            else:
                aligns.append("left")

        ths = "".join(
            f'<th style="text-align:{aligns[i] if i < len(aligns) else "left"}">{self.inline(h)}</th>'
            for i, h in enumerate(headers)
        )
        body_rows: list[str] = []
        for row_line in lines[2:]:
            if not row_line.strip():
                continue
            cells = split_row(row_line)
            tds = "".join(
                f'<td style="text-align:{aligns[i] if i < len(aligns) else "left"}">{self.inline(cells[i] if i < len(cells) else "")}</td>'
                for i in range(len(headers))
            )
            body_rows.append(f"<tr>{tds}</tr>")
        return (
            '<div class="table-wrap">'
            f"<table><thead><tr>{ths}</tr></thead><tbody>{''.join(body_rows)}</tbody></table>"
            "</div>"
        )

    def convert(self, md_text: str, record_toc: bool = True) -> str:
        lines = md_text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
        out: list[str] = []
        i = 0
        n = len(lines)

        while i < n:
            line = lines[i]
            stripped = line.strip()

            # Blank line
            if not stripped:
                i += 1
                continue

            # Fenced code block
            m_fence = re.match(r"^(`{3,})\s*([^\s`]*)\s*$", line)
            if m_fence:
                fence_len = len(m_fence.group(1))
                lang = m_fence.group(2)
                code_lines: list[str] = []
                i += 1
                while i < n and not re.match(rf"^`{{{fence_len},}}\s*$", lines[i]):
                    code_lines.append(lines[i])
                    i += 1
                if i < n:
                    i += 1
                out.append(render_code_block("\n".join(code_lines), lang))
                continue

            # Collapsible <details> block (convert markdown inside recursively!)
            if re.match(r"^<details\b[^>]*>\s*$", stripped, flags=re.IGNORECASE):
                summary_html = "Show Answer"
                inner_lines: list[str] = []
                depth = 1
                i += 1
                while i < n and depth > 0:
                    cur = lines[i]
                    cs = cur.strip()
                    if re.match(r"^<details\b[^>]*>\s*$", cs, flags=re.IGNORECASE):
                        depth += 1
                        inner_lines.append(cur)
                    elif re.match(r"^</details>\s*$", cs, flags=re.IGNORECASE):
                        depth -= 1
                        if depth > 0:
                            inner_lines.append(cur)
                    elif depth == 1 and re.match(r"^<summary\b[^>]*>.*?</summary>\s*$", cs, flags=re.IGNORECASE):
                        ms = re.match(r"^<summary\b[^>]*>(.*?)</summary>\s*$", cs, flags=re.IGNORECASE)
                        if ms:
                            summary_html = self.inline(ms.group(1).strip())
                    else:
                        inner_lines.append(cur)
                    i += 1
                inner_rendered = self.convert("\n".join(inner_lines), record_toc=False)
                out.append(
                    '<details class="answer-card">'
                    f"<summary>{summary_html}</summary>"
                    f'<div class="answer-body">{inner_rendered}</div>'
                    "</details>"
                )
                continue

            # Horizontal rule
            if re.match(r"^(?:---+|===+|\*\*\*+)\s*$", stripped):
                out.append("<hr />")
                i += 1
                continue

            # Heading
            m_hd = re.match(r"^(#{1,6})\s+(.*)$", line)
            if m_hd:
                level = len(m_hd.group(1))
                raw_title = m_hd.group(2).strip()
                slug = self.unique_slug(raw_title)
                if record_toc and level in (2, 3):
                    plain = re.sub(r"`([^`]+)`", r"\1", raw_title)
                    plain = re.sub(r"\*\*([^*]+)\*\*", r"\1", plain)
                    plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", plain)
                    self.toc.append((level, slug, plain))
                out.append(
                    f'<h{level} id="{slug}">{self.inline(raw_title)}'
                    f' <a class="anchor" href="#{slug}" aria-label="Link to section">#</a></h{level}>'
                )
                i += 1
                continue

            # Blockquote
            if line.lstrip().startswith(">"):
                bq_lines: list[str] = []
                while i < n and lines[i].lstrip().startswith(">"):
                    bq_lines.append(re.sub(r"^\s*>\s?", "", lines[i]))
                    i += 1
                bq_inner = self.convert("\n".join(bq_lines), record_toc=False)
                out.append(f'<blockquote class="callout">{bq_inner}</blockquote>')
                continue

            # Table (header + separator row)
            if (
                "|" in line
                and i + 1 < n
                and re.match(r"^\s*\|?(?:\s*:?-+:?\s*\|)+\s*:?-+:?\s*\|?\s*$", lines[i + 1])
            ):
                tbl_lines = [line, lines[i + 1]]
                i += 2
                while i < n and "|" in lines[i] and lines[i].strip():
                    tbl_lines.append(lines[i])
                    i += 1
                out.append(self.parse_table(tbl_lines))
                continue

            # Unordered / Task list
            if re.match(r"^\s*[-*+]\s+", line):
                list_lines: list[str] = []
                is_task = False
                while i < n:
                    cur = lines[i]
                    if re.match(r"^\s*[-*+]\s+", cur):
                        if re.match(r"^\s*[-*+]\s+\[[ xX]\]\s+", cur):
                            is_task = True
                        list_lines.append(cur)
                        i += 1
                    elif cur.startswith("  ") and cur.strip() and list_lines:
                        list_lines[-1] += " " + cur.strip()
                        i += 1
                    else:
                        break
                items_html: list[str] = []
                for li in list_lines:
                    mt = re.match(r"^\s*[-*+]\s+\[([ xX])\]\s+(.*)$", li)
                    if mt:
                        checked = mt.group(1).lower() == "x"
                        cid = f"chk-{self.page_key}-{self.check_idx}"
                        self.check_idx += 1
                        items_html.append(
                            '<li class="task-item">'
                            f'<label><input type="checkbox" class="doc-check" data-check-id="{html.escape(cid)}"'
                            f'{" checked" if checked else ""} />'
                            f'<span>{self.inline(mt.group(2).strip())}</span></label></li>'
                        )
                    else:
                        body = re.sub(r"^\s*[-*+]\s+", "", li).strip()
                        items_html.append(f"<li>{self.inline(body)}</li>")
                cls = ' class="task-list"' if is_task else ""
                out.append(f"<ul{cls}>{''.join(items_html)}</ul>")
                continue

            # Ordered list
            if re.match(r"^\s*\d+\.\s+", line):
                ol_items: list[str] = []
                while i < n:
                    cur = lines[i]
                    if re.match(r"^\s*\d+\.\s+", cur):
                        ol_items.append(re.sub(r"^\s*\d+\.\s+", "", cur).strip())
                        i += 1
                    elif cur.startswith("  ") and cur.strip() and ol_items:
                        ol_items[-1] += " " + cur.strip()
                        i += 1
                    else:
                        break
                items_html = "".join(f"<li>{self.inline(it)}</li>" for it in ol_items)
                out.append(f"<ol>{items_html}</ol>")
                continue

            # Paragraph (collect consecutive plain lines)
            para_lines: list[str] = [line]
            i += 1
            while i < n:
                nxt = lines[i]
                ns = nxt.strip()
                if (
                    not ns
                    or re.match(r"^`{3,}", nxt)
                    or re.match(r"^#{1,6}\s+", nxt)
                    or nxt.lstrip().startswith(">")
                    or re.match(r"^\s*[-*+]\s+", nxt)
                    or re.match(r"^\s*\d+\.\s+", nxt)
                    or re.match(r"^(?:---+|===+|\*\*\*+)\s*$", ns)
                    or re.match(r"^<details\b", ns, flags=re.IGNORECASE)
                ):
                    break
                if (
                    "|" in nxt
                    and i + 1 < n
                    and re.match(r"^\s*\|?(?:\s*:?-+:?\s*\|)+\s*:?-+:?\s*\|?\s*$", lines[i + 1])
                ):
                    break
                para_lines.append(nxt)
                i += 1
            out.append(f"<p>{self.inline(' '.join(p.strip() for p in para_lines))}</p>")

        return "\n".join(out)


# ── Shared OLED CSS + Tiny Interactive JS (Inline, Zero External Deps) ──

READER_CSS = r"""
:root {
  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, Roboto, "Helvetica Neue", Arial, sans-serif;
  --font-mono: "JetBrains Mono", "Fira Code", ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  --radius-sm: 8px;
  --radius-md: 12px;
  --radius-lg: 16px;
  --transition: 0.18s ease;
}

[data-theme="dark"] {
  color-scheme: dark;
  --bg: #000000;
  --bg-card: #15120E;
  --bg-elev: #252019;
  --bg-input: #100E0B;
  --border: #3A3024;
  --border-strong: #59452B;
  --text: #E8DDC8;
  --text-muted: #A69B89;
  --text-faint: #82796B;
  --accent: #C9A66B;
  --accent-hover: #DEC18D;
  --accent-soft: rgba(201, 166, 107, 0.12);
  --accent-border: rgba(201, 166, 107, 0.36);
  --accent-ink: #100E0B;
  --selection-bg: #59452B;
  --header-bg: rgba(0, 0, 0, 0.90);
  --python: #9CA986;
  --python-soft: rgba(156, 169, 134, 0.12);
  --python-border: rgba(156, 169, 134, 0.34);
  --amber: #D1A054;
  --tok-kw: #C9A66B;
  --tok-str: #9CA986;
  --tok-bi: #DEC18D;
  --tok-num: #D1A054;
  --tok-id: #E8DDC8;
  --tok-cm: #82796B;
}

[data-theme="light"] {
  color-scheme: light;
  --bg: #F6F1E7;
  --bg-card: #FCF9F2;
  --bg-elev: #EFE8D9;
  --bg-input: #F3ECE0;
  --border: #D9CEBA;
  --border-strong: #C2B094;
  --text: #1B1611;
  --text-muted: #5C5246;
  --text-faint: #786B5B;
  --accent: #8E6A30;
  --accent-hover: #735422;
  --accent-soft: rgba(142, 106, 48, 0.10);
  --accent-border: rgba(142, 106, 48, 0.30);
  --accent-ink: #FCF9F2;
  --selection-bg: rgba(142, 106, 48, 0.24);
  --header-bg: rgba(246, 241, 231, 0.92);
  --python: #536243;
  --python-soft: rgba(83, 98, 67, 0.10);
  --python-border: rgba(83, 98, 67, 0.30);
  --amber: #9E6822;
  --tok-kw: #8E6A30;
  --tok-str: #536243;
  --tok-bi: #735422;
  --tok-num: #9E6822;
  --tok-id: #1B1611;
  --tok-cm: #786B5B;
}

*, *::before, *::after { box-sizing: border-box; }
::selection { background: var(--selection-bg); color: var(--text); }

html {
  scroll-behavior: smooth;
  scrollbar-color: var(--border-strong) var(--bg);
}
body {
  margin: 0;
  min-height: 100vh;
  background: var(--bg);
  color: var(--text);
  font-family: var(--font-sans);
  font-size: 15.5px;
  line-height: 1.68;
  -webkit-font-smoothing: antialiased;
}

::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 99px; border: 2px solid var(--bg); }
::-webkit-scrollbar-thumb:hover { background: var(--border-strong); }

a { color: var(--accent); text-decoration: none; transition: color var(--transition); }
a:hover { color: var(--accent-hover); text-decoration: underline; }
a:focus-visible, button:focus-visible, summary:focus-visible, input:focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 2px;
}

/* Sticky Top Bar */
.topbar {
  position: sticky;
  top: 0;
  z-index: 40;
  background: var(--header-bg);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border);
}
.topbar-inner {
  max-width: 1180px;
  margin: 0 auto;
  padding: 10px 20px;
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}
.nav-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 5px 11px;
  border-radius: 999px;
  border: 1px solid var(--border);
  background: var(--bg-card);
  color: var(--text-muted);
  font-size: 12.5px;
  font-weight: 500;
  white-space: nowrap;
  text-decoration: none;
  transition: background var(--transition), color var(--transition), border-color var(--transition);
}
.nav-pill:hover {
  background: var(--bg-elev);
  color: var(--text);
  border-color: var(--border-strong);
  text-decoration: none;
}
.nav-pill.home {
  color: var(--accent);
  border-color: var(--accent-border);
  background: var(--accent-soft);
}
.nav-pill.home:hover {
  color: var(--accent-ink);
  background: var(--accent);
  border-color: var(--accent);
}
.nav-pill.active {
  background: var(--accent);
  color: var(--accent-ink);
  border-color: var(--accent);
  font-weight: 600;
}
.nav-pill.py.active {
  background: var(--python);
  color: var(--accent-ink);
  border-color: var(--python);
}
.day-strip {
  display: flex;
  align-items: center;
  gap: 5px;
  overflow-x: auto;
  scrollbar-width: none;
  flex: 1;
  min-width: 180px;
}
.day-strip::-webkit-scrollbar { display: none; }
.topbar-right {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-left: auto;
}
.icon-btn {
  width: 34px;
  height: 34px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border);
  background: var(--bg-card);
  color: var(--accent);
  cursor: pointer;
  transition: background var(--transition), border-color var(--transition);
}
.icon-btn:hover { background: var(--bg-elev); border-color: var(--accent-border); }

/* Main Layout */
.layout {
  max-width: 1180px;
  margin: 0 auto;
  padding: 26px 20px 64px;
  display: grid;
  grid-template-columns: minmax(0, 1fr) 248px;
  gap: 28px;
  align-items: start;
}
.layout.no-toc {
  grid-template-columns: minmax(0, 1fr);
  max-width: 960px;
}

.article-shell {
  min-width: 0;
}
.meta-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  flex-wrap: wrap;
  margin-bottom: 18px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--border);
  font-size: 12.5px;
  color: var(--text-muted);
}
.crumbs { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
.crumbs .sep { color: var(--text-faint); }
.file-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 2px 9px;
  border-radius: 999px;
  background: var(--bg-elev);
  border: 1px solid var(--border);
  color: var(--text-muted);
  font-family: var(--font-mono);
  font-size: 11.5px;
}

/* Folder File Strip */
.folder-strip {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 22px;
  padding: 12px;
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
}
.folder-file {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 5px 10px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border);
  background: var(--bg-input);
  color: var(--text-muted);
  font-family: var(--font-mono);
  font-size: 12px;
  text-decoration: none;
  transition: background var(--transition), border-color var(--transition), color var(--transition);
}
.folder-file:hover {
  background: var(--bg-elev);
  border-color: var(--border-strong);
  color: var(--text);
  text-decoration: none;
}
.folder-file.current {
  background: var(--accent-soft);
  border-color: var(--accent-border);
  color: var(--accent);
  font-weight: 600;
}

/* Typography inside rendered article */
.doc h1 {
  font-size: clamp(1.55rem, 2.8vw, 2rem);
  font-weight: 600;
  line-height: 1.25;
  letter-spacing: -0.02em;
  color: var(--text);
  margin: 0 0 14px;
}
.doc h2 {
  font-size: 1.28rem;
  font-weight: 600;
  color: var(--text);
  margin: 30px 0 12px;
  padding-bottom: 6px;
  border-bottom: 1px solid var(--border);
  scroll-margin-top: 76px;
}
.doc h3 {
  font-size: 1.08rem;
  font-weight: 600;
  color: var(--accent);
  margin: 22px 0 8px;
  scroll-margin-top: 76px;
}
.doc h4, .doc h5, .doc h6 {
  font-size: 0.96rem;
  font-weight: 600;
  color: var(--text);
  margin: 16px 0 6px;
  scroll-margin-top: 76px;
}
.doc p { margin: 0 0 12px; color: var(--text); }
.doc strong { color: var(--text); font-weight: 600; }
.doc em { color: var(--text-muted); }
.doc hr {
  border: none;
  border-top: 1px solid var(--border);
  margin: 26px 0;
}
.anchor {
  opacity: 0;
  color: var(--text-faint);
  font-weight: 400;
  font-size: 0.85em;
  text-decoration: none;
  margin-left: 4px;
  transition: opacity var(--transition);
}
h1:hover .anchor, h2:hover .anchor, h3:hover .anchor, h4:hover .anchor { opacity: 1; }

.inline-code {
  font-family: var(--font-mono);
  font-size: 0.87em;
  padding: 2px 6px;
  border-radius: 5px;
  background: var(--bg-elev);
  border: 1px solid var(--border);
  color: var(--accent-hover);
}

/* Lists & interactive task checkboxes */
.doc ul, .doc ol { margin: 0 0 14px; padding-left: 22px; }
.doc li { margin-bottom: 6px; color: var(--text); }
.doc li::marker { color: var(--accent); }
.doc ul.task-list { list-style: none; padding-left: 4px; }
.task-item label {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  padding: 8px 12px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border);
  background: var(--bg-card);
  cursor: pointer;
  transition: background var(--transition), border-color var(--transition);
}
.task-item label:hover { background: var(--bg-elev); border-color: var(--border-strong); }
.task-item input[type="checkbox"] {
  appearance: none;
  -webkit-appearance: none;
  flex-shrink: 0;
  width: 17px;
  height: 17px;
  margin-top: 3px;
  border: 1.5px solid var(--border-strong);
  border-radius: 4px;
  background: var(--bg-input);
  cursor: pointer;
  position: relative;
  transition: background var(--transition), border-color var(--transition);
}
.task-item input[type="checkbox"]:checked {
  background: var(--accent);
  border-color: var(--accent);
}
.task-item input[type="checkbox"]:checked::after {
  content: "";
  position: absolute;
  left: 4.5px;
  top: 1.5px;
  width: 5px;
  height: 9px;
  border: solid var(--accent-ink);
  border-width: 0 2px 2px 0;
  transform: rotate(45deg);
}
.task-item input[type="checkbox"]:checked + span {
  color: var(--text-faint);
  text-decoration: line-through;
}

/* Callouts */
.callout {
  margin: 14px 0 18px;
  padding: 12px 16px;
  border-left: 3px solid var(--accent);
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
  background: var(--bg-card);
  border-top: 1px solid var(--border);
  border-right: 1px solid var(--border);
  border-bottom: 1px solid var(--border);
  color: var(--text-muted);
}
.callout p:last-child { margin-bottom: 0; }

/* Tables */
.table-wrap {
  width: 100%;
  overflow-x: auto;
  margin: 14px 0 20px;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  background: var(--bg-card);
}
table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13.8px;
}
thead th {
  background: var(--bg-elev);
  color: var(--accent);
  font-weight: 600;
  padding: 10px 12px;
  border-bottom: 1px solid var(--border);
  white-space: nowrap;
}
tbody td {
  padding: 9px 12px;
  border-bottom: 1px solid var(--border);
  color: var(--text);
  vertical-align: top;
}
tbody tr:last-child td { border-bottom: none; }
tbody tr:hover td { background: rgba(201, 166, 107, 0.04); }

/* Code Cards */
.code-card {
  margin: 14px 0 18px;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  background: var(--bg-input);
  overflow: hidden;
}
.code-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 7px 12px;
  background: var(--bg-card);
  border-bottom: 1px solid var(--border);
}
.code-lang {
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: var(--text-faint);
}
.copy-btn {
  padding: 3px 10px;
  border-radius: 6px;
  border: 1px solid var(--border);
  background: var(--bg-elev);
  color: var(--text-muted);
  font-family: var(--font-sans);
  font-size: 11.5px;
  cursor: pointer;
  transition: background var(--transition), color var(--transition), border-color var(--transition);
}
.copy-btn:hover {
  border-color: var(--accent-border);
  color: var(--accent);
}
.copy-btn.copied {
  background: var(--accent);
  color: var(--accent-ink);
  border-color: var(--accent);
}
.code-pre {
  margin: 0;
  padding: 14px 16px;
  overflow-x: auto;
  font-family: var(--font-mono);
  font-size: 13px;
  line-height: 1.58;
  color: var(--text);
  tab-size: 4;
}
.mermaid-note {
  margin: 0;
  padding: 9px 14px;
  border-top: 1px solid var(--border);
  background: var(--bg-card);
  font-size: 12px;
  color: var(--text-muted);
}
.tok-kw { color: var(--tok-kw); font-weight: 500; }
.tok-str { color: var(--tok-str); }
.tok-bi { color: var(--tok-bi); }
.tok-num { color: var(--tok-num); }
.tok-id { color: var(--tok-id); }
.tok-cm { color: var(--tok-cm); font-style: italic; }

/* Collapsible Show Answer Cards */
details.answer-card {
  margin: 12px 0 18px;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  background: var(--bg-card);
  overflow: hidden;
  transition: border-color var(--transition);
}
details.answer-card[open] {
  border-color: var(--accent-border);
}
details.answer-card > summary {
  list-style: none;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  padding: 11px 16px;
  background: var(--bg-elev);
  color: var(--accent);
  font-weight: 500;
  font-size: 14px;
  cursor: pointer;
  user-select: none;
  transition: background var(--transition), color var(--transition);
}
details.answer-card > summary::-webkit-details-marker { display: none; }
details.answer-card > summary:hover { color: var(--accent-hover); }
details.answer-card > summary::after {
  content: "+";
  font-family: var(--font-mono);
  font-size: 16px;
  color: var(--accent);
  line-height: 1;
}
details.answer-card[open] > summary::after { content: "\2212"; }
details.answer-card[open] > summary {
  border-bottom: 1px solid var(--border);
}
.answer-body {
  padding: 14px 16px 6px;
}

/* Raw Code Viewer Header */
.raw-actions {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}
.btn-accent {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--accent);
  background: var(--accent);
  color: var(--accent-ink);
  font-size: 12.5px;
  font-weight: 600;
  text-decoration: none;
  cursor: pointer;
  transition: background var(--transition);
}
.btn-accent:hover {
  background: var(--accent-hover);
  border-color: var(--accent-hover);
  color: var(--accent-ink);
  text-decoration: none;
}

/* Prev / Next Footer */
.pager {
  margin-top: 36px;
  padding-top: 20px;
  border-top: 1px solid var(--border);
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
}
.pager-card {
  display: flex;
  flex-direction: column;
  gap: 3px;
  padding: 12px 14px;
  border-radius: var(--radius-md);
  border: 1px solid var(--border);
  background: var(--bg-card);
  color: var(--text);
  text-decoration: none;
  transition: background var(--transition), border-color var(--transition);
}
.pager-card:hover {
  background: var(--bg-elev);
  border-color: var(--accent-border);
  text-decoration: none;
}
.pager-card.next { text-align: right; }
.pager-label { font-size: 11px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--text-faint); }
.pager-title { font-size: 13.5px; font-weight: 500; color: var(--accent); word-break: break-word; }

/* TOC Sidebar */
.toc {
  position: sticky;
  top: 74px;
  padding: 14px 16px;
  border-radius: var(--radius-md);
  border: 1px solid var(--border);
  background: var(--bg-card);
  max-height: calc(100vh - 96px);
  overflow-y: auto;
}
.toc-title {
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--text-faint);
  margin: 0 0 10px;
}
.toc ul { list-style: none; margin: 0; padding: 0; }
.toc li { margin-bottom: 5px; line-height: 1.35; }
.toc li.lvl-3 { padding-left: 12px; }
.toc a {
  font-size: 12.5px;
  color: var(--text-muted);
  text-decoration: none;
}
.toc a:hover { color: var(--accent); text-decoration: none; }

@media (max-width: 960px) {
  .layout { grid-template-columns: minmax(0, 1fr); }
  .toc { position: static; max-height: none; order: -1; }
}
@media (max-width: 600px) {
  .layout { padding: 18px 14px 48px; }
  .topbar-inner { padding: 8px 12px; }
  .pager { grid-template-columns: minmax(0, 1fr); }
  .pager-card.next { text-align: left; }
}
"""

READER_JS = r"""
(() => {
  const TRACKER_KEY = "mysql_python_sprint_tracker_v1";
  const DOC_CHECK_KEY = "mysql_python_doc_checks_v1";

  function readTheme() {
    try {
      const raw = localStorage.getItem(TRACKER_KEY);
      if (raw) {
        const parsed = JSON.parse(raw);
        if (parsed && (parsed.theme === "light" || parsed.theme === "dark")) return parsed.theme;
      }
    } catch (_) {}
    return "dark";
  }

  function applyTheme(t) {
    document.documentElement.setAttribute("data-theme", t);
    const sun = document.getElementById("themeIconSun");
    const moon = document.getElementById("themeIconMoon");
    if (sun && moon) {
      sun.style.display = t === "dark" ? "none" : "block";
      moon.style.display = t === "dark" ? "block" : "none";
    }
  }

  function saveTheme(t) {
    try {
      const raw = localStorage.getItem(TRACKER_KEY);
      const parsed = raw ? JSON.parse(raw) : {};
      parsed.theme = t;
      localStorage.setItem(TRACKER_KEY, JSON.stringify(parsed));
    } catch (_) {}
  }

  applyTheme(readTheme());

  const toggleBtn = document.getElementById("themeToggle");
  if (toggleBtn) {
    toggleBtn.addEventListener("click", () => {
      const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      applyTheme(next);
      saveTheme(next);
    });
  }

  // Copy buttons
  document.querySelectorAll("[data-copy]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const card = btn.closest(".code-card");
      const codeEl = card ? card.querySelector("pre code") : null;
      if (!codeEl) return;
      const text = codeEl.textContent || "";
      const done = () => {
        const orig = btn.textContent;
        btn.textContent = "Copied";
        btn.classList.add("copied");
        setTimeout(() => {
          btn.textContent = orig;
          btn.classList.remove("copied");
        }, 1400);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done).catch(() => fallbackCopy(text, done));
      } else {
        fallbackCopy(text, done);
      }
    });
  });

  function fallbackCopy(text, cb) {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); } catch (_) {}
    document.body.removeChild(ta);
    cb();
  }

  // Interactive doc checklist persistence
  let checks = {};
  try {
    const raw = localStorage.getItem(DOC_CHECK_KEY);
    checks = raw ? JSON.parse(raw) : {};
  } catch (_) {}

  document.querySelectorAll(".doc-check").forEach((inp) => {
    const id = inp.getAttribute("data-check-id");
    if (id && Object.prototype.hasOwnProperty.call(checks, id)) {
      inp.checked = !!checks[id];
    }
    inp.addEventListener("change", () => {
      if (!id) return;
      checks[id] = inp.checked;
      try { localStorage.setItem(DOC_CHECK_KEY, JSON.stringify(checks)); } catch (_) {}
    });
  });
})();
"""


def build_topbar(current_out_rel: str, current_day: int | None, raw_href: str) -> str:
    cur_dir = Path(current_out_rel).parent

    def rel_to(target_out_rel: str) -> str:
        r = os.path.relpath(ROOT / target_out_rel, ROOT / cur_dir).replace(os.sep, "/")
        if not r.startswith((".", "/")):
            r = "./" + r
        return url_rel(r)

    tracker_href = rel_to("study_tracker.html")
    guide_href = rel_to("README_START_HERE.html")
    guide_active = " active" if current_out_rel == "README_START_HERE.html" else ""

    day_pills: list[str] = []
    for dnum, meta in DAY_FOLDERS.items():
        d_href = rel_to(f"{meta['folder']}/START_HERE_TODAY.html")
        cls = "nav-pill"
        if meta["track"] == "python":
            cls += " py"
        if current_day == dnum:
            cls += " active"
        day_pills.append(f'<a class="{cls}" href="{d_href}">{meta["label"]}</a>')

    return (
        '<header class="topbar"><div class="topbar-inner">'
        f'<a class="nav-pill home" href="{tracker_href}">&#8592; Tracker</a>'
        f'<a class="nav-pill{guide_active}" href="{guide_href}">Start Guide</a>'
        f'<nav class="day-strip" aria-label="Day switcher">{"".join(day_pills)}</nav>'
        '<div class="topbar-right">'
        f'<a class="nav-pill" href="{html.escape(raw_href, quote=True)}" target="_blank" rel="noopener">Raw File</a>'
        '<button type="button" class="icon-btn" id="themeToggle" title="Toggle dark/light theme" aria-label="Toggle dark/light theme">'
        '<svg id="themeIconSun" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="display:none;"><circle cx="12" cy="12" r="5"/><path d="M12 1v2M12 21v2M4.22 4.22l1.42 1.42M18.36 18.36l1.42 1.42M1 12h2M21 12h2M4.22 19.78l1.42-1.42M18.36 5.64l1.42-1.42"/></svg>'
        '<svg id="themeIconMoon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>'
        "</button>"
        "</div></div></header>"
    )


def build_folder_strip(current_src_rel: str, current_day: int | None) -> str:
    if current_day is None:
        return ""
    meta = DAY_FOLDERS[current_day]
    cur_name = Path(current_src_rel).name
    pills: list[str] = []
    for fname in meta["files"]:
        out_name = output_name_for(fname)
        cls = "folder-file current" if fname == cur_name else "folder-file"
        pills.append(f'<a class="{cls}" href="./{url_rel(out_name)}">{html.escape(fname)}</a>')
    return f'<div class="folder-strip" aria-label="{meta["folder"]} files">{"".join(pills)}</div>'


def build_pager(current_src_rel: str, current_day: int | None) -> str:
    prev_item: tuple[str, str] | None = None
    next_item: tuple[str, str] | None = None
    cur_dir = Path(current_src_rel).parent

    def rel_out(target_out_rel: str) -> str:
        r = os.path.relpath(ROOT / target_out_rel, ROOT / cur_dir).replace(os.sep, "/")
        if not r.startswith((".", "/")):
            r = "./" + r
        return url_rel(r)

    if current_day is not None:
        meta = DAY_FOLDERS[current_day]
        files = meta["files"]
        cur_name = Path(current_src_rel).name
        idx = files.index(cur_name)
        if idx > 0:
            pf = files[idx - 1]
            prev_item = (f"Previous in {meta['label']}", pf, rel_out(f"{meta['folder']}/{output_name_for(pf)}"))
        elif current_day > 1:
            pmeta = DAY_FOLDERS[current_day - 1]
            pf = pmeta["files"][-1]
            prev_item = (f"Back to {pmeta['label']}", pf, rel_out(f"{pmeta['folder']}/{output_name_for(pf)}"))
        else:
            prev_item = ("Overview", "README_START_HERE.md", rel_out("README_START_HERE.html"))

        if idx < len(files) - 1:
            nf = files[idx + 1]
            next_item = (f"Next in {meta['label']}", nf, rel_out(f"{meta['folder']}/{output_name_for(nf)}"))
        elif current_day < 7:
            nmeta = DAY_FOLDERS[current_day + 1]
            next_item = (f"Start {nmeta['label']}", "START_HERE_TODAY.md", rel_out(f"{nmeta['folder']}/START_HERE_TODAY.html"))
        else:
            next_item = ("All Done", "Open Study Tracker", rel_out("study_tracker.html"))
    else:
        # Root files pager
        if current_src_rel == "README_START_HERE.md":
            prev_item = ("Dashboard", "study_tracker.html", rel_out("study_tracker.html"))
            next_item = ("Start Day 1", "Day 1/START_HERE_TODAY.md", rel_out("Day 1/START_HERE_TODAY.html"))
        else:
            prev_item = ("Start Guide", "README_START_HERE.md", rel_out("README_START_HERE.html"))
            next_item = ("Dashboard", "study_tracker.html", rel_out("study_tracker.html"))

    parts: list[str] = []
    if prev_item:
        parts.append(
            f'<a class="pager-card prev" href="{prev_item[2]}">'
            f'<span class="pager-label">&#8592; {html.escape(prev_item[0])}</span>'
            f'<span class="pager-title">{html.escape(prev_item[1])}</span></a>'
        )
    else:
        parts.append("<div></div>")
    if next_item:
        parts.append(
            f'<a class="pager-card next" href="{next_item[2]}">'
            f'<span class="pager-label">{html.escape(next_item[0])} &#8594;</span>'
            f'<span class="pager-title">{html.escape(next_item[1])}</span></a>'
        )
    return f'<nav class="pager" aria-label="Page navigation">{"".join(parts)}</nav>'


def render_page(
    title: str,
    src_rel: str,
    out_rel: str,
    day_num: int | None,
    body_html: str,
    toc: list[tuple[int, str, str]],
) -> str:
    cur_dir = Path(out_rel).parent
    raw_href = "./" + url_rel(Path(src_rel).name)
    tracker_href = os.path.relpath(ROOT / "study_tracker.html", ROOT / cur_dir).replace(os.sep, "/")
    if not tracker_href.startswith((".", "/")):
        tracker_href = "./" + tracker_href
    tracker_href = url_rel(tracker_href)

    crumb_parts = [f'<a href="{tracker_href}">Tracker</a>']
    if day_num is not None:
        dmeta = DAY_FOLDERS[day_num]
        crumb_parts.append('<span class="sep">/</span>')
        crumb_parts.append(f'<a href="./START_HERE_TODAY.html">{html.escape(dmeta["folder"])}</a>')
    crumb_parts.append('<span class="sep">/</span>')
    crumb_parts.append(f'<span>{html.escape(Path(src_rel).name)}</span>')

    toc_html = ""
    layout_cls = "layout no-toc"
    if len(toc) >= 3:
        layout_cls = "layout"
        lis = "".join(
            f'<li class="lvl-{lvl}"><a href="#{html.escape(slug)}">{html.escape(lbl)}</a></li>'
            for lvl, slug, lbl in toc
        )
        toc_html = f'<aside class="toc" aria-label="On this page"><p class="toc-title">On this page</p><ul>{lis}</ul></aside>'

    topbar = build_topbar(out_rel, day_num, raw_href)
    folder_strip = build_folder_strip(src_rel, day_num)
    pager = build_pager(src_rel, day_num)

    return f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{html.escape(title)} — MySQL &amp; Python Prep</title>
<style>{READER_CSS}</style>
</head>
<body>
{topbar}
<div class="{layout_cls}">
  <main class="article-shell">
    <div class="meta-bar">
      <div class="crumbs">{''.join(crumb_parts)}</div>
      <span class="file-badge">{html.escape(src_rel)}</span>
    </div>
    {folder_strip}
    <article class="doc">
      {body_html}
    </article>
    {pager}
  </main>
  {toc_html}
</div>
<script>{READER_JS}</script>
</body>
</html>
"""


def build_reader_pages() -> list[str]:
    generated: list[str] = []
    for src, src_rel, out_rel, day_num in ALL_TARGETS:
        content = src.read_text(encoding="utf-8")
        page_key = re.sub(r"[^a-zA-Z0-9]+", "_", src_rel).strip("_").lower()

        if src.suffix == ".md":
            conv = MarkdownConverter(src_rel, page_key)
            body_html = conv.convert(content)
            # Use first H1 for page title if present
            m_h1 = re.search(r"^#\s+(.+)$", content, flags=re.MULTILINE)
            title = re.sub(r"`([^`]+)`", r"\1", m_h1.group(1).strip()) if m_h1 else src.name
            toc = conv.toc
        elif src.suffix in (".sql", ".py"):
            lang = "sql" if src.suffix == ".sql" else "python"
            line_count = len(content.splitlines())
            raw_name = src.name
            desc = (
                "MySQL 8.0 DDL &amp; reconciled seed script (25 tables). Download or copy to run in MySQL Workbench / CLI."
                if lang == "sql"
                else f"Runnable Python 3 script. Download or run <code>python3 \"{html.escape(src_rel)}\"</code> in your terminal."
            )
            body_html = (
                f"<h1>{html.escape(raw_name)}</h1>"
                f"<p>{desc}</p>"
                '<div class="raw-actions" style="margin-bottom:14px;">'
                f'<a class="btn-accent" href="./{url_rel(raw_name)}" download>Download {html.escape(raw_name)}</a>'
                f'<span class="file-badge">{line_count} lines · {lang.upper()}</span>'
                "</div>"
                + render_code_block(content, lang)
            )
            title = raw_name
            toc = []
        else:
            continue

        out_path = ROOT / out_rel
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(render_page(title, src_rel, out_rel, day_num, body_html, toc), encoding="utf-8")
        generated.append(out_rel)
    return generated


def write_index_html() -> None:
    index_html = """<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<meta http-equiv="refresh" content="0; url=./study_tracker.html" />
<title>MySQL &amp; Python Interview Prep Tracker</title>
<style>
  html, body {
    margin: 0;
    min-height: 100vh;
    background: #000000;
    color: #E8DDC8;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, Roboto, "Helvetica Neue", Arial, sans-serif;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 24px;
  }
  .box {
    max-width: 420px;
    padding: 28px 32px;
    background: #15120E;
    border: 1px solid #3A3024;
    border-radius: 16px;
  }
  h1 { margin: 0 0 8px; font-size: 1.25rem; font-weight: 600; }
  p { margin: 0 0 18px; color: #A69B89; font-size: 14px; }
  a {
    display: inline-block;
    padding: 9px 18px;
    border-radius: 8px;
    background: #C9A66B;
    color: #100E0B;
    font-weight: 600;
    font-size: 14px;
    text-decoration: none;
  }
  a:hover { background: #DEC18D; }
</style>
<script>window.location.replace("./study_tracker.html");</script>
</head>
<body>
  <div class="box">
    <h1>MySQL &amp; Python Interview Prep</h1>
    <p>Opening your OLED study tracker&hellip;</p>
    <a href="./study_tracker.html">Open Study Tracker</a>
  </div>
</body>
</html>
"""
    (ROOT / "index.html").write_text(index_html, encoding="utf-8")


def main() -> None:
    pages = build_reader_pages()
    write_index_html()
    print(f"Generated {len(pages)} OLED reader HTML pages + root index.html")
    for p in pages:
        print(f"  - {p}")


if __name__ == "__main__":
    main()
