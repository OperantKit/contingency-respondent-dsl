# contingency-dsl との関係

:gb: [English](../en/tier-b.md)

contingency-dsl のレスポンデントのレイヤは小さく保たれていて、対提示 (`Pair.*`)、`Extinction`、`CSOnly`、`USOnly`、`Contingency`、`TrulyRandom`、`ExplicitlyUnpaired`、`Compound`、`Serial`、`ITI`、`Differential` (「Tier A」のプリミティブ) だけを持ちます。これらを複数のフェーズにわたって組み合わせる手続き (README の表の手続き。「Tier B」のプリミティブ) は、Core のレスポンデント文法にある 1 つの拡張点を通じて追加され、その文法は変更しません。

```ebnf
ExtensionRespondentPrimitive ::= Identifier "(" ArgList? ")"
```

`contingency-respondent-dsl` は、この拡張点の最初の、かつ正規の利用者です。Core のレスポンデントのプリミティブだけを使うプログラムは影響を受けません。

## エラーと時間の書き方

`parse_primitive` は変更できないデータクラス (README の例では `contingency_respondent_dsl.ast.Renewal`) を返します。未知の手続き名は `UnknownPrimitiveError`、位置引数は `ArityError`、想定外の項目は `UnknownFieldError` になります。段階の中に書いた `type` の綴りが間違っているときも `UnknownPrimitiveError` になり、その場所と、いちばん近い正しい名前を示します。`from_dict` も想定外の項目を受け付けず、`registry=DEFAULT_REGISTRY` を渡せば `type` も検査します。自分のプログラムで定義した式の型を使うときは、どちらの関数にも `registry=DEFAULT_REGISTRY.with_node_types("YourType")` を渡します。時間は `{"value": 15, "unit": "s"}` か `(15, "s")` の形で書きます。値が正でない場合や、単位が `ms`・`s`・`min`・`h` 以外の場合は `ValueError` になります。

## このリポジトリの中身

- `spec/en/`、`spec/ja/`: 仕様 (アーキテクチャ、Core への差し込み方、文法、理論、手続きごとのページ)
- `schema/`: 手続きの EBNF 文法 (`grammar.ebnf`)、レコードの JSON Schema (`ast.schema.json`)、プログラムがこの拡張を読み込む方法 (`extension-registry.md`)
- `conformance/tier-b/`: 手続きごとに 1 個のファイルにテストケース。各ケースに入力文字列と期待されるレコードがあります
- `src/contingency_respondent_dsl/`: Python のパッケージ (`parse_primitive`、`to_dict`、`from_dict`、`register`)
