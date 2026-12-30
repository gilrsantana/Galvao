---
name: create-use-case
description: Create a CQRS Use Case (Command/Query, Handler, DTOs, and mappings) and register it in DI.
---

# Skill: Creating a CQRS Use Case

This skill guides you through implementing a Use Case (CQRS pattern) without MediatR.

---

## Steps

### 1. Identify Folders
Organize code in `backend/src/Galvao.Application/UseCases/{AggregateName}/` (see `Articles/` as the *Golden Path*):
- Repository interface extending `IBaseEntityRepository<T>` in `backend/src/Galvao.Application/Common/Interfaces/I{Entity}Repository.cs`.
- Commands in `Commands/` (e.g., `CreateProductCommand.cs`).
- Command Handlers in `CommandHandlers/` (e.g., `CreateProductCommandHandler.cs`).
- Queries and Response DTOs in `Queries/` (e.g., `GetProductByIdQuery.cs`, `ProductResponse.cs`).
- Query Handlers in `QueryHandlers/` (e.g., `GetProductByIdQueryHandler.cs`).

### 2. Define Command / Query (Positional Records)
Commands mutate state, queries retrieve data.
- **Example Command** (with return value):
  ```csharp
  using Galvao.Application.Common.CQRS;
  using Galvao.Shared;

  namespace Galvao.Application.UseCases.Products.Commands;

  public record CreateProductCommand(string Name, decimal Price) : ICommand<Guid>;
  ```

- **Example Query**:
  ```csharp
  using Galvao.Application.Common.CQRS;
  using Galvao.Shared;

  namespace Galvao.Application.UseCases.Products.Queries;

  public record GetProductByIdQuery(Guid ProductId) : IQuery<ProductResponse>;
  ```

### 3. Create the Response/DTO
- Place response records in `Queries/` or adjacent folders as positional `record` types:
  ```csharp
  namespace Galvao.Application.UseCases.Products.Queries;

  public record ProductResponse(Guid Id, string Name, decimal Price, DateTime CreatedAt);
  ```

### 4. Create the Handler
- Create class implementing `ICommandHandler<TCommand>` or `ICommandHandler<TCommand, TResponse>` or `IQueryHandler<TQuery, TResponse>`.
- Keep `Galvao.Application` strictly free of `Galvao.Infrastructure`, `Microsoft.EntityFrameworkCore`, `HttpClient`, `File`, `Directory`, and `ZipArchive` (enforced by `BannedSymbols.txt` and `ArchitectureTests`).
- Injected dependencies must use private readonly fields with an underscore prefix (`_productRepository`).
- Inside the method:
  1. Fetch data / execute validations. Return `Result.Failure` early on failure.
  2. Perform mutations using domain entity methods.
  3. Call `_unitOfWork.SaveChangesAsync(cancellationToken)` on mutations.
  4. Perform manual mapping (no AutoMapper/Mapperly) to DTOs or response types.
  5. Return `Result.Success(...)`.

- **Example Handler**:
  ```csharp
  using Galvao.Application.Common.CQRS;
  using Galvao.Application.Common.Interfaces;
  using Galvao.Application.UseCases.Products.Commands;
  using Galvao.Shared;

  namespace Galvao.Application.UseCases.Products.CommandHandlers;

  public class CreateProductCommandHandler : ICommandHandler<CreateProductCommand, Guid>
  {
      private readonly IProductRepository _productRepository;
      private readonly IUnitOfWork _unitOfWork;

      public CreateProductCommandHandler(IProductRepository productRepository, IUnitOfWork unitOfWork)
      {
          _productRepository = productRepository;
          _unitOfWork = unitOfWork;
      }

      public async Task<Result<Guid>> HandleAsync(CreateProductCommand command, CancellationToken cancellationToken = default)
      {
          var existingProduct = await _productRepository.GetByNameAsync(command.Name, cancellationToken);
          if (existingProduct is not null)
              return Result.Failure<Guid>(new Error("Product.NameNotUnique", "Product name must be unique."));

          var productResult = Product.Create(command.Name, command.Price);
          if (productResult.IsFailure)
              return Result.Failure<Guid>(productResult.Error);

          await _productRepository.AddAsync(productResult.Value, cancellationToken);
          await _unitOfWork.SaveChangesAsync(cancellationToken);

          return productResult.Value.Id; // Relies on implicit conversion to Result<Guid>
      }
  }
  ```

### 5. Explicit DI Registration
- Open `backend/src/Galvao.Application/Extensions/DependencyInjection.cs`.
- Register your handler in `AddCommands()` or `AddQueries()`:
  ```csharp
  .AddScoped<ICommandHandler<CreateProductCommand, Guid>, CreateProductCommandHandler>()
  ```
