# Rule: Formatting, Syntax, and Coding Style Standards

## Metadata
- **ID**: RULE-001-FORMATTING-SYNTAX
- **Scope**: Entire Solution
- **Target Language**: C# (.NET 10)
- **Status**: Active

## Overview
This rule outlines the syntax, formatting, indentation, and structural conventions of C# files across the solution. It ensures code readability and visual consistency across all layers.

---

## 1. Indentation & Spacing
- **Indentation**: Use **4 spaces** (never use physical tabs).
- **Line Endings**: LF or CRLF (consistent per file). Ensure a single blank line at the end of every file.
- **Max Line Length**: Limit lines to approximately 120 characters where possible.

---

## 2. Braces and Whitespace
- **Brace Style**: Use **Allman style** (braces on new lines) for classes, namespaces, methods, and control statements.
- **Empty Lines**:
  - One blank line between properties, methods, and constructor definitions.
  - No double empty lines inside methods.
  - A blank line after `using` directives.

### Example:
```csharp
namespace Galvao.Domain.Entities;

public class Sample
{
    public Guid Id { get; private set; }

    public string Name { get; private set; }

    public void DoSomething()
    {
        if (string.IsNullOrEmpty(Name))
        {
            return;
        }

        // Logic here
    }
}
```

---

## 3. Namespace Style
- Always use **file-scoped namespaces** to reduce nesting depth.
- Example:
  ```csharp
  namespace Galvao.Domain.Entities;
  ```

---

## 4. Language Features and Types
- **Nullable Reference Types**: Enable Nullable context globally (`#nullable enable` or `<Nullable>enable</Nullable>` in `.csproj`). All nullable reference types must be explicitly marked with `?`.
- **Records**: Use positional `record` types for immutable Data Transfer Objects (DTOs), requests, commands, and queries.
  ```csharp
  public record UserDto(Guid Id, string Email, string DisplayName);
  ```
- **Target-Typed New**: Use target-typed new expressions (`new()`) when the type is obvious.
  ```csharp
  List<string> tags = new();
  ```
- **Implicit Usings**: Enabled globally. Do not include standard system imports unless required. Maintain using directives at the top of the file, organized alphabetically.

---

## 5. Naming Conventions
- **Classes / Records / Interfaces**: PascalCase. Interfaces must start with `I`.
- **Methods / Properties**: PascalCase.
- **Private Fields**: camelCase with an underscore prefix (`_value`).
- **Local Variables / Parameters**: camelCase.
- **Constants**: UPPER_SNAKE_CASE.

---

## 6. Method Design & Single Level of Abstraction (SLAP)
- **Single Level of Abstraction**: Keep all statements within a method at the same level of abstraction. Do not mix high-level orchestration (*what* the flow does) with low-level implementation details (*how* a step is computed, formatted, or mapped) in the same block.
- **Use Cases & Domain Methods**: Public entry points (such as `Handle` in Application handlers or rich Domain entity methods) should read as a clear step-by-step narrative, delegating complex calculations, data transformations, or multi-step validations to well-named private helper methods.
- **Early Returns**: Prefer guard clauses and early returns over deeply nested `if` blocks to keep control flow flat.
- **Pragmatism**: Only extract a helper method when it improves readability or separates distinct abstraction levels; avoid over-fragmenting trivial 1–2 line expressions used once with no semantic gain.

### Example:
```csharp
public async Task<Result<OrderDto>> Handle(CreateOrderCommand command, CancellationToken ct)
{
    if (!command.Items.Any())
    {
        return Result.Failure<OrderDto>(OrderErrors.Empty);
    }

    Order order = BuildOrder(command);
    await _orderRepository.AddAsync(order, ct);
    await _unitOfWork.SaveChangesAsync(ct);

    return Result.Success(MapToDto(order));
}
```

