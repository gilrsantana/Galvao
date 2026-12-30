---
name: create-domain-entity
description: Create a rich domain model C# entity under an Aggregate folder inheriting from BaseEntity, using private constructors, static factory creation methods, and UUID v7.
---

# Skill: Creating a Rich Domain Entity

This skill guides you through creating a domain entity following the project's Rich Domain Model and `BaseEntity` standards (see `backend/src/Galvao.Domain/ArticleAggregate/Entities/Article.cs` as the *Golden Path*).

---

## Steps

### 1. File Location & Namespace
- Create a file inside `backend/src/Galvao.Domain/{Aggregate}Aggregate/Entities/{EntityName}.cs`.
- Namespace must be `Galvao.Domain.{Aggregate}Aggregate.Entities`.

### 2. Base Class Inheritance
- Import `Galvao.Domain.Base` and `Galvao.Shared`.
- Inherit from `BaseEntity` (`backend/src/Galvao.Domain/Base/BaseEntity.cs`), which provides:
  - `Id` (`Guid` initialized with `Guid.CreateVersion7()`).
  - `CreatedAt` (`DateTime`), `UpdatedAt` (`DateTime?`), and `Active` (`bool`).
  - Methods: `Update()` (virtual), `Activate()`, and `UnActivate()`.
- Note: For new timestamp fields in domain logic, prefer `DateTime.UtcNow` (or `TimeProvider`) over `DateTime.Now`.

### 3. Properties Encapsulation
- Define all properties with public getters and private setters (`{ get; private set; }`).
- `ArchitectureTests` enforces that `BaseEntity` subclasses expose **zero** public property setters.

### 4. Dual Constructor Pattern
- Provide a `private` parameterless constructor for EF Core materialization, calling `: base()`.
- Provide a `private` parameterized constructor to assign values, calling `: base()`.

### 5. Static Factory Method & Mutations
- Expose a `public static Result<{EntityName}> Create(...)` factory method returning `Result.Failure<{EntityName}>(...)` on invariant failures.
- Mutate state only via expressive business methods that validate invariants and call `Update()`.

---

## Code Template

```csharp
using Galvao.Domain.Base;
using Galvao.Shared;

namespace Galvao.Domain.CategoryAggregate.Entities;

public class Category : BaseEntity
{
    public string Name { get; private set; }
    public string Slug { get; private set; }

    // EF Core Constructor
    private Category() : base()
    {
        Name = string.Empty;
        Slug = string.Empty;
    }

    private Category(string name, string slug) : base()
    {
        Name = name;
        Slug = slug;
    }

    public static Result<Category> Create(string name, string slug)
    {
        if (string.IsNullOrWhiteSpace(name))
            return Result.Failure<Category>(new Error("Category.NameRequired", "Category name is required."));

        if (string.IsNullOrWhiteSpace(slug))
            return Result.Failure<Category>(new Error("Category.SlugRequired", "Category slug is required."));

        return new Category(name, slug);
    }

    public Result UpdateDetails(string name, string slug)
    {
        if (string.IsNullOrWhiteSpace(name))
            return Result.Failure(new Error("Category.NameRequired", "Category name cannot be empty."));

        if (string.IsNullOrWhiteSpace(slug))
            return Result.Failure(new Error("Category.SlugRequired", "Category slug cannot be empty."));

        Name = name;
        Slug = slug;
        Update();

        return Result.Success();
    }
}
```
