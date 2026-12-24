# Matriks Diferensiasi (Differentiation Matrix)

| Engineering Problem | Existing Approaches | Identified Limitation | Candice Proposal | Technical Distinction | Expected Improvement | Validation Method |
|---|---|---|---|---|---|---|
| **False Completion Claims** | Prompt instructions ("Be honest") | Ignored when context fills up | **Evidence-Driven Completion (EDC)** | Programmatic gates requiring test artifacts before release | Zero false completions | Automated evaluation suite |
| **Context Degradation** | Append-only history / auto-compact | Loses early instructions / expensive | **Persistent Compounding Wiki (PPCK)** | External structured markdown wiki updated incrementally | Stable context across sessions | Multi-session task benchmark |
| **Rigid Workflows** | Same process for all tasks | Slow for simple bugs, weak for complex features | **Adaptive Engineering Workflow (AEW)** | Dynamic workflow selection based on task risk/complexity | Optimal token & time efficiency | Comparative trial timing & error rate |
| **Hidden Blast Radius** | Manual review / grep | Misses transitive dependents | **AST-Guided Blast Radius Checker (ABRC)** | Automated AST dependency graph scan prior to patching | Reduced regression defects | Defect injection benchmark |
