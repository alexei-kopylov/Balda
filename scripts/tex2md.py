#!/usr/bin/env python3
"""Generate a mobile-friendly GitHub Flavored Markdown README.md
from src/balda.tex and src/references.bib."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
TEX_PATH = ROOT / "src" / "balda.tex"
BIB_PATH = ROOT / "src" / "references.bib"
OUT_PATH = ROOT / "README.md"


def math_to_unicode(expr: str) -> str:
    """Convert inline LaTeX math used in this paper into clean Unicode/HTML for GFM."""
    expr = expr.strip()
    exact_map = {
        r"2^{\Omega((\log m)^{4/3})}": "2<sup>Ω((log <i>m</i>)<sup>4/3</sup>)</sup>",
        r"\langle n, n, n \rangle": "⟨<i>n</i>, <i>n</i>, <i>n</i>⟩",
        r"V = 1 + V": "<i>V</i> = 1 + <i>V</i>",
        r"\operatorname{Re} s > 7/8": "Re <i>s</i> > 7/8",
        r"\omega = 9/4": "<i>ω</i> = 9/4",
        r"\omega": "<i>ω</i>",
        r"\varepsilon": "<i>ε</i>",
        r"\approx 17.4": "≈ 17.4",
    }
    if expr in exact_map:
        return exact_map[expr]

    s = expr
    s = re.sub(r"\\mathrm\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\operatorname\{([^}]*)\}", r"\1", s)
    s = s.replace(r"\neq", "≠")
    s = s.replace(r"\approx", "≈")
    s = s.replace(r"\omega", "<i>ω</i>")
    s = s.replace(r"\varepsilon", "<i>ε</i>")
    s = s.replace(r"\Omega", "Ω")
    s = s.replace(r"\langle", "⟨").replace(r"\rangle", "⟩")
    return s


def latex_to_unicode(text: str) -> str:
    """Convert common LaTeX accents, dashes, quotes, and inline macros to GFM."""
    # Convert inline math spans to clean Unicode/HTML and protect them from brace stripping
    math_spans = []

    def stash_math(m: re.Match) -> str:
        math_spans.append(math_to_unicode(m.group(1)))
        return f"\x00MATH{len(math_spans) - 1}\x00"

    text = re.sub(r"\$([^$]+)\$", stash_math, text)

    # \href{url}{label} -> [label](url)
    def repl_href(m: re.Match) -> str:
        url, label = m.group(1), latex_to_unicode(m.group(2))
        return f"[{label}]({url})"

    text = re.sub(r"\\href\{([^}]*)\}\{((?:[^{}]|\{[^{}]*\})*)\}", repl_href, text)

    # \hyperref[label]{text} -> [text](#app-song)
    text = re.sub(
        r"\\hyperref\[app:song\]\{([^}]*)\}",
        r"[\1](#приложение-a-песня-балды)",
        text,
    )

    # Formatting macros
    text = re.sub(r"\\texttt\{([^}]*)\}", r"`\1`", text)
    text = re.sub(r"\\textbf\{([^}]*)\}", r"**\1**", text)
    text = re.sub(r"\\(?:emph|textit)\{([^}]*)\}", r"*\1*", text)
    text = text.replace(r"\protect", "")
    text = re.sub(r"\\ref\{app:song\}", "[A](#приложение-a-песня-балды)", text)

    # Accents and special symbols
    accent_map = [
        (r'{\"o}', "ö"), (r'\"o', "ö"),
        (r'{\"u}', "ü"), (r'\"u', "ü"),
        (r'{\"U}', "Ü"), (r'\"U', "Ü"),
        (r"{\'e}", "é"), (r"\'e", "é"),
        (r"{\'E}", "É"), (r"\'E", "É"),
        (r"{\'е}", "е́"), (r"\'е", "е́"),
        (r"{\c{c}}", "ç"),
        (r"\&", "&"),
        (r"\dots", "…"),
        (r"\,", "\u202f"),
        (r"\ ", " "),
    ]
    for src, dst in accent_map:
        text = text.replace(src, dst)

    # Dashes and non-breaking spaces
    text = text.replace("~---", " —")
    text = text.replace("---~", "— ")
    text = text.replace("---", "—")
    text = text.replace("--", "–")
    text = text.replace("~", " ")

    # Quotes
    text = text.replace("``", "“").replace("''", "”")

    # Remove leftover outer braces used for BibTeX case protection
    text = re.sub(r"\{([^{}]+)\}", r"\1", text)
    text = re.sub(r"\{([^{}]+)\}", r"\1", text)

    # Restore math spans
    for idx, span in enumerate(math_spans):
        text = text.replace(f"\x00MATH{idx}\x00", span)

    return text


def parse_bib(bib_text: str) -> list[dict]:
    """Parse src/references.bib entries in a lightweight, deterministic way."""
    entries = []
    # Split on top-level @type{key,
    blocks = re.split(r"(?m)^(?=@\w+\{)", bib_text)
    for block in blocks:
        block = block.strip()
        if not block.startswith("@"):
            continue
        m_head = re.match(r"@(\w+)\{([^,]+),", block)
        if not m_head:
            continue
        entry_type, key = m_head.group(1).lower(), m_head.group(2).strip()
        fields: dict[str, str] = {"_type": entry_type, "_key": key}
        body = block[m_head.end():].rsplit("}", 1)[0]

        # Parse field = {value} or field = bareword
        i = 0
        n = len(body)
        while i < n:
            while i < n and body[i] in " \t\r\n,":
                i += 1
            if i >= n:
                break
            m_name = re.match(r"([A-Za-z_]+)\s*=\s*", body[i:])
            if not m_name:
                break
            fname = m_name.group(1).lower()
            i += m_name.end()
            if i < n and body[i] == "{":
                depth = 0
                start = i + 1
                while i < n:
                    if body[i] == "{":
                        depth += 1
                    elif body[i] == "}":
                        depth -= 1
                        if depth == 0:
                            val = body[start:i]
                            i += 1
                            break
                    i += 1
            else:
                m_val = re.match(r"([^,\n]+)", body[i:])
                val = m_val.group(1).strip() if m_val else ""
                i += len(val)
            fields[fname] = val.strip()
        entries.append(fields)
    return entries


MONTH_MAP = {
    "jan": "Jan.", "feb": "Feb.", "mar": "Mar.", "apr": "Apr.",
    "may": "May", "jun": "June", "jul": "July", "aug": "Aug.",
    "sep": "Sept.", "oct": "Oct.", "nov": "Nov.", "dec": "Dec.",
}


def format_authors(raw: str, is_editor: bool = False) -> str:
    if raw.startswith("{") and raw.endswith("}"):
        return latex_to_unicode(raw[1:-1])
    parts = [p.strip() for p in re.split(r"\s+and\s+", raw)]
    formatted = []
    for p in parts:
        if p.startswith("{") and p.endswith("}"):
            formatted.append(latex_to_unicode(p[1:-1]))
            continue
        if "," in p:
            last, first = [x.strip() for x in p.split(",", 1)]
            init_parts = []
            for tok in first.split():
                if not tok:
                    continue
                if "-" in tok:
                    init_parts.append("-".join(f"{sub[0]}." for sub in tok.split("-") if sub))
                elif tok.endswith("."):
                    init_parts.append(tok)
                else:
                    init_parts.append(f"{tok[0]}.")
            initials = " ".join(init_parts)
            formatted.append(latex_to_unicode(f"{initials} {last}"))
        else:
            formatted.append(latex_to_unicode(p))
    if len(formatted) > 4:
        res = f"{formatted[0]} et al."
    elif len(formatted) == 2:
        res = f"{formatted[0]} and {formatted[1]}"
    elif len(formatted) > 2:
        res = ", ".join(formatted[:-1]) + f", and {formatted[-1]}"
    else:
        res = formatted[0] if formatted else ""
    if is_editor:
        res += ", eds."
    return res


def format_bib_entry(e: dict) -> str:
    label = e.get("shorthand", e["_key"])
    key = e["_key"]
    lang = e.get("langid", "english")

    if "author" in e:
        who = format_authors(e["author"])
    elif "editor" in e:
        who = format_authors(e["editor"], is_editor=True)
    else:
        who = ""

    title = latex_to_unicode(e.get("title", ""))
    link = f"https://doi.org/{e['doi']}" if "doi" in e else e.get("url", "")
    title_md = f"[*{title}*]({link})" if link else f"*{title}*"

    chunks = []
    if who:
        chunks.append(who if who.endswith(".") else who + ".")
    chunks.append(title_md + ".")

    etype = e["_type"]
    if etype == "article":
        j = latex_to_unicode(e.get("journaltitle", ""))
        vol = e.get("volume", "")
        num = e.get("number", "")
        pages = latex_to_unicode(e.get("pages", ""))
        year = e.get("year", "")
        in_word = "В" if lang == "russian" else "In"
        p_word = "с." if lang == "russian" else "pp."
        vol_str = f" {vol}" + (f".{num}" if num else "") if vol else ""
        yr_str = f" ({year})" if year else ""
        pg_str = f", {p_word} {pages}" if pages else ""
        chunks.append(f"{in_word}: *{j}*{vol_str}{yr_str}{pg_str}.")
    elif etype in ("inproceedings", "incollection"):
        bt = latex_to_unicode(e.get("booktitle", ""))
        series = latex_to_unicode(e.get("series", ""))
        vol = e.get("volume", "")
        pub = latex_to_unicode(e.get("publisher", ""))
        year = e.get("year", "")
        pages = latex_to_unicode(e.get("pages", ""))
        detail = f"In: *{bt}*."
        if vol and series:
            detail += f" Vol. {vol}. {series}."
        tail = ", ".join(x for x in [pub, year] if x)
        if pages:
            tail = f"{tail}, pp. {pages}" if tail else f"pp. {pages}"
        if tail:
            detail += f" {tail}."
        chunks.append(detail)
    elif etype == "book":
        vol = e.get("volume", "")
        series = latex_to_unicode(e.get("series", ""))
        pub = latex_to_unicode(e.get("publisher", ""))
        year = e.get("year", "")
        note = latex_to_unicode(e.get("note", ""))
        if vol:
            chunks.append(f"Vol. {vol}.")
        if series:
            chunks.append(f"{series}.")
        if note:
            chunks.append(f"{note}.")
        tail = ", ".join(x for x in [pub, year] if x)
        if tail:
            chunks.append(f"{tail}.")
    else:
        how = latex_to_unicode(e.get("howpublished", ""))
        note = latex_to_unicode(e.get("note", ""))
        inst = latex_to_unicode(e.get("institution", ""))
        loc = latex_to_unicode(e.get("location", ""))
        month = MONTH_MAP.get(e.get("month", "").lower(), e.get("month", ""))
        year = e.get("year", "")
        if how:
            chunks.append(f"{how}.")
        if note:
            chunks.append(f"{note}.")
        date_str = " ".join(x for x in [month, year] if x)
        tail = ", ".join(x for x in [inst, loc, date_str] if x)
        if tail:
            chunks.append(f"{tail}.")

    body = " ".join(chunks)
    return f'<a id="ref-{key}"></a>**[{label}]** {body}'


def extract_braced(text: str, macro: str) -> str:
    idx = text.find(macro + "{")
    if idx == -1:
        return ""
    i = idx + len(macro) + 1
    depth = 1
    start = i
    while i < len(text) and depth > 0:
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
        i += 1
    return text[start : i - 1]


def main() -> None:
    tex = TEX_PATH.read_text(encoding="utf-8")
    bib_entries = parse_bib(BIB_PATH.read_text(encoding="utf-8"))

    # Sort entries: Latin keys first (matching bibtex anyt), then Cyrillic
    bib_entries.sort(
        key=lambda e: (
            1 if ord(e.get("shorthand", e["_key"])[0]) > 127 else 0,
            e.get("sortkey", e["_key"]).lower(),
        )
    )
    key_to_label = {e["_key"]: e.get("shorthand", e["_key"]) for e in bib_entries}

    footnotes: list[tuple[str, str]] = []
    fn_counter = 0

    def replace_cites(s: str) -> str:
        def repl(m: re.Match) -> str:
            keys = [k.strip() for k in m.group(1).split(",")]
            links = [f"[{key_to_label.get(k, k)}](#ref-{k})" for k in keys]
            return " [" + ", ".join(links) + "]"

        res = re.sub(r"[\s~]*(?:\\protect\s*)?\\cite\{([^}]+)\}", repl, s)
        return res

    def extract_footnotes(s: str) -> str:
        nonlocal fn_counter
        out = []
        i = 0
        while i < len(s):
            if s.startswith(r"\footnote{", i):
                i += len(r"\footnote{")
                depth = 1
                start = i
                while i < len(s) and depth > 0:
                    if s[i] == "{":
                        depth += 1
                    elif s[i] == "}":
                        depth -= 1
                    i += 1
                fn_body = s[start : i - 1]
                fn_counter += 1
                fn_id = str(fn_counter)
                fn_clean = latex_to_unicode(replace_cites(fn_body))
                footnotes.append((fn_id, fn_clean))
                out.append(f"[^{fn_id}]")
            else:
                out.append(s[i])
                i += 1
        return "".join(out)

    title = latex_to_unicode(extract_braced(tex, r"\title"))
    author_raw = extract_braced(tex, r"\author")
    thanks_raw = extract_braced(author_raw, r"\thanks")
    thanks_md = latex_to_unicode(replace_cites(thanks_raw))

    lines_out = [
        f"# {title.strip('*')}",
        "",
        "> 📄 [Академическая версия в PDF (balda.pdf)](balda.pdf)",
        "",
    ]

    # Parse sections and tale environments after abstract
    body = tex.split(r"\end{abstract}", 1)[1]
    body = body.split(r"\printbibliography", 1)[0]

    # Keep only the appendix heading; omit main section headings (1-4)
    in_appendix = False
    pattern = re.compile(
        r"(\\appendix)|\\section(?:\[[^\]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}(?:\\label\{[^}]*\})?|\\begin\{tale\}(.*?)\\end\{tale\}",
        re.S,
    )
    for m in pattern.finditer(body):
        if m.group(1):
            in_appendix = True
        elif m.group(2) is not None:
            if in_appendix:
                sec_title = latex_to_unicode(replace_cites(m.group(2)))
                lines_out.append('<a id="приложение-a-песня-балды"></a>')
                lines_out.append(f"## Приложение A. {sec_title}")
                lines_out.append("")
        elif m.group(3) is not None:
            tale_raw = m.group(3).strip()
            stanzas = re.split(r"\n\s*\n", tale_raw)
            for stanza in stanzas:
                stanza_lines = [ln.strip() for ln in stanza.splitlines() if ln.strip()]
                md_stanza = []
                for idx, ln in enumerate(stanza_lines):
                    ln = re.sub(r"\\\\\*?$", "", ln)
                    ln = extract_footnotes(ln)
                    ln = replace_cites(ln)
                    ln = latex_to_unicode(ln)
                    # Add trailing double space for hard line break in Markdown (except last line of stanza)
                    if idx < len(stanza_lines) - 1:
                        md_stanza.append(ln + "  ")
                    else:
                        md_stanza.append(ln)
                lines_out.extend(md_stanza)
                lines_out.append("")

    # References
    lines_out.append("## Список литературы")
    lines_out.append("")
    for e in bib_entries:
        lines_out.append(format_bib_entry(e))
        lines_out.append("")

    # AI-Use Disclosure at the end
    lines_out.extend([
        "---",
        "",
        thanks_md,
        "",
        "<details>",
        "<summary>Сборка из исходников (LaTeX / Markdown)</summary>",
        "",
        "Исходники лежат в [`src/balda.tex`](src/balda.tex) и [`src/references.bib`](src/references.bib).",
        "Для пересборки `balda.pdf` и `README.md` (требуется TeX Live с `xelatex`/`bibtex`/`biblatex` и Python 3):",
        "",
        "```bash",
        "make        # собрать balda.pdf и README.md",
        "make readme # обновить только README.md",
        "make clean  # удалить временные файлы сборки",
        "```",
        "",
        "</details>",
    ])

    # Footnotes
    if footnotes:
        lines_out.append("")
        for fn_id, fn_text in footnotes:
            lines_out.append(f"[^{fn_id}]: {fn_text}")
            lines_out.append("")

    OUT_PATH.write_text("\n".join(lines_out).rstrip() + "\n", encoding="utf-8")
    print(f"Generated {OUT_PATH} ({len(bib_entries)} references, {len(footnotes)} footnotes).")


if __name__ == "__main__":
    main()
