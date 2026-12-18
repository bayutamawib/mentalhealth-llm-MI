# CP3A representation geometry findings

The CPU analysis calculated signed cosine similarities for six unordered pairs among four pinned, normalized C2 trait directions at the embedding baseline and 36 representation states. It produced 222 finite values. Values retain authored high-minus-low orientation. The CSV preserves float64 precision, and the accompanying figures show state profiles and a zero-centered cosine heatmap.

The geometry is descriptive and specific to the historical extraction cohort and C2 response-token pooling. Differences in response length or content may contribute. The analysis provides no uncertainty estimate, independent generalization estimate, causal interpretation, layer selection, steering efficacy, or clinical validation. State labels are project indices because exact hook and normalization boundaries are outside this analysis.

The accepted private analysis verified input manifests and row norms, round-tripped all 222 CSV values, parsed both figures, and reproduced its outputs byte-for-byte in an isolated replay. It used CPU analysis only and no held-out examples, raw activations, model inference, fitting, or controls. Public release contains only aggregate pairwise geometry, figures, methods, limitations, and a checksum for the private source result. The private result and raw arrays are excluded.
