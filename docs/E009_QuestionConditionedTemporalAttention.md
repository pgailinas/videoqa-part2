---
title: E009 — Question-Conditioned Temporal Attention
parent: Experiments
nav_order: 9
has_toc: true
---

# E009 — Question-Conditioned Temporal Attention

## Research Problem

E003's student semantic representation reached 37.42% supervised held-out VideoQA accuracy when its segment vectors were reduced to one video vector by arithmetic mean pooling. Fixed aggregation may conceal question-relevant temporal evidence even when the segment representations contain useful information.

## Hypothesis

Candidate-conditioned soft attention over the complete ordered E003 segment sequence will improve held-out supervised VideoQA relative to E003's fixed aggregation.

The prespecified primary success criterion required both a positive E009-minus-E003 test-accuracy difference and a video-clustered paired confidence interval entirely above zero.

## Controlled Change

E009 retains E003's frozen Notebook 25 segment-semantic representations, six-second `set_001` segmentation, CLIP question-answer inputs, NExT-QA splits, and held-out protocol. It replaces fixed whole-video aggregation and the earlier answer scorer with learned candidate-specific temporal attention.

Because the downstream scorer also changes, E009 tests the complete temporal-attention interface rather than isolating attention pooling independently from every scoring-model choice.

## Method

- E003's representation learner and stored segment values remain frozen.
- Segments are ordered by `segment_index` and retain their identifiers and sampled-frame provenance.
- Deterministic sinusoidal positional encodings make sequence position available to the scorer.
- Each of the five question-answer candidate embeddings queries every valid video segment through multi-head cross-attention.
- Variable-length videos are padded only within a batch, and a key-padding mask excludes padded positions.
- Training uses only NExT-QA training labels; validation accuracy selects the retained model; test predictions are frozen before labels are joined.

The retained configuration used one attention layer, four heads, a 256-dimensional hidden representation, a 512-dimensional feed-forward layer, 0.20 dropout, and ten training epochs.

## Implementation

The attention block uses the candidate representation as the query and the ordered video segments as keys and values:

```python
attended, weights = self.attention(
    query=query,
    key=segments,
    value=segments,
    key_padding_mask=padding_mask,
    need_weights=True,
    average_attn_weights=True,
)
```

See [Notebook 27](27_Representation_VideoQA.md) for training, masking, prediction, and artifact validation, and [Notebook 28](28_Analyze_Results.md) for the prespecified comparisons.

## Validation

The executed Notebook 27 passed all required gates, including:

- verified E003 source manifest and exact Notebook 25 segment-artifact checksum;
- complete 34,132 / 4,996 / 8,564 train, validation, and test question scopes;
- complete five-candidate and temporal-sequence coverage;
- contiguous segment ordering, finite values, and zero split overlap;
- one unique in-range prediction for every test question;
- test labels withheld until predictions were frozen;
- finite attention normalized over valid segments only;
- attention metadata aligned with segment identifiers and indices;
- verified local artifacts, persistent copies, checksums, and lifecycle completion.

The displayed parameter-free compatibility row was deliberately non-required. E009 defines only a learned temporal-attention interface and does not substitute cosine scoring or mean pooling.

## Results

| Measure | Result |
|---|---:|
| Trainable downstream parameters | 1,053,441 |
| Validation accuracy | 34.21% |
| Correct test predictions | 3,144 / 8,564 |
| Test accuracy | **36.71%** |
| Video-clustered 95% interval | **35.62–37.84%** |
| Supervised CLIP-relative performance | **78.5%** |
| Rank among supervised experiment results | 6 of 10 |

## Statistical Comparisons

### Primary Comparison

| Comparison | E009 difference | Cluster permutation p | Holm-adjusted p | Finding |
|---|---:|---:|---:|---|
| E009 minus E003 | −0.71 points | 0.2136 | 1.0000 | No supported improvement |

### Secondary Comparisons

| Comparison | E009 difference | Cluster permutation p | Holm-adjusted p | Finding |
|---|---:|---:|---:|---|
| E009 minus E000 | −10.04 points | 0.0002 | 0.0042 | E009 significantly lower |
| E009 minus E006 | −9.86 points | 0.0002 | 0.0042 | E009 significantly lower |

Notebook 28 used 1,000 video clusters, 2,000 bootstrap replicates, and 5,000 permutation replicates. Question-level McNemar values were retained only as descriptive diagnostics.

## Interpretation

E009 was technically successful but did not satisfy its scientific performance criterion. The model learned finite, candidate-specific, normalized temporal weighting, yet its held-out accuracy was slightly below E003 and statistically indistinguishable from it under the prespecified cluster-aware comparison.

The result does not show that E003 contains no temporal information. It shows that this specific downstream candidate-conditioned attention design did not unlock a measurable improvement from the frozen E003 segment representations. Attention weights indicate model weighting and must not be interpreted as verified temporal localization.

## Contribution to the Research Program

E009 closes the final planned temporal-attention branch with a valid negative result. Together with E007 and E008, it indicates that denser segmentation, the tested Conv3D student, and the tested downstream attention mechanism did not close the remaining frozen-CLIP performance gap.
