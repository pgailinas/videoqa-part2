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

All experiments are complete. Arrows describe artifact reuse or scientific
comparisons, not execution order, causal isolation, or performance improvements.
E000 is the matched frozen-CLIP reference for student comparisons; it is not
the source of the student model. Performance and significance belong in the
experiment pages, rather than these relationship diagrams.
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
             label=label(title, "All experiments complete", note))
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


def build_clip_diagram() -> Digraph:
    dot = graph("clip_experiments", "Frozen-CLIP Experiments",
                "Dashed arrows: scientific comparisons")
    dot.node("E000", label("E000 - CLIP Baseline", "Whole-video mean pooling"))
    dot.node("E005", label("E005 - Maximum Segment",
                           "Question-only top-1 selection"))
    dot.node("E006", label("E006 - Top-2 Segments",
                           "Average two question-relevant segments"))
    dot.node("E007", label("E007 - Three-Second Segments",
                           "Finer segments; whole-video mean"))
    compare(dot, "E000", "E005", "Change segment selection")
    compare(dot, "E005", "E006", "Retain a second segment")
    compare(dot, "E000", "E007", "Change segment duration")
    return dot


def build_student_diagram() -> Digraph:
    dot = graph("student_experiments", "Student Experiments",
                "Solid arrows: source reuse; dashed arrows: comparisons")
    dot.node("E001", label("E001 - Semantic Selection",
                           "Reconstruction + teacher alignment",
                           "Semantic-selected checkpoint"))
    dot.node("E002", label("E002 - Student Latent",
                           "Evaluate the internal 256-D latent"))
    dot.node("E003", label("E003 - Total-Loss Selection",
                           "Earlier checkpoint from E001 training"))
    dot.node("E004", label("E004 - Semantic Only",
                           "Train without reconstruction loss"))
    dot.node("E008", label("E008 - Conv3D Autoencoder",
                           "Train an order-sensitive clip encoder"))
    dot.node("E009", label("E009 - Temporal Attention",
                           "Frozen E003 ordered segments",
                           "Candidate-conditioned answer scoring"))
    reuse(dot, "E001", "E002", "Reuse latent representations")
    reuse(dot, "E001", "E003", "Reuse retained checkpoint")
    compare(dot, "E001", "E004", "Remove reconstruction")
    compare(dot, "E003", "E008", "Compare encoder systems")
    reuse(dot, "E003", "E009", "Reuse segment representations")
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
