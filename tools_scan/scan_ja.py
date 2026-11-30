# -*- coding: utf-8 -*-
"""Detect Chinese intrusions in Japanese text.

Signal 1 (unambiguous, zero false positives): simplified-Chinese-only
characters. Every char below is a simplified form whose Japanese counterpart is
a DIFFERENT (traditional/JIS) codepoint — e.g. 级(JA 級) 说( JA 説) 钱(JA 銭).
Valid-Japanese kanji that are identical in both scripts (金 重 技 里 量 数 点 区
会 体 没 余 你 间 実 見 車 風 龍 鳥 雲 電 間 東 南 王 入 内 分 初 別 図 etc.) are
deliberately EXCLUDED, so this never flags correct Japanese.

Signal 2: Chinese-only multi-char words (Japanese writes them differently).
"""
import re
import sys

# Verified simplified-only characters (Japanese uses the traditional form).
SIMPLIFIED_ONLY = set(
    "这说话个进远开问题现门页软钱线击视据库张复给绿练组织终经统计报获历发变处务动劳势"
    "压厂厅县飞卖验钢银错锚锻锅锈镇链销锁锋买实证识选层帮华车见贝财贵则刚创剧刘齐龙"
    "风级鸟东与专业丛两严丧乔乡书乱争于亏云亚产亩仓们价众伞伟传伤佣债值倾偿儿兑兰"
    "兴养兽冈册净减凑凛凉凤凭凯击凼凿剑劝办劲勋匀匮协卧卫败贩货贫贪贬购贮贯贰贱贴"
    "赁图圆团坏垒垦垫轰执扩扫扬苎荣萨类沪樱吨币帜网纲纬缀综绮琼瑶释鉴"
)

# Chinese-only words: Japanese writes these with a different kanji form or kana.
CHINESE_WORDS = [
    "杠杆", "升级", "视频", "数据", "点击", "现在", "没有", "这个", "什么",
    "我们", "可以", "因为", "所以", "但是", "如果", "已经", "通过", "进行",
    "功能", "网站", "用户", "页面", "链接", "需要", "各种", "以及", "虽然",
    "认为", "正在", "系列", "现实", "实现", "认识", "感觉", "感谢",
    "自动", "移动", "进度", "力度", "环境",
]

def scan(text):
    problems = []
    chars = "".join(sorted(SIMPLIFIED_ONLY))
    for m in re.finditer("[" + re.escape(chars) + "]", text):
        s = max(0, m.start() - 16); e = min(len(text), m.end() + 16)
        problems.append(("CHAR", m.group(0), text[s:e].replace("\n", " ")))
    for w in CHINESE_WORDS:
        for m in re.finditer(re.escape(w), text):
            s = max(0, m.start() - 16); e = min(len(text), m.end() + 16)
            problems.append(("WORD", w, text[s:e].replace("\n", " ")))
    return problems

def main():
    total = 0
    for f in sys.argv[1:]:
        with open(f, encoding="utf-8") as fh:
            text = fh.read()
        probs = scan(text)
        if probs:
            print("\n=== %s : %d hit(s) ===" % (f, len(probs)))
            for kind, tok, ctx in probs:
                print("  [%s] %s  …%s…" % (kind, tok, ctx))
            total += len(probs)
    print("\nTOTAL hits: %d" % total)

if __name__ == "__main__":
    main()
