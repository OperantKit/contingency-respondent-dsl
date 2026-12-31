# How it fits with contingency-dsl

:jp: [日本語版](../ja/tier-b.md)

contingency-dsl keeps its respondent layer small: pairing (`Pair.*`), `Extinction`, `CSOnly`, `USOnly`, `Contingency`, `TrulyRandom`, `ExplicitlyUnpaired`, `Compound`, `Serial`, `ITI`, and `Differential` (the "Tier A" primitives). Procedures that combine several of these over phases, such as those in the README (the "Tier B" primitives), are added through a single extension point in the Core respondent grammar, without changing that grammar:

```ebnf
ExtensionRespondentPrimitive ::= Identifier "(" ArgList? ")"
```

`contingency-respondent-dsl` is the first and canonical consumer of this extension point. Programs that use only the Core respondent primitives are unaffected by it.

## Errors and durations

`parse_primitive` returns a frozen dataclass (`contingency_respondent_dsl.ast.Renewal` in the README example). An unknown procedure name raises `UnknownPrimitiveError`, a positional argument raises `ArityError`, and an unexpected field raises `UnknownFieldError`. A misspelled `type` inside a stage also raises `UnknownPrimitiveError`, with the place and the closest known name. `from_dict` refuses an unexpected field too, and checks each `type` when you pass `registry=DEFAULT_REGISTRY`. To use an expression type that your own program defines, pass `registry=DEFAULT_REGISTRY.with_node_types("YourType")` to either function. Durations are written as `{"value": 15, "unit": "s"}` or `(15, "s")`; a value that is not positive, or a unit other than `ms`, `s`, `min`, `h`, raises `ValueError`.

## What is in this repository

- `spec/en/`, `spec/ja/`: the specification (architecture, how it plugs into Core, grammar, theory, one page per procedure)
- `schema/`: the EBNF grammar of the procedures (`grammar.ebnf`), the JSON Schema of the records (`ast.schema.json`), and how a program loads the extension (`extension-registry.md`)
- `conformance/tier-b/`: test cases in one file per procedure, each with an input string and the expected record
- `src/contingency_respondent_dsl/`: the Python package (`parse_primitive`, `to_dict`, `from_dict`, `register`)
