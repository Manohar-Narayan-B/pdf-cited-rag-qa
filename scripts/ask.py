import sys

from app.pipeline import answer_impl

result = answer_impl(" ".join(sys.argv[1:]))
print(result["answer_impl"])
for s in result["sources"]:
    print(f"[{s['n']}] {s['source']} p.{s['page']}")