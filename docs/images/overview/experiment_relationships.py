"""Generate two simple experiment relationship diagrams using Graphviz.

Requirements:
    python -m pip install graphviz
    Graphviz's system 'dot' executable must also be on PATH.
    Ubuntu: sudo apt install graphviz

Usage:
    python experiment_relationships.py
    python experiment_relationships.py --format svg --output-dir ./figures

By default, writes two PNGs beside this script. Suggested repository location:
docs/images/overview/experiment_relationships.py

All experiments are complete. The diagrams follow the scientific groups in
Table III of the final paper: Group A contains E000, Group B contains
E005-E007, Group C contains E001-E004, and Group D contains E008-E009. E010 is
the separate Group E semantic diagnostic and is not part of either relationship
diagram. Arrows describe artifact reuse or scientific comparisons, not execution
order, causal isolation, or performance improvements. E000 is the matched
frozen-CLIP reference for student comparisons; it is not the source of the
student model. Performance and significance belong in the experiment pages,
rather than these relationship diagrams.
"""

import argparse
from html import escape
from pathlib import Path

from graphviz import Digraph
from graphviz.backend import ExecutableNotFound


def label(title: str, *lines: str) -> str:
    """Match the overview's centered bold headings and plain descriptions."""
    rows = [f'<TR><TD><B>{escape(title)}</B></TD></TR>']
    rows += [f'<TR><TD>{escape(line)}</TD></TR>' for line in lines]
    return ('<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="0" '
            'CELLPADDING="2">' + ''.join(rows) + '</TABLE>>')


def graph(name: str, title: str, note: str) -> Digraph:
    dot = Digraph(name, engine="dot")
    dot.attr(rankdir="TB", bgcolor="white", dpi="160", pad="0.2",
             nodesep="0.45", ranksep="0.7", splines="polyline",
             fontname="Times-Roman", fontsize="16", labelloc="t",
             label=label(title, "", note))
    dot.attr("node", shape="box", style="rounded,filled",
             fillcolor="lightgray", color="#333333", penwidth="1.1",
             fontname="Times-Roman", fontsize="12", margin="0.14,0.10")
    dot.attr("edge", fontname="Times-Roman", fontsize="10",
             color="#333333", arrowsize="0.7", penwidth="1.2")
    return dot


def reuse(dot: Digraph, source: str, target: str, text: str) -> None:
    """A solid arrow identifies reuse of an existing checkpoint or artifact."""
    dot.edge(source, target, label=text, style="solid")


def compare(dot: Digraph, source: str, target: str, text: str) -> None:
    """A dashed arrow identifies a scientific comparison, not artifact reuse."""
    dot.edge(source, target, label=text, style="dashed")


def group_style(cluster: Digraph, title: str, color: str,
                label_location: str = "t") -> None:
    """Visually identify a Table III scientific group without encoding results."""
    cluster.attr(label=title, labelloc=label_location, labeljust="c",
                 style="rounded", color=color, penwidth="1.4",
                 fontname="Times-Bold", fontsize="13", margin="18")


def build_clip_diagram() -> Digraph:
    dot = graph("clip_experiments", "Groups A-B: Frozen-CLIP Experiments",
                "Scientific grouping follows Table III")
    with dot.subgraph(name="cluster_group_a") as group_a:
        group_style(group_a, "Group A - Reference Baseline", "#4E79A7")
        group_a.node("E000", label("E000 - CLIP Baseline",
                                    "Whole-video mean pooling"),
                     fillcolor="#EAF2F8")
    with dot.subgraph(name="cluster_group_b") as group_b:
        group_style(group_b, "Group B - CLIP Temporal Optimization", "#59A14F",
                    label_location="b")
        group_b.node("E005", label("E005 - Maximum Segment",
                                    "Question-only top-1 selection"),
                     fillcolor="#EDF6EA")
        group_b.node("E006", label("E006 - Top-2 Segments",
                                    "Average two question-relevant segments"),
                     fillcolor="#EDF6EA")
        group_b.node("E007", label("E007 - Three-Second Segments",
                                    "Finer segments; whole-video mean"),
                     fillcolor="#EDF6EA")
    compare(dot, "E000", "E005", "Segment selection")
    compare(dot, "E005", "E006", "Second segment")
    compare(dot, "E000", "E007", "Segment duration")
    return dot


def build_student_diagram() -> Digraph:
    dot = graph("student_experiments", "Groups C-D: Student Experiments",
                "Scientific grouping follows Table III")
    with dot.subgraph(name="cluster_group_c") as group_c:
        group_style(group_c, "Group C - Teacher-Student Representation Learning",
                    "#F28E2B")
        group_c.node("E001", label("E001 - Semantic Selection",
                                    "Reconstruction + teacher alignment",
                                    "Semantic-selected checkpoint"),
                     fillcolor="#FDF0E6")
        group_c.node("E002", label("E002 - Student Latent",
                                    "Evaluate the internal 256-D latent"),
                     fillcolor="#FDF0E6")
        group_c.node("E003", label("E003 - Total-Loss Selection",
                                    "Earlier checkpoint from E001 training"),
                     fillcolor="#FDF0E6")
        group_c.node("E004", label("E004 - Semantic Only",
                                    "Train without reconstruction loss"),
                     fillcolor="#FDF0E6")
    with dot.subgraph(name="cluster_group_d") as group_d:
        group_style(group_d, "Group D - Alternative Student Methods", "#B07AA1",
                    label_location="b")
        group_d.node("E008", label("E008 - Conv3D Autoencoder",
                                    "Train an order-sensitive clip encoder"),
                     fillcolor="#F6EDF5")
        group_d.node("E009", label("E009 - Temporal Attention",
                                    "Frozen E003 ordered segments",
                                    "Candidate-conditioned answer scoring"),
                     fillcolor="#F6EDF5")
    reuse(dot, "E001", "E002", "Latent representations")
    reuse(dot, "E001", "E003", "Retained checkpoint")
    compare(dot, "E001", "E004", "Remove reconstruction")
    compare(dot, "E003", "E008", "Compare encoder systems")
    reuse(dot, "E003", "E009", "Segment representations")
    return dot


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path,
                        default=Path(__file__).resolve().parent)
    parser.add_argument("--format", choices=("png", "svg", "pdf"), default="png")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    diagrams = (
        ("experiment_relationships_clip", build_clip_diagram()),
        ("experiment_relationships_student", build_student_diagram()),
    )
    try:
        for basename, diagram in diagrams:
            result = diagram.render(filename=basename,
                                    directory=str(args.output_dir),
                                    format=args.format, cleanup=True)
            print(f"Saved: {Path(result).resolve()}")
    except ExecutableNotFound:
        parser.exit(1, "Graphviz 'dot' was not found. Install Graphviz and add it to PATH.\n")


if __name__ == "__main__":
    main()
