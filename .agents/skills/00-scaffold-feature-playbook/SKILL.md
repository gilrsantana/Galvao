---
name: scaffold-feature-playbook
description: Master playbook to guide the chronological creation of a new feature (domain, use cases, DB mapping, DI, controller, tests, OKF docs, and harness validation) by linking individual skills.
---

# Playbook: Scaffolding a New Feature Slice

Use this playbook when you need to add a new entity or feature to the application. You must follow the steps below sequentially, utilizing the individual referenced skills and following the canonical *Golden Path* (`Articles`).

All paths below are relative to the repository root.

---

## The Scaffolding Sequence Checklist

### Phase 1: Core Domain Modeling
- [ ] Create the domain entity under `backend/src/Galvao.Domain/{Aggregate}Aggregate/Entities/` inheriting from `BaseEntity` (`Galvao.Domain.Base`) with `private set`, private EF constructor, and static `Create(...)` factory returning `Result<T>`.
  - Refer to skill: [01-create-domain-entity](../01-create-domain-entity/SKILL.md)

### Phase 2: Application Use Cases
- [ ] Define the repository interface extending `IBaseEntityRepository<T>` in `backend/src/Galvao.Application/Common/Interfaces/`.
- [ ] Implement Commands, Queries, and Response records under `backend/src/Galvao.Application/UseCases/{Aggregate}/`.
- [ ] Write Handlers implementing `ICommandHandler` or `IQueryHandler` with SLAP and manual mappings (no `DbContext`, `HttpClient`, `File`, `Directory`, or `ZipArchive`).
  - Refer to skill: [02-create-use-case](../02-create-use-case/SKILL.md)

### Phase 3: Infrastructure and Database Mapping
- [ ] Add `DbSet<TEntity>` to `backend/src/Galvao.Infrastructure/Persistence/GalvaoDbContext.cs`.
- [ ] Add the Fluent API configuration under `backend/src/Galvao.Infrastructure/Persistence/Configurations/`.
- [ ] Create the repository inheriting from `BaseEntityRepository<TEntity>` in `backend/src/Galvao.Infrastructure/Persistence/Repositories/`.
  - Refer to skill: [04-create-infrastructure-mapping](../04-create-infrastructure-mapping/SKILL.md)

### Phase 4: Dependency Injection Wiring
- [ ] Register the CQRS handlers in `backend/src/Galvao.Application/Extensions/DependencyInjection.cs` (`AddCommands()` / `AddQueries()`).
- [ ] Register the repository mapping in `backend/src/Galvao.Infrastructure/Extensions/DependencyInjection.cs`.
  - Refer to skill: [05-configure-dependency-injection](../05-configure-dependency-injection/SKILL.md)

### Phase 5: Exposing the API
- [ ] Define Request DTOs in `backend/src/Galvao.Presentation/Requests/{Aggregate}/`.
- [ ] Create the Controller inheriting from `ApiControllerBase` in `backend/src/Galvao.Presentation/Controllers/`.
- [ ] Inject only `ICommandHandler`/`IQueryHandler`, delegate outcomes via `HandleResult`, and add `[ProducesResponseType]` attributes.
  - Refer to skill: [06-create-api-controller](../06-create-api-controller/SKILL.md)

### Phase 6: Verification and Unit Testing
- [ ] Write unit tests for domain logic and application handlers using xUnit and `Moq` under `backend/tests/Galvao.UnitTests/`.
  - Refer to skill: [07-create-unit-test](../07-create-unit-test/SKILL.md)

### Phase 7: Harness Validation & Independent Review
- [ ] Run `dotnet build Galvao.slnx --configuration Release` and confirm zero errors (Roslyn analyzers + `BannedApiAnalyzers` `RS0030`).
- [ ] Run `dotnet test Galvao.slnx --configuration Release` and confirm all unit tests and `ArchitectureTests` (`NetArchTest.Rules`) pass.
- [ ] Run an independent review in a separate subagent/clean context using `.agents/skills/architecture-reviewer/SKILL.md`.

### Phase 8: Documentation & OKF Compliance (when updating `docs/`)
- [ ] Document new entities, CQRS commands/queries, endpoints, or background jobs in `docs/` with valid OKF YAML frontmatter.
- [ ] Update sub-index pages (`index.md`) and `docs/log.md`.
- [ ] Run `python3 docs/validate_okf.py` to confirm conformance.
  - Refer to rule: [13-open-knowledge-format](../../rules/13-open-knowledge-format.md)
  - Refer to skill: [12-manage-okf-documentation](../12-manage-okf-documentation/SKILL.md)
