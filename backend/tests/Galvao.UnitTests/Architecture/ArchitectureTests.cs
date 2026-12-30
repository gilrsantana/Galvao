using System.Reflection;
using Galvao.Application.Common.CQRS;
using Galvao.Domain.Base;
using Galvao.Infrastructure.Persistence;
using Galvao.Presentation.Controllers;
using NetArchTest.Rules;

namespace Galvao.UnitTests.Architecture;

public class ArchitectureTests
{
    private static readonly Assembly DomainAssembly = typeof(BaseEntity).Assembly;
    private static readonly Assembly ApplicationAssembly = typeof(ICommand).Assembly;
    private static readonly Assembly InfrastructureAssembly = typeof(GalvaoDbContext).Assembly;
    private static readonly Assembly PresentationAssembly = typeof(ApiControllerBase).Assembly;

    [Fact]
    public void Domain_ShouldNotDependOn_OuterLayersOrFrameworks()
    {
        var result = Types.InAssembly(DomainAssembly)
            .ShouldNot()
            .HaveDependencyOnAny(
                ApplicationAssembly.GetName().Name!,
                InfrastructureAssembly.GetName().Name!,
                PresentationAssembly.GetName().Name!,
                "Microsoft.EntityFrameworkCore",
                "Microsoft.AspNetCore")
            .GetResult();

        Assert.True(result.IsSuccessful,
            $"Domain layer dependency violation: {string.Join(", ", result.FailingTypeNames ?? [])}");
    }

    [Fact]
    public void Application_ShouldNotDependOn_InfrastructureOrPresentation()
    {
        var result = Types.InAssembly(ApplicationAssembly)
            .ShouldNot()
            .HaveDependencyOnAny(
                InfrastructureAssembly.GetName().Name!,
                PresentationAssembly.GetName().Name!,
                "Microsoft.EntityFrameworkCore")
            .GetResult();

        Assert.True(result.IsSuccessful,
            $"Application layer dependency violation: {string.Join(", ", result.FailingTypeNames ?? [])}");
    }

    [Fact]
    public void Controllers_ShouldNotDependOn_DbContextOrPersistence()
    {
        var result = Types.InAssembly(PresentationAssembly)
            .That()
            .ResideInNamespaceContaining("Controllers")
            .ShouldNot()
            .HaveDependencyOnAny(
                "Microsoft.EntityFrameworkCore",
                "Galvao.Infrastructure.Persistence")
            .GetResult();

        Assert.True(result.IsSuccessful,
            $"Architectural violation in Controllers: {string.Join(", ", result.FailingTypeNames ?? [])}");
    }

    [Fact]
    public void DomainEntities_ShouldNotExpose_PublicPropertySetters()
    {
        var entityTypes = Types.InAssembly(DomainAssembly)
            .That()
            .Inherit(typeof(BaseEntity))
            .GetTypes();

        var violations = new List<string>();
        foreach (var entityType in entityTypes)
        {
            var publicSetters = entityType
                .GetProperties(BindingFlags.Public | BindingFlags.Instance)
                .Where(p => p.SetMethod is { IsPublic: true })
                .Select(p => $"{entityType.Name}.{p.Name}");

            violations.AddRange(publicSetters);
        }

        Assert.Empty(violations);
    }
}
