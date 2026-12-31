"""The ``type`` of every expression inside a procedure is a known one."""

from __future__ import annotations

import copy
from typing import Any

import pytest

from contingency_respondent_dsl import (
    DEFAULT_REGISTRY,
    UnknownFieldError,
    UnknownPrimitiveError,
    from_dict,
    parse_primitive,
    to_dict,
)

PAIR = {"type": "PairSimultaneous", "cs": "light", "us": "shock"}
BLOCKING: dict[str, Any] = {
    "phase1": PAIR,
    "phase2": {**PAIR, "cs": {"type": "Compound", "cs_list": ["light", "tone"]}},
    "test": {"type": "Extinction", "cs": "tone"},
}


def _with(path: tuple[str, ...], value: Any) -> dict[str, Any]:
    out = copy.deepcopy(BLOCKING)
    node = out
    for key in path[:-1]:
        node = node[key]
    node[path[-1]] = value
    return out


@pytest.mark.parametrize(
    ("path", "written", "meant"),
    [
        (("test", "type"), "Extincton", "Extinction"),
        (("phase2", "cs", "type"), "compound", "Compound"),
        (("phase1", "type"), "PairSimultanous", "PairSimultaneous"),
    ],
)
def test_a_misspelled_type_is_refused(path: tuple[str, ...], written: str, meant: str) -> None:
    fields = _with(path, written)
    where = ".".join(path[:-1])
    for build in (
        lambda: parse_primitive("Blocking", keyword_args=fields),
        lambda: from_dict({"type": "Blocking", **fields}, registry=DEFAULT_REGISTRY),
    ):
        with pytest.raises(UnknownPrimitiveError) as info:
            build()
        message = str(info.value)
        assert where in message and written in message and meant in message


def test_a_type_inside_a_list_is_checked() -> None:
    fields = _with(("phase2", "cs", "cs_list"), ["light", {"type": "Compoud", "cs_list": []}])
    with pytest.raises(UnknownPrimitiveError, match=r"phase2\.cs\.cs_list\[1\]"):
        parse_primitive("Blocking", keyword_args=fields)


@pytest.mark.parametrize("bad", [None, 3, ["Extinction"]])
def test_a_type_that_is_not_a_name_is_refused(bad: Any) -> None:
    with pytest.raises(UnknownPrimitiveError):
        parse_primitive("Blocking", keyword_args=_with(("test", "type"), bad))


def test_a_procedure_misspelled_at_the_top_is_refused() -> None:
    with pytest.raises(UnknownPrimitiveError, match="Blocking"):
        from_dict({"type": "Bloking", **BLOCKING}, registry=DEFAULT_REGISTRY)


def test_from_dict_refuses_an_unknown_field_instead_of_dropping_it() -> None:
    with pytest.raises(UnknownFieldError, match="phase_2_trials"):
        from_dict({"type": "Blocking", **BLOCKING, "phase_2_trials": 20})


def test_a_type_defined_elsewhere_can_be_admitted() -> None:
    fields = _with(("test",), {"type": "MyProbe", "cs": "tone"})
    registry = DEFAULT_REGISTRY.with_node_types("MyProbe")
    node = parse_primitive("Blocking", keyword_args=fields, registry=registry)
    assert from_dict(to_dict(node), registry=registry) == node
    with pytest.raises(UnknownPrimitiveError):
        parse_primitive("Blocking", keyword_args=fields)


def test_an_object_that_was_wrapped_can_be_read_back() -> None:
    node = parse_primitive("Blocking", keyword_args={**BLOCKING, "test": object()})
    assert from_dict(to_dict(node), registry=DEFAULT_REGISTRY).test["type"] == "External"


def test_from_dict_leaves_an_unknown_type_to_its_owner_by_default() -> None:
    data = {"type": "Blocking", **_with(("test",), {"type": "MyProbe", "cs": "tone"})}
    assert from_dict(data).test == {"type": "MyProbe", "cs": "tone"}
