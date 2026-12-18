# CP4B activation-patching findings

The completed continuation recorded 16/16 diagnostics and 413/413 scheduled slots, with zero retries. Input accounting was 32,805 tokens for the scheduled sweep and 1,200 for diagnostics. The fresh baseline gap was 4.3125 nat.

Layer recovery is calculated as the recorded oriented shift divided by the fresh baseline gap. Layer 25 was −27.17%, layer 32 was 78.99%, layer 33 was 94.93%, layer 34 was 95.65%, and layer 35 was 100%. Layer 35 is an endpoint control. The archived numerical comparability check is **FAIL** and remains failed.

The diagnostic set covered baseline repeatability, capture-only, cleanup, identity, and related controls as defined in the frozen schedule. The public CSV provides only the aggregate completion/accounting and does not expose prompts, candidate text, item identifiers, per-attempt logits, raw traces, or host details. The layer CSV and figure expose aggregate primary sweep estimates only.

This is a completed empirical activation-patching experiment, not evidence of generalization or safety improvement. Results are exploratory, tied to the frozen model and authored development material, and subject to archived parity failure. No held-out records were accessed. SF-012, G7, CP3C, and other project safety holds remain in force. It does not validate clinical use.
