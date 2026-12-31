# Conditioned Inhibition (Feature-Negative)

## DSL spelling

`ConditionedInhibition(excitor=<StimulusRef>, inhibitor=<StimulusRef>,
                      us=<StimulusRef>, test=<RespondentExpr>,
                      isi?=<Duration>, cs_duration?=<Duration>,
                      training_trials?=<Number>)`

## Operational definition

**Training:** trials of two kinds are intermixed — (a) the excitor A alone,
paired with the US (A+), and (b) A and the inhibitor I together, *without*
the US (AI−). Whatever runs the program decides the order of the trials. After training, A elicits a CR, but the presence
of I on AI− trials inhibits that CR. **Test:** a conditioned-inhibition
test (summation or retardation; see `SummationRetardationTest`) confirms
that I has acquired negative associative strength.

## Parameters

| Name | Type | Description |
|---|---|---|
| `excitor` | `StimulusRef` | The stimulus paired with the US when it is alone (A). |
| `inhibitor` | `StimulusRef` | The stimulus whose presence with A signals that the US does not come (I). |
| `us` | `StimulusRef` | The US of the A+ trials. |
| `test` | `RespondentExpr` | Test of I: a summation or retardation test (`SummationRetardationTest`), or I alone (`Extinction(i)`). |
| `isi` | `Duration` (optional) | From CS onset to US onset on A+ trials. |
| `cs_duration` | `Duration` (optional) | How long the CS lasts, on both kinds of trial. |
| `training_trials` | `Number` (optional) | Total number of training trials (across both trial types). |

## Example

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

A program that gives A+ and AI− trials different times, or fixes their order,
writes the trials as phases instead.

## Primary citation

- Rescorla, R. A. (1969). Pavlovian conditioned inhibition.
  *Psychological Bulletin*, 72(2), 77–94. https://doi.org/10.1037/h0027760

## Related primitives

Precondition for `SuperConditioning`. Verified by
`SummationRetardationTest`. Related to `OccasionSetting`: a
feature-negative occasion setter signals that the target will not be
reinforced, producing inhibitory-like behavior that is nevertheless
formally distinct from conditioned inhibition (Holland, 1983).

