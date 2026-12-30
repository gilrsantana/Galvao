# Galvao Engineering Harness & Architecture Invariants

Estas diretrizes aplicam-se a toda alteração no repositório `galvao` (em especial ao backend `.NET 10`).
Regras detalhadas complementares estão em `.agents/rules/`, playbooks em `.agents/skills/` e templates em `.agents/templates/`:
- **Backend (.NET 10)**: `.agents/skills/00-scaffold-feature-playbook/SKILL.md`, `.agents/rules/01` a `09`, `12` (Hangfire).
- **Testes & Qualidade**: `.agents/rules/10-testing.md`, `.agents/skills/07-create-unit-test/SKILL.md`, `.agents/skills/architecture-reviewer/SKILL.md`, `.agents/skills/harness-audit/SKILL.md`.
- **Frontend (Angular + Tailwind v4)**: `.agents/rules/11-tailwind-v4-styling.md`, `.agents/skills/09-angular-frontend-framework-definitions/SKILL.md`, `.agents/skills/10-angular-feature-scaffolding/SKILL.md`.
- **Documentação (OKF)**: `.agents/rules/13-open-knowledge-format.md`, `.agents/skills/12-manage-okf-documentation/SKILL.md`.

## 1. Orientar não basta — Fiscalize
- Restrições críticas de arquitetura e estilo são fiscalizadas por travas executáveis:
  - `backend/Directory.Build.props` (`AnalysisLevel=latest-recommended`, `EnforceCodeStyleInBuild=true`, `NuGetAudit=true`)
  - `NetArchTest.Rules` em `backend/tests/Galvao.UnitTests/Architecture/`
  - `Microsoft.CodeAnalysis.BannedApiAnalyzers` + `backend/BannedSymbols.txt` em `Galvao.Application` e `Galvao.Presentation`
  - Gate de CI em `.github/workflows/ci-backend.yml`
- Todo novo guardrail deve ser validado com uma **violação proposital** antes de ser aprovado.

## 2. Padrões Oficiais via Microsoft Learn MCP
- Antes de introduzir ou alterar padrões de `.NET 10`, EF Core, Native OpenAPI (`Microsoft.AspNetCore.OpenApi` + `Scalar`), `ProblemDetails`, `IOptions` ou Hangfire, consulte o MCP `microsoft-learn` (`microsoft_docs_search` / `microsoft_code_sample_search` com `language: "csharp"`).

## 3. Clean Architecture & Information Hiding
- **Domain (`Galvao.Domain`)**: zero dependências em `Application`, `Infrastructure`, `Presentation`, EF Core ou ASP.NET Core. Entidades herdam `BaseEntity`, usam `private set`, construtor privado para EF Core e factory `Create(...)` retornando `Result<T>`.
- **Application (`Galvao.Application`)**: zero dependências em `Infrastructure` ou `Presentation`. Orquestra casos de uso via `ICommandHandler`/`IQueryHandler` e interfaces de repositório.
- **Presentation (`Galvao.Presentation`)**: referencia `Infrastructure` exclusivamente para o Composition Root (`Configurations/DependencyInjection.cs`). Controllers devem herdar `ApiControllerBase`, injetar apenas handlers e mapear retornos via `HandleResult(...)` — **proibido** usar `GalvaoDbContext`, `DbContext`, LINQ/SQL ou clientes HTTP externos em Controllers.
- **SLAP & Sem Falsa Refatoração**: mantenha métodos no mesmo nível de abstração com *early returns*. Extrair um método `private` no Controller ou Handler **não** resolve acoplamento de camada.

## 4. Golden Path (Feature de Referência)
Siga o fluxo vertical completo de `Articles` como referência canônica:
- Domain: `backend/src/Galvao.Domain/ArticleAggregate/Entities/Article.cs`
- Application: `backend/src/Galvao.Application/UseCases/Articles/`
- Infrastructure: `backend/src/Galvao.Infrastructure/Persistence/Repositories/ArticleRepository.cs`
- Presentation: `backend/src/Galvao.Presentation/Controllers/ArticlesController.cs`
- Tests: `backend/tests/Galvao.UnitTests/Application/CreateArticleCommandHandlerTests.cs`

## 5. Engineering Definition of Done (DoD)
1. `dotnet build Galvao.slnx` sem novos warnings arquiteturais ou erros de analisadores.
2. `dotnet test Galvao.slnx` passando 100% (unitários + testes de arquitetura).
3. Revisão independente via `.agents/skills/architecture-reviewer/SKILL.md` (em subagente/contexto separado) para mudanças não triviais; auditoria periódica via `.agents/skills/harness-audit/SKILL.md`.
