> **Nota:** Template histórico de *greenfield* (criação de um projeto do zero). Para implementar novas funcionalidades neste repositório (`galvao`), utilize [scafold-feature-prompt-template.md](./scafold-feature-prompt-template.md) e siga `AGENTS.md`.

Por favor, registre ou utilize um subagente arquiteto para criar a estrutura de um novo projeto .NET:

Orientações para o subagente:
1. Leia as regras de codificação em ordem numérica para entender os padrões do projeto (Allman braces, file-scoped namespaces, padrão `Result`, validações, etc.).
2. Leia as skills de `01` a `07` em ordem sequencial.
3. Antes de começar a gerar os arquivos, pergunte:
   - O nome da solução/projeto (ex: "StoreBackend").
   - Qual tecnologia de banco de dados relacional será usada (PostgreSQL, SQL Server, MySQL, SQLite ou Oracle) para instalar os pacotes NuGet corretos.
   - A Connection String de comunicação com esse banco de dados.
4. Execute a criação das camadas do projeto (Clean Architecture), o mapeamento do banco de dados com `DatabaseOptions`, a injeção de dependência modular, a criação dos Controllers e os testes de unidade com Moq conforme instruído nas skills.
5. Ao final, execute `dotnet build` e `dotnet test` para garantir que o projeto compila e passa nos testes e travas de arquitetura.
