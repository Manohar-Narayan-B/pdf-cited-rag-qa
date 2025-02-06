import sys

from app.retrieval import search_impl

q = " ".join(sys.argv[1:])
for mode in ("semantic", "keyword", "hybrid"):
    print(f"\n== {mode} ==")
    for c in search_impl(q, k=3, mode=mode):
        print(f"  {c['source']} p.{c['page']}")