"""Generate the ECE 551 Part 2 project sequence overview diagram.

The diagram follows the visual conventions of the Part 1 Graphviz figure:

* square white blocks represent external inputs;
* rounded gray blocks represent executable notebooks;
* dashed arrows represent external NExT-QA input data;
* dotted arrows represent internal artifact dependencies; and
* solid arrows represent notebook execution paths.

Each notebook block contains its high-level function and the data it produces.
"""

from pathlib import Path

from graphviz import Digraph


OUTPUT_DIRECTORY = Path(__file__).resolve().parent
OUTPUT_BASENAME = "overview_pipeline"


def table_label(title: str, lines: list[str], title_size: int | None = None) -> str:
    """Return a centered Graphviz HTML-table label."""
    if title_size is None:
        title_html = f"<B>{title}</B>"
    else:
        title_html = f'<FONT POINT-SIZE="{title_size}"><B>{title}</B></FONT>'

    rows = [f'<TR><TD ALIGN="CENTER">{title_html}</TD></TR>']
    rows.extend(f'<TR><TD ALIGN="CENTER">{line}</TD></TR>' for line in lines)
    return (
        "<"
        '<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="0" CELLPADDING="1">'
        + "".join(rows)
        + "</TABLE>>"
    )


def add_notebook(
    dot: Digraph,
    node_id: str,
    title: str,
    lines: list[str],
    pos: str,
    width: str = "4.4",
) -> None:
    """Add one rounded notebook action block."""
    dot.node(node_id, table_label(title, lines), width=width, pos=pos, pin="true")


def add_input(dot: Digraph, node_id: str, title: str, lines: list[str], pos: str) -> None:
    """Add one square white external-input block."""
    dot.node(
        node_id,
        table_label(title, [f"<B>{line}</B>" for line in lines], title_size=14),
        shape="tab",
        style="filled",
        fillcolor="white",
        width="3.3",
        pos=pos,
        pin="true",
    )


def add_route_point(dot: Digraph, node_id: str, pos: str) -> None:
    """Add a fixed invisible point used to control edge routing."""
    dot.node(
        node_id,
        "",
        shape="point",
        style="invis",
        width="0.01",
        height="0.01",
        pos=pos,
        pin="true",
    )


def add_path_label(dot: Digraph, node_id: str, label: str, pos: str) -> None:
    """Add a fixed plain-text node centered within a routed path."""
    dot.node(
        node_id,
        label,
        shape="plain",
        style="",
        fillcolor="white",
        fontsize="12",
        fontname="Times-Roman",
        margin="0",
        pos=pos,
        pin="true",
    )


def add_path_segment(
    dot: Digraph,
    source: str,
    target: str,
    *,
    final: bool = False,
    tailport: str | None = None,
    headport: str | None = None,
) -> None:
    """Add one segment of a routed solid notebook execution path."""
    attributes = {
        "penwidth": "1.8",
        "constraint": "false",
        "arrowhead": "normal" if final else "none",
    }
    if tailport is not None:
        attributes["tailport"] = tailport
    if headport is not None:
        attributes["headport"] = headport
    dot.edge(source, target, **attributes)


def add_dependency_segment(
    dot: Digraph,
    source: str,
    target: str,
    *,
    final: bool = False,
    tailport: str | None = None,
    headport: str | None = None,
) -> None:
    """Add one segment of a dotted internal artifact dependency."""
    attributes = {
        "style": "dotted",
        "penwidth": "1.3",
        "constraint": "false",
        "arrowhead": "normal" if final else "none",
    }
    if tailport is not None:
        attributes["tailport"] = tailport
    if headport is not None:
        attributes["headport"] = headport
    dot.edge(source, target, **attributes)


def add_data_segment(
    dot: Digraph,
    source: str,
    target: str,
    *,
    final: bool = False,
    tailport: str | None = None,
    headport: str | None = None,
) -> None:
    """Add one segment of a shared dashed NExT-QA input-data bus."""
    attributes = {
        "style": "dashed",
        "penwidth": "1.0",
        "constraint": "false",
        "arrowhead": "normal" if final else "none",
    }
    if tailport is not None:
        attributes["tailport"] = tailport
    if headport is not None:
        attributes["headport"] = headport
    dot.edge(source, target, **attributes)


def build_diagram() -> Digraph:
    dot = Digraph("ECE551_Part2_Overview", format="png", engine="neato")

    dot.attr(
        splines="line",
        overlap="true",
        sep="+18",
        pad="0.15",
        bgcolor="white",
        outputorder="edgesfirst",
        dpi="160",
    )

    dot.attr(
        "node",
        shape="box",
        style="rounded,filled",
        fillcolor="lightgray",
        color="#333333",
        penwidth="1.1",
        fontsize="11",
        fontname="Times-Roman",
        width="4.4",
        margin="0.10,0.07",
    )

    dot.attr(
        "edge",
        color="#111111",
        arrowsize="0.75",
        fontsize="10",
        fontname="Times-Roman",
    )

    # External project inputs.
    add_input(
        dot,
        "Q",
        "NExT-QA ANNOTATIONS",
        ["Questions", "Answer Choices", "Ground-Truth Labels"],
        "550,1100!",
    )
    add_input(
        dot,
        "V",
        "NExT-QA VIDEOS",
        ["Video Files"],
        "1400,1100!",
    )
    # Part 2 notebooks. The final line in every block describes its output data.
    add_notebook(
        dot,
        "N21",
        "21_CLIP_Text_Representations",
        [
            "Encode Question-Answer Candidates",
            "Validate Normalized CLIP Embeddings",
            "Output Shared 512-D Text Representations",
        ],
        "1000,900!",
    )
    add_notebook(
        dot,
        "N22",
        "22_Prepare_Video_Segments",
        [
            "Generate Deterministic Segment Metadata",
            "Validate Splits and Frame Boundaries",
            "Output Standardized Segment Inventory",
        ],
        "1000,740!",
    )
    add_notebook(
        dot,
        "N23",
        "23_CLIP_Video_Representations",
        [
            "Encode and Pool Frames with Frozen CLIP",
            "Validate Alignment and Normalization",
            "Output Segment- and Video-Level Representations",
        ],
        "1000,580!",
    )
    add_notebook(
        dot,
        "N24",
        "24_Train_Teacher-Student_Autoencoder",
        [
            "Select Conv2D or Conv3D Student Architecture",
            "Optimize Reconstruction and Distillation Losses",
            "Select Checkpoint Using Validation QA",
            "Output Selected Model and Training Metrics",
        ],
        "1000,420!",
    )
    add_notebook(
        dot,
        "N25",
        "25_Validate_Student_Representations",
        [
            "Generate Architecture-Specific Representations",
            "Validate Alignment, Coverage, and Integrity",
            "Output Segment- and Video-Level Vectors",
        ],
        "1000,260!",
    )
    add_notebook(
        dot,
        "N26",
        "26_Semantic_Recognition_Evaluation",
        [
            "Compare Student Semantics with CLIP Benchmark",
            "Measure Agreement, Separation, and Retrieval",
            "Output Validation-Set Semantic Results",
        ],
        "1000,100!",
    )
    add_notebook(
        dot,
        "N27",
        "27_Representation_VideoQA",
        [
            "Evaluate Whole-Video, Localized, or Ordered Sequences",
            "Select Methods and Score Held-Out Test",
            "Output VideoQA Predictions and Metrics",
        ],
        "1000,-60!",
    )
    add_notebook(
        dot,
        "N28",
        "28_Analyze_Results",
        [
            "Read-Only Comparison of Methods and Experiments",
            "Analyze Accuracy, Uncertainty, and Errors",
            "Render Final Results and Conclusions",
        ],
        "1000,-220!",
        width="6.6",
    )

    dot.node(
        "LEGEND",
        """<
        <TABLE BORDER="0" CELLBORDER="0" CELLSPACING="0" CELLPADDING="1">
            <TR>
                <TD ALIGN="CENTER">
                    <FONT POINT-SIZE="14"><B>LEGEND</B></FONT>
                </TD>
            </TR>

            <TR><TD ALIGN="CENTER"><B>LINE STYLES</B></TD></TR>
            <TR><TD ALIGN="LEFT"><B>- - - ► External Input Data</B></TD></TR>
            <TR><TD ALIGN="LEFT"><B>· · · ► Internal Artifact Dependency</B></TD></TR>
            <TR><TD ALIGN="LEFT"><B>━━━━► Notebook Execution Path</B></TD></TR>

            <TR><TD> </TD></TR>
            <TR><TD ALIGN="CENTER"><B>WORKFLOW SEQUENCES</B></TD></TR>
            <TR><TD ALIGN="LEFT"><FONT POINT-SIZE="9"><B>Baseline:</B> 21 + (22 → 23) → 27 → 28</FONT></TD></TR>
            <TR><TD ALIGN="LEFT"><FONT POINT-SIZE="9"><B>Derived Reuse:</B> 21 + (22 → 23 → 24 → 25) → 27 → 28</FONT></TD></TR>
            <TR><TD ALIGN="LEFT"><FONT POINT-SIZE="9"><B>Semantic:</B> 21 + (22 → 23 → 24 → 25 → 26) → 27 → 28</FONT></TD></TR>
            <TR><TD ALIGN="LEFT"><FONT POINT-SIZE="9"><B>Analysis:</B> 27 → 28; +26 when applicable</FONT></TD></TR>

            <TR><TD ALIGN="CENTER"><B>LABEL DEFINITIONS</B></TD></TR>
            <TR><TD ALIGN="LEFT"><FONT POINT-SIZE="8"><B>Shared CLIP Text:</B> Reusable question-answer embeddings from N21</FONT></TD></TR>
            <TR><TD ALIGN="LEFT"><FONT POINT-SIZE="8"><B>Student Training:</B> Teacher-guided autoencoder training in N24</FONT></TD></TR>
            <TR><TD ALIGN="LEFT"><FONT POINT-SIZE="8"><B>Semantic Evaluation:</B> N26 comparison of student and CLIP semantics</FONT></TD></TR>
            <TR><TD ALIGN="LEFT"><FONT POINT-SIZE="8"><B>CLIP Video Benchmark:</B> Frozen N23 video embeddings used as the N26 reference</FONT></TD></TR>
            <TR><TD ALIGN="LEFT"><FONT POINT-SIZE="8"><B>CLIP Baseline:</B> Frozen N23 video embeddings evaluated directly in N27</FONT></TD></TR>
            <TR><TD ALIGN="LEFT"><FONT POINT-SIZE="8"><B>Derived Reuse:</B> N25 latent or ordered segment semantics evaluated directly in N27</FONT></TD></TR>
            <TR><TD ALIGN="LEFT"><FONT POINT-SIZE="8"><B>Student-Semantic Handoff:</B> N25 semantic output with N26 validation passed to N27</FONT></TD></TR>
            <TR><TD ALIGN="LEFT"><FONT POINT-SIZE="8"><B>Semantic Results:</B> N26 validation evidence consumed by N28</FONT></TD></TR>
            <TR><TD ALIGN="LEFT"><FONT POINT-SIZE="8"><B>VideoQA Results:</B> N27 held-out predictions and metrics consumed by N28</FONT></TD></TR>
        </TABLE>
        >""",
        shape="box",
        style="rounded,filled",
        fillcolor="white",
        fontsize="10",
        width="4.6",
        pos="950,1110!",
        pin="true",
    )

    # Notebook dependencies and execution paths. Notebook 21 and Notebook 22
    # are independent prerequisites; Notebook 21 supplies shared text
    # representations directly to Notebooks 24, 26, and 27.
    add_route_point(dot, "R_TEXT_TOP", "800,867!")
    add_path_label(dot, "L_TEXT", "Shared CLIP Text", "800,660!")
    add_route_point(dot, "R_TEXT_24", "800,420!")
    add_route_point(dot, "R_TEXT_26", "800,100!")
    add_route_point(dot, "R_TEXT_27", "800,-27!")
    add_dependency_segment(dot, "N21", "R_TEXT_TOP", tailport="sw")
    add_dependency_segment(dot, "R_TEXT_TOP", "L_TEXT")
    add_dependency_segment(dot, "L_TEXT", "R_TEXT_24")
    add_dependency_segment(dot, "R_TEXT_24", "N24", final=True, headport="w")
    add_dependency_segment(dot, "R_TEXT_24", "R_TEXT_26")
    add_dependency_segment(dot, "R_TEXT_26", "N26", final=True, headport="w")
    add_dependency_segment(dot, "R_TEXT_26", "R_TEXT_27")
    add_dependency_segment(dot, "R_TEXT_27", "N27", final=True, headport="nw")

    # Notebook 22 prepares the segment inventory consumed by Notebook 23.
    dot.edge("N22", "N23", penwidth="1.8")

    add_path_label(dot, "L_TRAIN", "Student Training", "1000,500!")
    add_path_segment(dot, "N23", "L_TRAIN", tailport="s")
    add_path_segment(dot, "L_TRAIN", "N24", final=True, headport="n")

    dot.edge("N24", "N25", penwidth="1.8")

    add_path_label(dot, "L_SEM_EVAL", "Semantic Evaluation", "1000,180!")
    add_path_segment(dot, "N25", "L_SEM_EVAL", tailport="s")
    add_path_segment(dot, "L_SEM_EVAL", "N26", final=True, headport="n")

    # Derived representation reuse (E002 latent or E009 ordered segment
    # semantics) enters Notebook 27 from the left.
    add_route_point(dot, "R_DERIVED_TOP", "700,260!")
    add_path_label(dot, "L_DERIVED", "Derived Reuse", "700,100!")
    add_route_point(dot, "R_DERIVED_BOTTOM", "700,-60!")
    add_path_segment(dot, "N25", "R_DERIVED_TOP", tailport="w")
    add_path_segment(dot, "R_DERIVED_TOP", "L_DERIVED")
    add_path_segment(dot, "L_DERIVED", "R_DERIVED_BOTTOM")
    add_path_segment(
        dot, "R_DERIVED_BOTTOM", "N27", final=True, headport="w"
    )

    add_path_label(dot, "L_STUDENT_SEM", "Student-Semantic Handoff", "1000,20!")
    add_path_segment(dot, "N26", "L_STUDENT_SEM", tailport="s")
    add_path_segment(dot, "L_STUDENT_SEM", "N27", final=True, headport="n")

    # The CLIP baseline takes the outer-right route into notebook 27.
    add_route_point(dot, "R_CLIP_TOP", "1500,547!")
    add_path_label(dot, "L_CLIP", "CLIP Baseline", "1500,260!")
    add_route_point(dot, "R_CLIP_BOTTOM", "1500,-60!")
    add_path_segment(dot, "N23", "R_CLIP_TOP", tailport="se")
    add_path_segment(dot, "R_CLIP_TOP", "L_CLIP")
    add_path_segment(dot, "L_CLIP", "R_CLIP_BOTTOM")
    add_path_segment(dot, "R_CLIP_BOTTOM", "N27", final=True, headport="e")

    # Notebook 23 independently supplies the fixed CLIP video benchmark to
    # Notebook 26. This route must not merge with the CLIP baseline path,
    # because Notebook 26 is not executed for the baseline experiment.
    add_route_point(dot, "R_BENCH_TOP", "1450,580!")
    add_path_label(dot, "L_BENCH", "CLIP Video Benchmark", "1450,340!")
    add_route_point(dot, "R_BENCH_BOTTOM", "1450,133!")
    add_dependency_segment(dot, "N23", "R_BENCH_TOP", tailport="e")
    add_dependency_segment(dot, "R_BENCH_TOP", "L_BENCH")
    add_dependency_segment(dot, "L_BENCH", "R_BENCH_BOTTOM")
    add_dependency_segment(
        dot, "R_BENCH_BOTTOM", "N26", final=True, headport="ne"
    )

    # Semantic results use a separate right-hand route into notebook 28.
    add_route_point(dot, "R_SEM_TOP", "1600,100!")
    add_path_label(dot, "L_SEM_RESULTS", "Semantic Results", "1600,-60!")
    add_route_point(dot, "R_SEM_BOTTOM", "1600,-220!")
    add_dependency_segment(dot, "N26", "R_SEM_TOP", tailport="e")
    add_dependency_segment(dot, "R_SEM_TOP", "L_SEM_RESULTS")
    add_dependency_segment(dot, "L_SEM_RESULTS", "R_SEM_BOTTOM")
    add_dependency_segment(
        dot, "R_SEM_BOTTOM", "N28", final=True, headport="e"
    )

    add_path_label(dot, "L_VIDEOQA", "VideoQA Results", "1000,-140!")
    add_path_segment(dot, "N27", "L_VIDEOQA", tailport="s")
    add_path_segment(dot, "L_VIDEOQA", "N28", final=True, headport="n")

    # Shared annotation-data bus on the outer left.
    add_route_point(dot, "B_Q_TOP", "550,1020!")
    add_route_point(dot, "B_Q_21", "550,900!")
    add_route_point(dot, "B_Q_22", "550,740!")
    add_route_point(dot, "B_Q_27", "550,-90!")
    add_route_point(dot, "B_Q_28", "550,-220!")
    add_data_segment(dot, "Q", "B_Q_TOP", tailport="s")
    add_data_segment(dot, "B_Q_TOP", "B_Q_21")
    add_data_segment(dot, "B_Q_21", "N21", final=True, headport="w")
    add_data_segment(dot, "B_Q_21", "B_Q_22")
    add_data_segment(dot, "B_Q_22", "N22", final=True, headport="w")
    add_data_segment(dot, "B_Q_22", "B_Q_27")
    add_data_segment(dot, "B_Q_27", "N27", final=True, headport="sw")
    add_data_segment(dot, "B_Q_27", "B_Q_28")
    add_data_segment(dot, "B_Q_28", "N28", final=True, headport="w")

    # Shared video-data bus on the outer right.
    add_route_point(dot, "B_V_TOP", "1400,1020!")
    add_route_point(dot, "B_V_22", "1400,740!")
    add_route_point(dot, "B_V_23", "1400,613!")
    add_route_point(dot, "B_V_24", "1400,420!")
    add_route_point(dot, "B_V_25", "1400,260!")
    add_data_segment(dot, "V", "B_V_TOP", tailport="s")
    add_data_segment(dot, "B_V_TOP", "B_V_22")
    add_data_segment(dot, "B_V_22", "N22", final=True, headport="e")
    add_data_segment(dot, "B_V_22", "B_V_23")
    add_data_segment(dot, "B_V_23", "N23", final=True, headport="ne")
    add_data_segment(dot, "B_V_23", "B_V_24")
    add_data_segment(dot, "B_V_24", "N24", final=True, headport="e")
    add_data_segment(dot, "B_V_24", "B_V_25")
    add_data_segment(dot, "B_V_25", "N25", final=True, headport="e")

    return dot


def main() -> None:
    diagram = build_diagram()
    output_base = OUTPUT_DIRECTORY / OUTPUT_BASENAME
    output_path = diagram.render(str(output_base), cleanup=True, neato_no_op=2)
    print(f"Flowchart saved to: {output_path}")


if __name__ == "__main__":
    main()
