import sys

import app.pipeline as p

QA = "What is the penalty for plagiarism or cheating in an exam?"
QB = "What is the dress code in the college?"
ok_all, calls = True, []


def check_impl(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print("PASS" if ok else "FAIL", "|", name)


def refuse_then_answer_impl(question, chunks, history=None, branch="", verified_impl="", exclude=(), budget=None):
    calls.append(tuple(exclude))
    return (p.REFUSAL, "model-a") if not exclude else ("The penalty is set out in the policy [1].", "model-b")


p.model_count_impl = lambda: 2
p.generate_ex_impl = refuse_then_answer_impl
p._cache.clear()
r = p.answer_impl(QA, [], "")
check_impl("a refusal gets a second opinion from the other model",
      r["answer_impl"].startswith("The penalty") and r["sources"] and calls == [(), ("model-a",)])
check_impl("an answered question is cached", len(p._cache) == 1)
calls.clear()
p.answer_impl(QA, [], "")
check_impl("the cached answer_impl needs no model call", calls == [])

p._cache.clear()
p.generate_ex_impl = lambda *a, **k: (p.REFUSAL, "model-x")
r = p.answer_impl(QB, [], "")
check_impl("two refusals stay a refusal and are not cached", r["answer_impl"] == p.REFUSAL and not p._cache)

p.SECOND_OPINION = False
calls.clear()
p.generate_ex_impl = refuse_then_answer_impl
r = p.answer_impl(QB, [], "")
check_impl("the switch turns the second opinion off", r["answer_impl"] == p.REFUSAL and calls == [()])
print("ALL PASS" if ok_all else "SOME FAILED")
sys.exit(0 if ok_all else 1)