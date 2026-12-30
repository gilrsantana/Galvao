---
name: harness-audit
description: >-
  Audit the Galvao .NET/C# repository's AI artifacts (AGENTS.md, .agents/rules, skills)
  and executable guardrails (NetArchTest, Roslyn analyzers, Directory.Build.props,
  BannedApiAnalyzers, NuGet Audit, CI) against Harness Engineering principles.
---

# Skill: .NET Harness Audit

Perform a read-only audit of the repository's Harness Engineering posture.

## Steps

1. **Run .NET Solution & Guardrail Detection**
   - Execute the local detector script on the repository root:
     ```bash
     python3 .agents/skills/harness-audit/scripts/detect_stack.py .
     ```
   - Run NuGet vulnerability audit:
     ```bash
     dotnet list Galvao.slnx package --vulnerable --include-transitive
     ```

2. **Inspect AI Artifacts**
   - Check discoverability (`AGENTS.md`, `.agents/rules/`, `.agents/skills/`, `.agents/templates/`).
   - Check explicit coverage of: *Information Hiding*, *SLAP*, *Anti-Fake-Refactoring*, *Golden Path* (`Articles`), *Engineering DoD*, and `microsoft-learn` MCP usage for modern `.NET 10` patterns.

3. **Verify Executable Enforcement**
   - Confirm whether documented rules have real automated checks:
     - `NetArchTest.Rules` in `backend/tests/Galvao.UnitTests/Architecture/ArchitectureTests.cs`
     - `backend/Directory.Build.props` (`AnalysisLevel`, `EnforceCodeStyleInBuild`, `NuGetAudit`)
     - `BannedSymbols.txt` + `Microsoft.CodeAnalysis.BannedApiAnalyzers`
     - CI PR gate in `.github/workflows/ci-backend.yml`

4. **Produce Audit Report**
   - Summarize **Strengths**, **Critical Gaps** (ranked by risk), and **Concrete Next Actions**.
