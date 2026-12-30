Implemente uma nova feature completa no projeto chamada `<FeatureName>` seguindo o *Golden Path* (`Articles`) e o Harness Engineering do repositório.

Instruções para o agente:
1. Leia `AGENTS.md` na raiz do repositório e o playbook mestre `00-scaffold-feature-playbook/SKILL.md`.
2. Siga rigorosamente a ordem sequencial das fases descritas no playbook (Fases 1 a 8), consultando as regras e skills individuais correspondentes e o `microsoft-learn` MCP para padrões modernos de `.NET 10`:
   - Entidade rica em `backend/src/Galvao.Domain/{Aggregate}Aggregate/Entities/` herdando `BaseEntity` (`private set`, construtores privados, factory `Create(...)` retornando `Result<T>`).
   - Casos de uso CQRS em `backend/src/Galvao.Application/UseCases/{Aggregate}/` e interface de repositório estendendo `IBaseEntityRepository<T>`.
   - Mapeamento Fluent API, `DbSet<T>` em `GalvaoDbContext` e repositório herdando `BaseEntityRepository<T>` (sem exclusão física).
   - Registros explícitos de DI nas camadas `Application` e `Infrastructure`.
   - Request DTOs e Controller herdando `ApiControllerBase` delegando para `HandleResult(...)`, sem `DbContext`, `HttpClient`, `File`, `Directory` ou `ZipArchive`.
   - Testes unitários com xUnit e Moq em `backend/tests/Galvao.UnitTests/`.
3. Ao concluir, execute:
   - `dotnet build Galvao.slnx --configuration Release`
   - `dotnet test Galvao.slnx --configuration Release` (unitários + `ArchitectureTests`)
   - Revisão independente em contexto separado com `.agents/skills/architecture-reviewer/SKILL.md`.
   - Se alterar `docs/`, execute `python3 docs/validate_okf.py`.
