import re, sys
def text(n): return re.sub(r"\s+", " ", open(f"src/{n:02d}.txt").read())
def find(n, phrase, b=160, a=240, k=2):
    t = text(n); out = []
    for m in re.finditer(re.escape(phrase), t, re.I):
        out.append(t[max(0, m.start()-b): m.end()+a])
        if len(out) == k: break
    return out
if __name__ == "__main__":
    for arg in sys.argv[1:]:
        n, p = arg.split(":", 1)
        r = find(int(n), p)
        print(f"\n## [{n}] {p}: {'NOT FOUND' if not r else ''}")
        for x in r: print("   ", x)
