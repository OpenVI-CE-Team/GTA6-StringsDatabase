"""OpenVI-CE GTA6-StringsDatabase tool: sorts and de-duplicates every GTA6/ArchiveItems/*.txt
(case-insensitive order, UTF-8, LF line endings) and keeps the OpenVI-CE header lines at the top.
(c) 2026 OpenVI-CE. https://github.com/OpenVI-CE-Team/GTA6-StringsDatabase
"""
import pathlib

root = pathlib.Path(__file__).resolve().parent.parent / "GTA6" / "ArchiveItems"
for txt in sorted(root.rglob("*.txt")):
    lines = [l.rstrip("\n") for l in txt.open(encoding="utf-8")]
    head = [l for l in lines if l.startswith("#")]
    names = sorted({l.strip() for l in lines if l.strip() and not l.startswith("#")}, key=lambda s: (s.lower(), s))
    txt.write_text("\n".join(head + names) + "\n", encoding="utf-8", newline="\n")
    print(f"OpenVI-CE  {txt.relative_to(root)}: {len(names):,}")
