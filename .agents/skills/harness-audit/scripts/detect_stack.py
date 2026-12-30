#!/usr/bin/env python3
"""Detects .NET/C# solution structure, TargetFrameworks, analyzers, arch tests, and CI."""

import json
import re
import sys
from pathlib import Path


def detect_dotnet(root: Path) -> dict:
    ignored = {"bin", "obj", ".git", "node_modules", ".vs", ".idea"}
    slns = [
        str(p.relative_to(root))
        for p in list(root.rglob("*.sln")) + list(root.rglob("*.slnx"))
        if not any(part in ignored for part in p.parts)
    ]
    csproj_files = sorted(
        p for p in root.rglob("*.csproj") if not any(part in ignored for part in p.parts)
    )

    projects = []
    has_arch_tests = False
    has_roslyn_analyzers = False
    has_banned_api = False

    for p in csproj_files:
        text = p.read_text(encoding="utf-8", errors="ignore")
        tfm_match = re.search(r"<TargetFramework(?:s)?>([^<]+)</TargetFramework(?:s)?>", text)
        refs = re.findall(r'<ProjectReference\s+Include="([^"]+)"', text)
        pkgs = re.findall(r'<PackageReference\s+Include="([^"]+)"', text)

        if any(k in pkgs for k in ["NetArchTest.Rules", "TngTech.ArchUnitNET", "TngTech.ArchUnitNET.xUnit"]):
            has_arch_tests = True
        if any(k in text for k in ["EnableNETAnalyzers", "AnalysisLevel", "StyleCop.Analyzers", "SonarAnalyzer.CSharp", "Meziantou.Analyzer"]):
            has_roslyn_analyzers = True
        if "Microsoft.CodeAnalysis.BannedApiAnalyzers" in text:
            has_banned_api = True

        projects.append({
            "path": str(p.relative_to(root)),
            "target_framework": tfm_match.group(1) if tfm_match else "unknown",
            "project_references": refs,
            "packages": pkgs,
        })

    ai_artifacts = [c for c in ["AGENTS.md", "GEMINI.md", "CLAUDE.md", ".agents", ".gemini"] if (root / c).exists()]
    gh = root / ".github" / "workflows"
    ci_workflows = sorted(p.name for p in gh.glob("*.y*ml")) if gh.exists() else []

    dotnet_dirs = {root}
    for p in csproj_files:
        curr = p.parent
        while curr != root and root in curr.parents:
            dotnet_dirs.add(curr)
            curr = curr.parent
    for s in slns:
        dotnet_dirs.add((root / s).parent)

    dir_build_props = sorted(
        str(d.relative_to(root) / "Directory.Build.props") if d != root else "Directory.Build.props"
        for d in dotnet_dirs
        if (d / "Directory.Build.props").exists()
    )
    for props_rel in dir_build_props:
        props_text = (root / props_rel).read_text(encoding="utf-8", errors="ignore")
        if any(k in props_text for k in ["EnableNETAnalyzers", "AnalysisLevel", "AnalysisMode", "StyleCop.Analyzers", "SonarAnalyzer.CSharp", "Meziantou.Analyzer"]):
            has_roslyn_analyzers = True
        if "Microsoft.CodeAnalysis.BannedApiAnalyzers" in props_text:
            has_banned_api = True
    editorconfigs = sorted(
        str(d.relative_to(root) / ".editorconfig") if d != root else ".editorconfig"
        for d in dotnet_dirs
        if (d / ".editorconfig").exists()
    )
    solution_formats = sorted({Path(s).suffix.lstrip(".") for s in slns})

    return {
        "root": str(root),
        "solutions": slns,
        "solution_formats": solution_formats,
        "ai_artifacts": ai_artifacts,
        "has_agents_md": (root / "AGENTS.md").exists(),
        "ci_workflows": ci_workflows,
        "has_directory_build_props": bool(dir_build_props),
        "directory_build_props_paths": dir_build_props,
        "has_editorconfig": bool(editorconfigs),
        "editorconfig_paths": editorconfigs,
        "has_arch_tests": has_arch_tests,
        "has_roslyn_analyzers": has_roslyn_analyzers,
        "has_banned_api_analyzers": has_banned_api,
        "projects": projects,
    }


if __name__ == "__main__":
    target = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd().resolve()
    print(json.dumps(detect_dotnet(target), indent=2, ensure_ascii=False))
