"""金魚142断片のかたまり（読んで決めた）。番号は seconds_candidates.csv の行の順（1始まり）。
goldfish_clusters.csv を書く。規則は rules.md。"""
import csv, os
from pathlib import Path
ROOT = Path(os.environ.get("AYUMU_ROOT") or Path(__file__).resolve().parents[3])
D = ROOT / "ayumu-lab/repos/ayumurxiv/papers/2612.00004/v2/files"
HERE = Path(__file__).resolve().parent

# L1: 同じ作品（別スキャン・重刷・別の版・束）
WORKS = {
 "hammond_on_the_edge": ([40, 46, 47, 48, 135], "同じ題・同じ著者（R. Hammond）、19語一致。別スキャンと別の刷"),
 "lackberg_hidden_child": ([59, 60, 78, 84], "同じ小説の英訳の別の版。59/60 と 78/84 で訳文が少し違う（英版と米版）"),
 "thicker_than_water": ([12, 13], "同じ題の別スキャン、断片が全部一致"),
 "wild_about_harry": ([24, 32], "同じ題の別スキャン（2005・2006）、17語一致"),
 "last_weekend": ([55, 67], "同じ題の別の刷（2010・2012）、19語一致"),
 "gorman_vs_world": ([58, 66], "同じ題の別の刷（2011・2012）"),
 "armintrout_turning": ([30, 87], "同じ小説の別の版（2006・2016）"),
 "general_ignorance": ([50, 106], "106 は『Media collection』の束で、中身は同じ本（19語一致）"),
 "batchelor_amazing_facts": ([21, 121, 122, 123], "同じ本の別のアップロード（年なし3件）"),
 "waking_up_matrix": ([102, 103], "103 は題に mirror とある写し"),
 "wright_factoids": ([23, 29], "同じ題の別スキャン（2005・2006）"),
 "symons_wombat": ([28, 54], "同じ題の別の版（2006・2010）"),
 "openstax_precalculus": ([76, 79, 86, 116, 138], "OpenStax Precalculus の別スキャン・LR 版・2e"),
 "openstax_college_algebra": ([81, 83, 93, 101, 113], "OpenStax College Algebra の別スキャン・LR 版・2e"),
 "openstax_alg_trig": ([80, 112, 118, 119], "OpenStax Algebra and Trigonometry。119 は同じ題の Book Collection"),
}
# L2: 同じ文（別の作品にまたがる）。要素は作品名か断片番号
TEXTS = {
 "openstax_urban_legend": (["openstax_precalculus", "openstax_college_algebra", "openstax_alg_trig", 120, 125, 126, 129],
     "a", "同じ著者（Abramson ほか）の3冊と派生教材に同じ例題。18語以上一致。120・129 は題から本を決められず、125・126 は題の違う派生教材"),
 "ad_cant_even_see": ([1, 36, 37, 44, 128], "c", "同じ広告（…3 seconds. They can't even see the…）が Computerworld 3号・Business Week・Forbes に"),
 "list_dragonfly": ([10, 33, 130, 18, 19], "c", "雑学リスト。前の項目（トンボの寿命24時間）が共通。10/33/130 は次が10セント硬貨、18/19 は次が jiffy"),
 "symons_oldest_goldfish": (["symons_wombat", 43], "a", "同じ著者（M. Symons）の別の題。次の文（The oldest goldfish ever known）まで一致。43 は書誌に『wombat の再刊』とある"),
 "symons_giant_squid": ([53, 142], "a", "前後の項目（胃を裏返す／ダイオウイカ）が一致。142 は Symons の合本、53 は著者表示なし"),
 "ward_all_the_evidence": ([38, 49], "a", "同じ著者（Ward）の別の題、13語一致"),
 "ward_evidence_shows": ([41, 42], "a", "同じ著者（Ward）の別の題、断片が全部一致"),
 "rumble_poem": ([4, 6], "a", "同じ詩（A Goldfish Writes a Poem About his Experiences）。どちらも Coral Rumble の詩集（1995・1999）"),
 "archivum_series": ([109, 110, 111], "a", "同じ投稿者の連番の文書3つに同じ一節、18語一致"),
 "how_it_works": ([51, 131], "c", "同じ雑誌の記事が別の号・年刊に（見出しと書き出しが一致）"),
}
# ゆるい L2（規則の8語に届かないが、同じ出どころと読めるもの）。厳しい L2 の名前どうし・番号をつなぐ
LOOSE = [
 (["ad_cant_even_see", 35], "35 は同じ雑誌の同じ年の広告で一文目が同じ。本文で確かめると続きは Good news travels fast…（別の版の広告）"),
 (["ward_all_the_evidence", "ward_evidence_shows"], "同じ著者が言い回しを少し変えた同じ段落（three-second memory. Yet (all the) evidence shows that goldfish）"),
]
# L3: 主張の一文が語順まで同じ（数字と数詞は同じとみなす）。系統は決めない
FORMULAS = {
 "a goldfish has a memory span of three seconds": [7, 10, 33, 130, 18, 19, 127, 22, 23, 29, 28, 54, 43, 53, 142, 69, 114],
 "goldfish have a memory span of 3 seconds": [1, 35, 36, 37, 44, 128, 124],  # 124 は点検（review-opus-1225.md B10）で足した
 "the average attention span of a goldfish is 9 seconds": [91, 94, 97, 102, 103],
 "than the 9 second attention span of a goldfish": [90, 92, 95],
 "goldfish have a three second memory span": [56, 58, 66, 139],
 "goldfish have a three second memory": [75, 82],
 "goldfish have only a three second memory": [41, 42, 73],
}
QUOTES = {88: "小説の一文を頁つきで引用（元は手元に無い）", 99: "小説の一文を頁つきで引用（元は手元に無い）", 140: "同じ雑誌の前の号の文を引用（元は手元に無い）"}
BAD_YEAR = {1: "1929 は誤り（Business Week 2008年の巻。元の論文 §2）"}

def build():
    rows = list(csv.DictReader(open(D / "seconds_candidates.csv", encoding="utf-8")))
    n = len(rows)
    work = {i: f"w{i:03d}" for i in range(1, n + 1)}; wreason = {}
    for name, (mem, why) in WORKS.items():
        for i in mem:
            assert work[i].startswith("w"), i
            work[i] = name; wreason[i] = why
    text = {i: work[i] for i in work}; treason = {}; ttype = {}
    for name, (mem, typ, why) in TEXTS.items():
        for m in mem:
            ids = [i for i in work if work[i] == m] if isinstance(m, str) else [m]
            assert ids, m
            for i in ids:
                text[i] = name; treason[i] = why; ttype[i] = typ
    loose = dict(text)
    for mem, why in LOOSE:
        tgt = mem[0]
        for m in mem[1:]:
            for i in list(loose):
                if loose[i] == m or i == m: loose[i] = tgt
    form = dict(loose)   # L3 はゆるい L2 の上に、決まり文句でつなぐ
    for key, mem in FORMULAS.items():
        tg = {form[i] for i in mem}
        for i in list(form):
            if form[i] in tg: form[i] = "F:" + key
    out = []
    for i, r in enumerate(rows, 1):
        y = r["year"] if (r["year"].isdigit() and i not in BAD_YEAR) else ""
        out.append(dict(n=i, year_item=y, identifier=r["identifier"], work=work[i], text=text[i], text_loose=loose[i], formula=form[i],
                        reuse_type=ttype.get(i, ""), work_reason=wreason.get(i, ""), text_reason=treason.get(i, ""),
                        quote=QUOTES.get(i, ""), year_note=BAD_YEAR.get(i, "")))
    return rows, out

if __name__ == "__main__":
    rows, out = build()
    with open(HERE / "goldfish_clusters.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    for k in ["work", "text", "text_loose", "formula"]:
        print(k, len({o[k] for o in out}))
