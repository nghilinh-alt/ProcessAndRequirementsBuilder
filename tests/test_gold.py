import csv
import shutil
from pathlib import Path

import pytest

from mamo.canonicalise import canonicalise
from mamo.gold import GoldError, check, load_case, trace_matrix

MINI = Path(__file__).parent / "fixtures" / "mini_library"
TEMPLATE = Path(__file__).parents[1] / "benchmarks" / "_template"


@pytest.fixture
def case(tmp_path) -> Path:
    """A scratch copy of the mini case in gold format, safe to edit."""
    dest = tmp_path / "mini_library"
    shutil.copytree(MINI, dest)
    return dest


def edit(case: Path, name: str, old: str, new: str) -> None:
    path = case / "gold" / name
    text = path.read_text(encoding="utf-8")
    assert old in text, f"{old!r} not in {name}"
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def errors_for(case: Path) -> list[str]:
    with pytest.raises(GoldError) as e:
        load_case(case)
    return e.value.problems


# --- the format reproduces the hand-built graph -----------------------------

def test_gold_format_loads_to_the_same_graph(mini_graph):
    graph, problem_text = load_case(MINI)
    assert canonicalise(graph)[0] == mini_graph
    assert problem_text.startswith("The community library")


def test_levels_and_steps_come_from_the_nesting():
    graph, _ = load_case(MINI)
    assert {p.name: p.level for p in graph.processes}["Record the fee payment"] == 4
    assert [s.id for s in graph.steps] == ["PRC-006.1", "PRC-006.2", "PRC-006.3"]


def test_quotes_become_exact_source_spans():
    graph, text = load_case(MINI)
    for p in graph.problems:
        assert text[p.source.start:p.source.end] == p.text
    assert all(r.source is not None for r in graph.rules)


def test_template_is_valid_and_empty():
    graph, _ = load_case(TEMPLATE)
    assert graph.nodes() == {}


# --- check command and trace matrix -------------------------------------------

def test_check_prints_counts_and_writes_trace_matrix(case, capsys):
    assert check(case) == 0
    out = capsys.readouterr().out
    assert "OK  mini_library" in out and "6 requirements" in out and "5 must-have" in out
    with open(case / "gold" / "trace_matrix.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert [r["requirement"] for r in rows] == [
        "REQ-F-001", "REQ-F-002", "REQ-F-003", "REQ-F-004", "REQ-F-005", "REQ-N-001",
    ]


def test_trace_matrix_row_shows_the_full_chain():
    graph, _ = load_case(MINI)
    row = {r["requirement"]: r for r in trace_matrix(graph)}["REQ-F-004"]  # reject overlapping bookings
    assert row["comes_from"] == "RUL-002"
    assert (row["rule"], row["step"], row["L4"], row["L3"], row["L2"]) == (
        "RUL-002", "PRC-006.1", "PRC-006", "PRC-005", "PRC-004",
    )
    assert row["capability"] == "CAP-002"
    assert row["problem"] == "PRB-001; PRB-002"


def test_check_returns_1_and_lists_problems_on_failure(case, capsys):
    edit(case, "requirements.yaml", "from: [RUL-002]", "from: [RUL-099]")
    assert check(case) == 1
    assert "RUL-099" in capsys.readouterr().out


# --- friendly errors ---------------------------------------------------------

def test_quote_not_in_problem_text(case):
    edit(case, "problems.yaml", "rooms are often double-booked", "rooms are always double-booked")
    assert any("quote not found" in e and "PRB-001" in e for e in errors_for(case))


def test_quote_must_be_unique(case):
    (case / "problem.md").write_text(
        (case / "problem.md").read_text(encoding="utf-8") + " Again: rooms are often double-booked.\n",
        encoding="utf-8",
    )
    assert any("appears 2 times" in e for e in errors_for(case))


def test_unknown_reference(case):
    edit(case, "rules.yaml", "applies_to: [PRC-006.1]", "applies_to: [PRC-006.9]")
    assert any("PRC-006.9" in e and "isn't defined" in e for e in errors_for(case))


def test_wrong_kind_of_source(case):
    edit(case, "requirements.yaml", "from: [PRC-003]", "from: [CAP-001]")
    assert any("REQ-F-001 can't come from CAP-001" in e for e in errors_for(case))


def test_steps_only_in_an_l4(case):
    edit(case, "processes.yaml", "          actors: [Member]\n", "          actors: [Member]\n          steps: [Too high]\n")
    assert any("only L4 activities can have steps" in e for e in errors_for(case))


def test_nothing_below_l4(case):
    edit(case, "processes.yaml", "              outputs: [Updated membership expiry date]\n",
         "              outputs: [Updated membership expiry date]\n"
         "              children:\n                - id: PRC-099\n                  name: Too deep\n")
    errs = errors_for(case)
    assert any("can't have children" in e for e in errs)


def test_requirement_needs_a_source(case):
    edit(case, "requirements.yaml", "  from: [PRC-006]\n", "")
    assert any("REQ-N-001" in e and "'from' is empty" in e for e in errors_for(case))


def test_all_problems_reported_at_once(case):
    edit(case, "problems.yaml", "rooms are often double-booked", "rooms are always double-booked")
    edit(case, "rules.yaml", "applies_to: [PRC-006.1]", "applies_to: [PRC-006.9]")
    edit(case, "requirements.yaml", "from: [RUL-002]", "from: [RUL-099]")
    assert len(errors_for(case)) >= 3


def test_missing_file(case):
    (case / "gold" / "rules.yaml").unlink()
    assert errors_for(case) == ["gold/rules.yaml is missing"]


def test_bad_id_reported_with_its_location(case):
    edit(case, "requirements.yaml", "id: REQ-F-005", "id: REQ-F-5")
    assert any(e.startswith("requirements.yaml REQ-F-5: id:") and "pattern" in e for e in errors_for(case))


def test_structure_errors_read_plainly(case):
    # Messages never carry pydantic's internal 'Value error, ' prefix
    edit(case, "processes.yaml", "          actors: [Member]\n", "          actors: [Member]\n          steps: [Too high]\n")
    errs = errors_for(case)
    assert not any("Value error" in e for e in errs)
