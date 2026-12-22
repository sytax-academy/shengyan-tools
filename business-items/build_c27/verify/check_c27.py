#!/usr/bin/env python3
"""check_c27.py：驗證表增補 v1_33 之 Q219～Q224（頁面資料層；畫面行為由 run_c27_tests.js）。
用法：python3 -I check_c27.py 〈v1.5.1 index.html〉 〈v1.5.2 index.html〉 〈D6 1151222.csv〉"""
import sys, re, json, csv, difflib
old, new, d6 = [open(p, encoding="utf-8").read() for p in sys.argv[1:4]]
def block(s, i): return re.search(r'<script type="application/json" id="%s">(.*?)</script>' % i, s, re.S).group(1)
a, b = [json.loads(block(s, "p3-data").replace("<\\/", "</")) for s in (old, new)]
res = []
def R(q, ok, d): res.append(ok); print(("PASS " if ok else "FAIL ") + q + " " + d)
g = "F108031 F113030 F113060 F113070 F113090 F113100 F113110 F113990 F114060 F114070 F114080 F114990 F117010 F206030 F213090 F213100 F217010 F401181".split()
bad = [c for c in g if not (set(b["m"][c]["p"]) - set(a["m"][c]["p"]) == {"456112"} and set(a["m"][c]["p"]) <= set(b["m"][c]["p"]) and b["m"][c]["c"] == a["m"][c]["c"])]
R("Q219", not bad, f"18 碼部分候選各增 456112；不符 {bad}")
name = {r["編號"].replace("-", ""): r["行業名稱"] for r in csv.DictReader(sys.argv and open(sys.argv[3], encoding="utf-8"))}
m1, m2 = a["m"]["CD01030"], b["m"]["CD01030"]
R("Q220", set(m2["c"]) - set(m1["c"]) == {"302099"} and set(m1["c"]) <= set(m2["c"]) and b["t9"]["302012"] == name["302012"] and b["t9"]["302099"] == name["302099"], "CD01030 增 302099；302012、302099 名稱等於 D6")
def mask(s):
    s = re.sub(r'(name="tool-version" content=")[^"]*', r"\1", s)
    s = re.sub(r'<p class="as-of">版本 v[0-9.]+', "", s)
    s = re.sub(r"之對照欄（擷取日 115/1[02]/22(，含 115/12/17 公告之子類修訂)?）", "", s)
    s = s.replace("只反映登記情形。家數統計仍是 115/12/17 修訂前的代號分類，當次增訂的代號尚無家數。", "只反映登記情形。")
    return re.sub(r'(id="p3-data">).*?(</script>)', r"\1\2", s, flags=re.S)
R("Q221", mask(old) == mask(new), "遮去六處後逐字相同")
same = all(block(old, i) == block(new, i) for i in ("data-codes", "data-phrases", "p2-data"))
diff = sorted(c for c in set(a["m"]) | set(b["m"]) if a["m"].get(c) != b["m"].get(c))
R("Q222", same and diff == sorted(g + ["CD01030"]), f"三資料區塊相同={same}；p3-data 有異之營業項目 {len(diff)}")
att = re.findall(r"之對照欄（擷取日 [^）]*）", new)
R("Q223", "115/10/22" not in new and len(att) == 2 and len(set(att)) == 1, f"擷取日句 {len(att)} 處")
R("Q224", json.loads(block(new, "p3-str").replace("<\\/", "</"))["p3_v8_count_note"].endswith("只反映登記情形。家數統計仍是 115/12/17 修訂前的代號分類，當次增訂的代號尚無家數。"), "家數口徑句")
sys.exit(0 if all(res) else 1)
