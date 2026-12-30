---
name: create-api-controller
description: Create an API Controller inheriting from ApiControllerBase, using Request DTOs, constructor injection for CQRS handlers, HandleResult mapping, and OpenAPI annotations.
---

# Skill: Creating an API Controller

This skill guides you through implementing HTTP controllers in `Galvao.Presentation`, aligned with the *Golden Path* (`backend/src/Galvao.Presentation/Controllers/ArticlesController.cs`).

---

## Steps

### 1. Request DTOs & Controller Location
- Define HTTP request records inside `backend/src/Galvao.Presentation/Requests/{Aggregate}/` (e.g., `CreateCategoryRequest.cs`).
- Create the controller inside `backend/src/Galvao.Presentation/Controllers/{Name}sController.cs` under namespace `Galvao.Presentation.Controllers`.

### 2. Base Configuration & Guardrails
- Inherit from `ApiControllerBase` (which applies `[ApiController]`, `[Authorize]`, and `[Route("api/[controller]")]`).
- Add `[AllowAnonymous]` or `[Authorize(Roles = "Admin")]` explicitly on individual actions as required.
- Inject **only** `ICommandHandler` / `IQueryHandler` abstractions. Never reference `GalvaoDbContext`, `DbContext`, repositories, `HttpClient`, `File`, `Directory`, or `ZipArchive` (enforced by `ArchitectureTests` and `BannedSymbols.txt`).

### 3. Implement Endpoint Actions
- Return `Task<IActionResult>`.
- Map Request DTOs to Commands/Queries, call `await _handler.HandleAsync(..., cancellationToken)`, and return `HandleResult(result)` consistently.
- Decorate actions with `[ProducesResponseType]` attributes for OpenAPI/Scalar metadata.

---

## Code Template

```csharp
using Galvao.Application.Common.CQRS;
using Galvao.Application.UseCases.Categories.Commands;
using Galvao.Application.UseCases.Categories.Queries;
using Galvao.Presentation.Requests.Categories;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace Galvao.Presentation.Controllers;

public class CategoriesController : ApiControllerBase
{
    private readonly ICommandHandler<CreateCategoryCommand, Guid> _createHandler;
    private readonly IQueryHandler<GetCategoryByIdQuery, CategoryResponse> _getByIdHandler;

    public CategoriesController(
        ICommandHandler<CreateCategoryCommand, Guid> createHandler,
        IQueryHandler<GetCategoryByIdQuery, CategoryResponse> getByIdHandler)
    {
        _createHandler = createHandler;
        _getByIdHandler = getByIdHandler;
    }

    [HttpGet("{id:guid}")]
    [AllowAnonymous]
    [ProducesResponseType(typeof(CategoryResponse), StatusCodes.Status200OK)]
    [ProducesResponseType(typeof(ProblemDetails), StatusCodes.Status404NotFound)]
    public async Task<IActionResult> GetById(Guid id, CancellationToken cancellationToken)
    {
        var result = await _getByIdHandler.HandleAsync(new GetCategoryByIdQuery(id), cancellationToken);
        return HandleResult(result);
    }

    [HttpPost]
    [Authorize(Roles = "Admin")]
    [ProducesResponseType(typeof(Guid), StatusCodes.Status200OK)]
    [ProducesResponseType(typeof(ProblemDetails), StatusCodes.Status400BadRequest)]
    [ProducesResponseType(typeof(ProblemDetails), StatusCodes.Status401Unauthorized)]
    public async Task<IActionResult> Create([FromBody] CreateCategoryRequest request, CancellationToken cancellationToken)
    {
        var result = await _createHandler.HandleAsync(
            new CreateCategoryCommand(request.Name, request.Slug),
            cancellationToken);
        return HandleResult(result);
    }
}
```
