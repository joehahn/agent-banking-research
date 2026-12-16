import re, json, sys
src = open(sys.argv[1]).read()
body, _, srcs = src.partition("\n## Sources")
sources = {}
for line in srcs.splitlines():
    m = re.match(r"(\d+)\.\s+(.*?)\s+(https?://\S+)\s*$", line)
    if m: sources[int(m.group(1))] = {"n": int(m.group(1)), "title": m.group(2), "url": m.group(3)}
units, section, buf = [], "Front matter", []
def flush():
    global buf
    t = "\n".join(buf).strip()
    buf = []
    if not t or t == "---": return
    units.append({"section": section, "md": t})
for line in body.splitlines():
    if line.startswith("## ") or line.startswith("# "):
        flush(); section = line.lstrip("# ").strip(); continue
    if line.strip() == "":
        # keep list blocks together: blank line ends a block
        flush(); continue
    buf.append(line)
flush()
# merge a lead-in line ending with ':' into the following list block
merged = []
for u in units:
    if merged and merged[-1]["md"].rstrip().endswith(":") and u["md"].lstrip().startswith(("-", "1.")) and merged[-1]["section"] == u["section"]:
        merged[-1]["md"] += "\n" + u["md"]
    else:
        merged.append(u)
# split bullet lists whose bullets are substantial into one unit per top-level bullet
def wc(t): return len(re.findall(r"[A-Za-z0-9$%][\w$%.,'’-]*", re.sub(r"\[\d+\]", "", t)))
out, pending_group = [], None
for u in merged:
    lines = u["md"].split("\n")
    if len(lines) == 1 and re.fullmatch(r"\*\*[^*]+\*\*", lines[0].strip()):
        pending_group = lines[0].strip("* ").rstrip("."); continue
    tops = [i for i, l in enumerate(lines) if l.startswith("- ")]
    bullets = [("\n".join(lines[a:b])) for a, b in zip(tops, tops[1:] + [len(lines)])]
    roles = u["section"].startswith("What this means")
    if tops and (roles or pending_group or (len(tops) > 1 and sum(map(wc, bullets)) / len(bullets) > 25)):
        head = "\n".join(lines[:tops[0]]).strip()
        group = pending_group
        if head and re.fullmatch(r"\*\*[^*]+\*\*", head):
            group = head.strip("* ").rstrip(".")
        elif head:
            out.append({"section": u["section"], "md": head})
            group = group or re.sub(r"\*\*", "", head.split(".")[0]).split(",")[0]
        for b in bullets:
            out.append({"section": u["section"], "md": b, "group": group or (out[-1].get("group") if out and out[-1]["section"] == u["section"] else None) or "The door being built"})
    else:
        if pending_group: u["group"] = pending_group
        out.append(u)
    if not tops: pending_group = None
for i, u in enumerate(out, 1):
    u["id"] = f"p{i:02d}"
    u["order"] = i
    plain = re.sub(r"\[\d+\]", "", u["md"])
    u["words"] = len(re.findall(r"[A-Za-z0-9$%][\w$%.,'’-]*", plain))
    u["cites"] = sorted({int(n) for n in re.findall(r"\[(\d+)\]", u["md"])})
json.dump({"units": out, "sources": sources}, open("units.json", "w"), indent=1)
for u in out:
    print(u["id"], u["section"][:22].ljust(22), str(u["words"]).rjust(4), u["cites"], u["md"][:70].replace("\n", " "))
print(len(out), "units", sum(u["words"] for u in out), "words;", len(sources), "sources")
