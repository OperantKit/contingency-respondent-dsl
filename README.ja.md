# contingency-respondent-dsl

:gb: [English README](README.md)

**阻止も、潜在制止も、復元も。複数の段階からなる実験デザインを、1 つのデータに。** レスポンデント条件づけの手続きを、名前と決まった項目で書く記法と、その検査です。

<p align="center"><img src="docs/assets/blocking.svg" width="880" alt="阻止のデザイン。phase1 は光と電撃を 40 試行、phase2 は光と音の複合と電撃を 20 試行、test は音だけを 10 試行"></p>

<p align="center"><i>阻止。光で電撃を予告してから、光に音を重ね、最後に音だけを試します。図は、下のデータから<a href="docs/assets/make_blocking_figure.py">スクリプト</a>で描きました。</i></p>

- **デザインに名前が付きます。** `Blocking`、`LatentInhibition`、`Renewal`。手続きの名前が、そのままデータの型になります。
- **誰が書いても同じ形です。** 2 つの研究室が阻止を書き留めても、項目は同じです。
- **段階の抜けに、実験の前に気づけます。** テストを書き忘れても、項目の名前を間違えても、読んだ時点でエラーになります。
- **そのまま試行の列になります。** [contingency-respondent-py](https://github.com/OperantKit/contingency-respondent-py) に渡すと、どの CS と US をどの順に出すかが並びます。
- **手続きの辞書としても読めます。** 1 つの手続きに 1 ページ。定義・項目・出典があります。[手続きごとのページ →](spec/ja/tier-b-primitives/_index.md)

## 図のデザインを、データで書く

```python
from contingency_respondent_dsl import MissingFieldError, UnknownFieldError, parse_primitive, to_dict

pair = {"type": "PairForwardDelay", "us": "shock", "isi": {"value": 10, "unit": "s"}, "cs_duration": {"value": 15, "unit": "s"}}
blocking = {
    "phase1": {**pair, "cs": "light"},
    "phase2": {**pair, "cs": {"type": "Compound", "cs_list": ["light", "tone"]}},
    "test": {"type": "Extinction", "cs": "tone"},
    "phase1_trials": 40,
    "phase2_trials": 20,
    "test_trials": 10,
}
design = to_dict(parse_primitive("Blocking", keyword_args=blocking))
print(design["type"], design["phase2"]["cs"]["cs_list"], design["phase2_trials"])
# Blocking ['light', 'tone'] 20
```

`to_dict` が返すのは普通の辞書です。JSON に保存でき、`from_dict` で読み戻せます。

## 抜けたデザインは、通さない

```python
no_test = {key: value for key, value in blocking.items() if key != "test"}
try:
    parse_primitive("Blocking", keyword_args=no_test)
except MissingFieldError as error:
    print(error)
# missing required keyword(s) for Blocking: ['test']

try:
    parse_primitive("Blocking", keyword_args={**blocking, "phase_2_trials": 20})
except UnknownFieldError as error:
    print(error)
# unknown keyword(s) for Blocking: ['phase_2_trials']
```

## 名前の付いた手続き

| 問い | 手続き |
|---|---|
| 手がかりどうしは、どう競い合うか | `Blocking`、`Overshadowing`、`Overexpectation`、`SuperConditioning`、`RetrospectiveRevaluation` |
| 来ないことは、どう学ばれるか | `ConditionedInhibition`、`OccasionSetting`、`InhibitionOfDelay`、`SummationRetardationTest` |
| 先に出会うと、何が変わるか | `LatentInhibition`、`USPreexposure` |
| 消えた反応は、いつ戻るか | `Renewal`、`Reinstatement`、`SpontaneousRecovery`、`LatentExtinction`、`PavlovianPREE`、`ContextualExtinction`、`ReconsolidationInterference` |
| 学習は、刺激から刺激へ移るか | `HigherOrderConditioning`、`SensoryPreconditioning`、`Counterconditioning`、`MediatedConditioning` |
| 味・場所・時間・似た刺激では | `ConditionedTasteAversion`、`ContextualFearConditioning`、`PeakProcedure`、`StimulusGeneralization` |

## 始める

Python 3.11 以上で使えます。GitHub から入れます。

```bash
pip install git+https://github.com/OperantKit/contingency-respondent-dsl
```

import 名は `contingency_respondent_dsl` です。

1 回ごとの対提示や消去は [contingency-dsl](https://github.com/OperantKit/contingency-dsl) が 1 行の式にし、このパッケージはそれを段階に組み上げます。

## 知っておくこと

- 手続きは Python のデータか JSON で渡します。`Renewal(...)` のような文字列は読めません。
- 検査するのは、手続きの項目と、その中に書いた式の `type` です。`cs` など、Core の式のほかの項目は検査しません。
- `LatentExtinction` と `PavlovianPREE` の出典は、[一覧](spec/ja/tier-b-primitives/_index.md)にあるとおり、まだ確認が要ります。

## さらに詳しく

- [contingency-dsl の広げ方、エラー、このリポジトリの中身](docs/ja/tier-b.md)
- [仕様](spec/ja/architecture.md)
- [AI のコーディングエージェント向けの案内](AGENTS.md)

開発するときは、clone した中で `pip install -e ".[dev]"` と `pytest` を実行します。

引用には [CITATION.cff](CITATION.cff) を使ってください。MIT ライセンスです。[LICENSE](LICENSE) を参照してください。
