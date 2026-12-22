#!/usr/bin/env python3
"""patch_v152.py：自 business-items v1.5.1（main e53cfa0）產生 v1.5.2（契約 c27；規格 v1_36 第五十節）。
只改六處：meta tool-version、版本行、p3-str 之 p3_attribution、頁尾 p3Attribution（二者改擷取日句）、p3-str 之 p3_v8_count_note、內嵌 p3-data。
用法（自 repo 根目錄）：python3 -I business-items/build_c27/patch_v152.py"""
import hashlib, re
P = "business-items/index.html"
b = open(P, "rb").read()
assert hashlib.sha256(b).hexdigest() == "8c9d183f9b02a9155a89a31325bb0b4c80651c52135ca9f9d56ef856b232f46a", "底稿非 v1.5.1"
s = b.decode("utf-8")
def rep(o, n, c=1):
    global s
    assert s.count(o) == c, (s.count(o), o[:60]); s = s.replace(o, n)
rep('<meta name="tool-version" content="business-items v1.5.1">', '<meta name="tool-version" content="business-items v1.5.2">')
rep('<p class="as-of">版本 v1.5.1｜', '<p class="as-of">版本 v1.5.2｜')
rep("之對照欄（擷取日 115/10/22）", "之對照欄（擷取日 115/12/22，含 115/12/17 公告之子類修訂）", 2)
rep('"p3_v8_count_note":"家數是全國登記該稅籍代號的公司與行號數，不是這個營業項目的統計，只反映登記情形。"', '"p3_v8_count_note":"家數是全國登記該稅籍代號的公司與行號數，不是這個營業項目的統計，只反映登記情形。家數統計仍是 115/12/17 修訂前的代號分類，當次增訂的代號尚無家數。"')
m = re.search(r'(<script type="application/json" id="p3-data">)(.*?)(</script>)', s, re.S)
new = open("business-items/build_c27/p3_data.json", encoding="utf-8").read().replace("</", "<\\/")
old26 = open("business-items/build_c26/p3_data.json", encoding="utf-8").read().replace("</", "<\\/")
assert m.group(2) == old26, "底稿內嵌 p3-data 與 build_c26 資料之寫法不同"
s = s[:m.start(2)] + new + s[m.end(2):]
o = s.encode("utf-8"); assert len(o) <= 1000000; open(P, "wb").write(o)
print(P, len(o), hashlib.sha256(o).hexdigest())
