# contingency-respondent-dsl

:jp: [日本語版 README](README.ja.md)

**Blocking, latent inhibition, renewal: a design of several stages, as one piece of data.** A notation, with its checks, that writes respondent conditioning procedures as a name and a fixed set of fields.

<p align="center"><img src="docs/assets/blocking.svg" width="880" alt="A blocking design. phase1 pairs a light with shock for 40 trials, phase2 pairs a light and tone compound with shock for 20 trials, and test presents the tone alone for 10 trials"></p>

<p align="center"><i>Blocking. The light comes to signal shock, the tone joins the light, and then the tone is tested alone. A <a href="docs/assets/make_blocking_figure.py">script</a> drew the figure from the data below.</i></p>

- **Designs have names.** `Blocking`, `LatentInhibition`, `Renewal`: the name of the procedure is the type of the data.
- **Everyone writes the same form.** Two labs that write down blocking get the same fields.
- **A missing stage shows up before the experiment.** Forget the test, or misspell a field, and you get an error when the design is read.
- **It becomes a list of trials.** Pass it to [contingency-respondent-py](https://github.com/OperantKit/contingency-respondent-py), and you see which CS and US to present, in order.
- **It reads as a reference book, too.** Each procedure has a page with its definition, fields, and sources. [The page of each procedure →](spec/en/tier-b-primitives/_index.md)

## The design in the figure, as data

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

`to_dict` gives a plain dictionary. Save it as JSON, and `from_dict` reads it back.

## An incomplete design does not get through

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

## Procedures with names

| Question | Procedures |
|---|---|
| How do cues compete? | `Blocking`, `Overshadowing`, `Overexpectation`, `SuperConditioning`, `RetrospectiveRevaluation` |
| How is it learned that nothing will come? | `ConditionedInhibition`, `OccasionSetting`, `InhibitionOfDelay`, `SummationRetardationTest` |
| What changes when a stimulus is met beforehand? | `LatentInhibition`, `USPreexposure` |
| When does an extinguished response return? | `Renewal`, `Reinstatement`, `SpontaneousRecovery`, `LatentExtinction`, `PavlovianPREE`, `ContextualExtinction`, `ReconsolidationInterference` |
| Does learning pass from one stimulus to another? | `HigherOrderConditioning`, `SensoryPreconditioning`, `Counterconditioning`, `MediatedConditioning` |
| What about tastes, places, times, and similar stimuli? | `ConditionedTasteAversion`, `ContextualFearConditioning`, `PeakProcedure`, `StimulusGeneralization` |

## Getting started

Python 3.11 or newer. Install it from GitHub.

```bash
pip install git+https://github.com/OperantKit/contingency-respondent-dsl
```

Import it as `contingency_respondent_dsl`.

[contingency-dsl](https://github.com/OperantKit/contingency-dsl) writes a single pairing or extinction as a one-line expression, and this package builds them into stages.

## Good to know

- Procedures are given as Python data or JSON. Text such as `Renewal(...)` cannot be read.
- The checks cover the fields of the procedure and the `type` of every expression inside it. The other fields of a Core expression, such as `cs`, are not checked.
- The sources of `LatentExtinction` and `PavlovianPREE` still need to be verified, as their entries in the [index](spec/en/tier-b-primitives/_index.md) say.

## More

- [How it extends contingency-dsl, errors, and what is in this repository](docs/en/tier-b.md)
- [Specification](spec/en/architecture.md)
- [Notes for AI coding agents](AGENTS.md)

To work on this package, run `pip install -e ".[dev]"` and `pytest` in a clone.

To cite this package, use [CITATION.cff](CITATION.cff). MIT License. See [LICENSE](LICENSE).
