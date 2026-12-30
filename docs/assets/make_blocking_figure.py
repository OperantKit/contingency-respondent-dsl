"""Draw blocking.svg from the blocking design that the package reads.

    python docs/assets/make_blocking_figure.py
"""

from __future__ import annotations

from pathlib import Path

from contingency_respondent_dsl import parse_primitive, to_dict

PAIR = {
    "type": "PairForwardDelay",
    "us": "shock",
    "isi": {"value": 10, "unit": "s"},
    "cs_duration": {"value": 15, "unit": "s"},
}
BLOCKING = {
    "phase1": {**PAIR, "cs": "light"},
    "phase2": {**PAIR, "cs": {"type": "Compound", "cs_list": ["light", "tone"]}},
    "test": {"type": "Extinction", "cs": "tone"},
    "phase1_trials": 40,
    "phase2_trials": 20,
    "test_trials": 10,
}
COLORS = {"light": "#bf8700", "tone": "#0969da", "shock": "#cf222e"}
MONO = "font-family=\"ui-monospace, SFMono-Regular, Menlo, Consolas, monospace\""


def _stimuli(stage: dict) -> list[str]:
    cs = stage["cs"]
    return list(cs["cs_list"]) if isinstance(cs, dict) else [cs]


def main() -> None:
    design = to_dict(parse_primitive("Blocking", keyword_args=BLOCKING))
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 250" role="img">',
        '<rect width="880" height="250" rx="12" fill="#f6f8fa"/>',
    ]

    def text(x: float, y: float, s: str, color: str = "#1f2328", size: int = 16, anchor: str = "start", weight: int = 400) -> None:
        out.append(f'<text x="{x}" y="{y}" {MONO} font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{s}</text>')

    for row, name in enumerate(COLORS):
        y = 100 + row * 50
        text(96, y + 6, name, COLORS[name], anchor="end", weight=700)
        out.append(f'<path d="M116 {y + 16}H852" stroke="#d0d7de"/>')
    for col, key in enumerate(("phase1", "phase2", "test")):
        x = 130 + col * 248
        stage = design[key]
        text(x + 104, 44, key, size=18, anchor="middle", weight=700)
        text(x + 104, 66, f"{design[key + '_trials']} trials", "#57606a", 14, "middle")
        if col:
            out.append(f'<path d="M{x - 20} 30V226" stroke="#afb8c1" stroke-dasharray="4 5"/>')
        shown = _stimuli(stage)
        onset = stage["isi"]["value"] / stage["cs_duration"]["value"] if "us" in stage else None
        for row, name in enumerate(COLORS):
            y = 100 + row * 50
            if name in shown:
                out.append(f'<rect x="{x + 10}" y="{y - 14}" width="180" height="28" rx="4" fill="{COLORS[name]}"/>')
            elif name == stage.get("us") and onset is not None:
                out.append(f'<rect x="{x + 10 + 180 * onset}" y="{y - 14}" width="60" height="28" rx="4" fill="{COLORS[name]}"/>')
    out.append("</svg>\n")
    Path(__file__).with_name("blocking.svg").write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    main()
