---
name: architecture-reviewer
description: >-
  Perform an independent .NET/C# architectural and code-quality review of a diff, PR,
  or feature slice in a clean context separate from the implementer. Checks Clean
  Architecture, Information Hiding, SLAP, fake refactoring, and modern .NET patterns
  (using microsoft-learn MCP when verifying framework idioms).
---

# Skill: Independent .NET Architecture Reviewer

Use this skill in a **separate subagent / clean context** after implementation.

## Review Checklist

1. **Layer Boundaries & Information Hiding**
   - Are `GalvaoDbContext`, `DbContext`, LINQ/SQL queries, `ZipArchive`/`Stream`, `HttpClient`, or secret vaults confined to `Galvao.Infrastructure`?
   - Do Controllers inherit `ApiControllerBase`, inject only `ICommandHandler`/`IQueryHandler`, and map outcomes via `HandleResult(...)`?
   - Do Domain entities inherit `BaseEntity` and encapsulate state (`private set`, factory `Create` returning `Result<T>`, business methods)?

2. **SLAP & Method Cohesion**
   - Does each `HandleAsync`, controller action, and domain method stay at a single level of abstraction?
   - Are guard clauses / early returns used to keep nesting shallow?

3. **Anti-"Fake Refactoring" Check**
   - Did the author merely move a `DbContext` query or `Stream`/infrastructure logic into a `private` method inside the Controller or Handler? If so, mark as **REPROVADO** and require moving it to the proper layer.

4. **Modern .NET Verification (`microsoft-learn` MCP)**
   - When uncertain about a modern `.NET 10` idiom (e.g., Native OpenAPI, EF Core tracking/projections, `IOptions`, `TimeProvider`, `Guid.CreateVersion7`), verify against `microsoft-learn` MCP instead of guessing.

5. **Golden Path & Test Integrity**
   - Does the change follow the repository's *Golden Path* (`Articles`: `Article.cs` → `UseCases/Articles/` → `ArticleRepository.cs` → `ArticlesController.cs` → `CreateArticleCommandHandlerTests.cs`) rather than copying an existing shortcut?
   - Do unit and architecture tests (`ArchitectureTests.cs`) assert real invariants without weakened assertions?

## Output Format
- **Verdict**: `APROVADO` or `REPROVADO`
- **Findings**: List each issue with `[File:Line]`, `Principle Violated`, `Why it matters`, and `Recommended Fix`.
