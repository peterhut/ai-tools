# Keep material implementation decisions in the coordinator thread

Slice implementers decide reversible details within the aligned spec. The coordinator brings shared contract changes, invalidated premises with material consequences, and costly choices that constrain other slices to the user before dependent work proceeds. This preserves parallel progress while avoiding expensive rework from binding other slices to an unapproved choice. [Issue #20](https://github.com/peterhut/ai-tools/issues/20)

If a warranted council cannot convene independent reviewers, the coordinator explains the gap and gives its own assessment. The user decides whether affected work can proceed, and unaffected work can continue.
