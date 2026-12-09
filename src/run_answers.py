import json
import os
import time
from openpyxl import load_workbook
from answer import answer

OUT = "eval/answers.json"
done = {}
if os.path.exists(OUT):
    with open(OUT, encoding="utf-8") as f:
        done = {r["q_no"]: r for r in json.load(f)}

ws = load_workbook("eval/answer_key.xlsx")["Answer Key"]
for row in ws.iter_rows(min_row=2, values_only=True):
    q_no, question, qtype, unit, pages_text, key = row[:6]
    if q_no is None or q_no in done:
        continue
    text, cited = answer(question)
    done[q_no] = {"q_no": q_no, "type": qtype, "question": question,
                  "key_answer": key, "bot_answer": text, "pages_used": cited}
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(list(done.values()), f, ensure_ascii=False, indent=2)
    print("Done Q", q_no)
    time.sleep(8)