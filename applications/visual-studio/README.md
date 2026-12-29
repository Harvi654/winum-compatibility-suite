# Visual Studio 2022 Community

[Catalog](../README.md) · [Sources](../../docs/sources.md) · [Record a run](../../framework/reporting/report.md)

**Research target** — WPF, Framework 4.8, installer and MEF. Supply licensed media locally. No support status is implied.

## Procedure

Start with Build Tools on a clean image. Record bootstrapper startup, catalog load, selected workload IDs, package plan, download/cache and installation. Verify MSBuild with a minimal local build. Add one component, repair and remove it.

For Community, choose .NET desktop development. Open the IDE, create a WPF project, edit XAML, compile and launch. Check keyboard navigation, docking, text layout and child-process completion. Test an owned VSIX separately. Compare the package inventory before and after repair.

## Interpreting the run

An installer pass requires the requested inventory. An IDE pass needs a working editor. A build pass needs the resulting program to perform the intended action. Stop at the first unmet prerequisite and isolate it.
