# 条件性抑制（特徴陰性）

## DSL 綴り

`ConditionedInhibition(excitor=<StimulusRef>, inhibitor=<StimulusRef>,
                      us=<StimulusRef>, test=<RespondentExpr>,
                      isi?=<Duration>, cs_duration?=<Duration>,
                      training_trials?=<Number>)`

## 操作的定義

**訓練:** 二種類の試行が混在する — (a) 興奮子 A を単独で US と対提示
(A+) (b) A と抑制子 I を同時に、*US なし* で提示 (AI−)。試行の順序は、
プログラムを実行する側が決める。
訓練後、A は CR を誘発するが、AI− 試行の I の存在はその CR を抑制する。
**テスト:** 条件性抑制テスト（加算性または遅延学習。`SummationRetardationTest`
を参照）が、I が負の連合強度を獲得したことを確認する。

## パラメータ

| 名前 | 型 | 説明 |
|---|---|---|
| `excitor` | `StimulusRef` | 単独のときに US と対提示される刺激 (A)。 |
| `inhibitor` | `StimulusRef` | A と一緒に出ると US が来ないことを知らせる刺激 (I)。 |
| `us` | `StimulusRef` | A+ 試行の US。 |
| `test` | `RespondentExpr` | I のテスト。加算性または遅延学習テスト (`SummationRetardationTest`)、または I 単独 (`Extinction(i)`)。 |
| `isi` | `Duration`（任意） | A+ 試行での CS の開始から US の開始まで。 |
| `cs_duration` | `Duration`（任意） | CS の長さ。両方の試行に共通。 |
| `training_trials` | `Number`（任意） | 訓練試行の総数（両試行種類を合算）。 |

## 例

```
ConditionedInhibition(
    excitor     = a,
    inhibitor   = i,
    us          = shock,
    test        = Extinction(i),
    isi         = 10-s,
    cs_duration = 15-s,
    training_trials = 80
)
```

A+ 試行と AI− 試行の時間を変えるプログラムや、順序を固定するプログラムは、
試行を相として書く。

## 一次出典

- Rescorla, R. A. (1969). Pavlovian conditioned inhibition.
  *Psychological Bulletin*, 72(2), 77–94. https://doi.org/10.1037/h0027760

## 関連プリミティブ

`SuperConditioning` の前提条件。`SummationRetardationTest` によって
検証される。`OccasionSetting` と関連する。特徴陰性の機会設定子は
標的が強化されないことを信号し、抑制のような行動を生むが、条件性抑制
とは形式的に異なる (Holland, 1983)。

