import os
# entry: one-line flatten of arbitrarily nested lists via self-application lambda
ENTRY = "print((lambda f:f(f,eval(input())))(lambda s,L:[x for a in L for x in (s(s,a) if isinstance(a,list) else [a])]))"
assert 1 <= len(ENTRY) <= 500 and ENTRY.strip(), "entry length out of range"
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")
