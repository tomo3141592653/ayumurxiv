"""貸出専用で本文の読めない本について、辞書の符号ごとに語を「資料を指定した全文検索」で引き、細部の有無を判定する。

判定（符号ごと）:
  yes      … 語が当たった断片に、話の語（象・杭・鎖・サーカス など）も入っている
  no       … 語の組（綴りの揺れ・スペイン語を含む）が本一冊のどこにも当たらない（0 件）
  unclear  … 当たるが、話の語と同じ断片には出ない（別の章かもしれないし、断片の窓が狭いだけかもしれない）
道具の判定は目安で、versions.csv に書く前に probes/<ID>.json の断片を人が読んで決める。no（本一冊に 0 件）だけを「無い」の根拠にする。
語の組は版を見る前に決めた（下の TERMS、12/4 18時）。断片は probes/<ID>.json に全部残す。

  python3 probe_book.py <IA の ID> [<ID> ...]
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "lit-check"}
STORY = r"elephant|elefant|estaca|circus|circo"  # stake・chain は「at stake」などで誤って当たるので入れない
TERMS = {
    "E_small_stake": ['"small stake"', '"tiny stake"', '"little stake"', '"small peg"', '"tiny peg"', '"small wooden stake"', '"pequeña estaca"', '"estaca pequeña"', '"pequena estaca"', '"pequefia estaca"', '"fia estaca"', '"estaca pequefia"'],
    "E_thin_tie": ['"small rope"', '"thin rope"', '"small cord"', '"flimsy rope"', '"thin chain"', '"small chain"', '"light chain"', '"tiny rope"'],
    "E_stake_shallow": ['"few inches"', 'centímetros', 'centimetros', 'pedazo'],
    "E_chain_thick": ['"heavy chain"', '"thick chain"', '"strong chain"', 'gruesa'],
    "E_leg": ['"hind leg"', '"back leg"', '"front leg"', '"one leg"', '"its leg"', '"his leg"', '"her leg"', '"one foot"', 'pata', 'patas'],
    "E_cuff": ['cuff', 'shackle', 'anklet', '"steel ring"', '"metal ring"', 'grillete'],
    "E_weight": ['ton', 'tons', '"pound elephant"', 'pounds', 'kilos', 'toneladas'],
    "E_height": ['"feet tall"', '"foot tall"', '"feet high"', '"metros de altura"'],
    "E_stake_size": ['"foot stake"', '"inch stake"', '"feet long"', '"inches long"'],
    "E_lift_ton": ['uproot', '"pull up a tree"', '"pull a tree"', 'árbol', 'arbol', '"lift a ton"'],
    "E_could_pull": ['toothpick', '"easily pull"', '"could easily"', '"with ease"', '"con facilidad"', '"pull it out"', '"pull the stake"'],
    "E_baby": ['baby', '"young elephant"', '"little elephant"', 'elefantito', '"muy pequeño"', '"muy pequefio"', '"muy pequeno"', '"fio recién"', '"pequefio recién"', 'calf'],
    "E_first_hour": ['born', 'birth', 'nacido', 'nació'],
    "E_pull_fail": ['tugged', 'yanked', 'struggled', 'empujó', 'empujo', 'tiró', 'tiro'],
    "E_duration": ['"days"', '"weeks"', '"months"', 'días', 'dias', 'semanas'],
    "E_pain": ['pain', 'hurt', 'bleed', 'blood', 'chafe', 'chafes', 'sore', 'dolor', 'sangre', 'lastim'],
    "E_tree": ['banyan', '"to a tree"', '"tied to a tree"', '"chained to a tree"'],
    "E_place": ['India', 'Thailand', 'Africa', 'Burma', 'Ceylon', 'Tailandia', 'Asia'],
    "E_reason_learned": ['learned', 'conditioned', 'conditioning', '"past experience"', 'aprendió', 'aprendio'],
    "E_reason_faith": ['"doesn\'t believe"', '"does not believe"', 'faith', '"cree que"'],
    "E_reason_trained": ['amaestrado', '"is trained"', '"been trained"'],
    "E_reason_pain": ['"remembers the pain"', '"remember the pain"', '"recuerda el dolor"'],
    "E_never_forgets": ['"never forgets"', '"never forget"', '"long memories"', '"long memory"', '"nunca olvida"', '"excellent memories"'],
    "E_resign": ['"gave up"', '"give up"', 'resignó', 'resigno', 'impotencia', 'resigned'],
    "E_circle": ['circle', '"same path"', '"round and round"', '"back and forth"', 'círculo', 'circulo'],
    "E_chain_removed": ['"chain was removed"', '"removed the chain"', '"took off the chain"', '"without the chain"'],
}


def fts(q, ident, n=10):
    u = ("https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=" + str(n)
         + "&user_query=" + urllib.parse.quote_plus(f"({q}) AND identifier:{ident}"))
    d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90))
    hs = d["response"]["body"]["hits"]["hits"]
    return [re.sub(r"\s+", " ", t) for h in hs for t in h.get("highlight", {}).get("text", [])]


def probe(ident):
    out_dir = HERE / "probes"
    out_dir.mkdir(exist_ok=True)
    story = re.compile(STORY, re.I)
    res = {}
    for code, terms in TERMS.items():
        q = " OR ".join(terms)
        try:
            sn = fts(q, ident)
        except Exception as e:  # 失敗は不明として残し、次の符号へ
            res[code] = dict(verdict="error", error=str(e)[:100], snippets=[])
            continue
        good = [s for s in sn if story.search(s)]
        verdict = "yes" if good else ("no" if not sn else "unclear")
        res[code] = dict(verdict=verdict, snippets=sn[:6])
        time.sleep(0.6)
    (out_dir / f"{ident}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(ident, " ".join(f"{c}:{r['verdict'][0]}" for c, r in res.items()), flush=True)


if __name__ == "__main__":
    for i in sys.argv[1:]:
        probe(i)
