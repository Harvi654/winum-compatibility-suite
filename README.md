# Winum Compatibility Suite

<p align="center">
  <img src="docs/images/penguin-on-beam.png" alt="Pixel-art penguin in a hard hat drinking wine on a simply supported beam coloured by stress" width="480">
</p>


How much of a Windows workflow survives a change of runtime? This project compares **Windows 10 and 11, upstream Wine and [Winum](https://github.com/Harvi654/winum)** using the same inputs and observable results. Wine Staging, Proton and other builds can join a comparison when their environment is recorded.

A setup wizard can finish with missing components. A CAD assembly can open with parts missing from the view. Each test asks a narrower question that another person can answer independently.

> **Project status — research and manual protocols.** The catalog describes planned coverage. No automated Windows runner, reference measurements or application certifications ship with this initial tree. Historical findings from other repositories are identified separately.

## Start here

| I want to… | Read |
| --- | --- |
| Make a first comparison without commercial software | [Manual popup and focus test](tests/wpf/README.md) |
| Investigate an installer failure | [MSI transactions](tests/msi/README.md) · [Bootstrapper experiments](tests/installers/README.md) |
| Compare runtime generations | [.NET Framework](tests/dotnet-framework/README.md) · [Modern .NET](tests/dotnet/README.md) |
| Choose an application to stress a subsystem | [Application catalog](applications/README.md) |
| Test whether a model survives editing and export | [CAD round trips](docs/cad-integrity.md) |
| Record a result or report a difference | [Method](docs/method.md) · [Report template](framework/reporting/report.md) |
| Understand the project direction | [Research review](docs/research.md) · [Roadmap](docs/roadmap.md) · [Sources](docs/sources.md) |

## First comparison

1. Choose one case in the [test index](tests/README.md). Copy the [report](framework/reporting/report.md) into a local results directory.
2. Run the same fixture on native Windows first. Record the observed values, the exact build and a control that proves the observation works.
3. Repeat in separate clean prefixes on upstream Wine and Winum built from the same Wine version. Keep the display driver, hardware, dependencies and input unchanged.
4. Save the first differing operation. Follow the [verdict rules](framework/comparison/README.md) and share a sanitized report through [Contributing](CONTRIBUTING.md).

## Repository map

| Path | Purpose |
| --- | --- |
| [tests/](tests/README.md) | Small, independently repeatable subsystem cases |
| [applications/](applications/README.md) | Multi-stage trials with software supplied by the tester |
| [framework/](framework/README.md) | Environment, runner, comparison and reporting contracts |
| [manifests/](manifests/README.md) | Machine-readable index of planned cases |
| [references/](references/README.md) | Rules for recording native Windows observations |
| [docs/](docs/README.md) | Research, architecture, test design and priorities |
| [scripts/](scripts/README.md) | Repository consistency checks |

Use `python3 scripts/check.py` to validate the catalog and local documentation links. This checks the repository only.

Winum owns the Wine patches and release decisions. Product repositories own installation and support. This suite owns comparisons that can be repeated independently of all three. See [project boundaries](docs/architecture.md).

Use your own licensed media in disposable test environments. Keep vendor files, customer documents, raw traces and credentials private. This independent project has no vendor endorsement. Initial documentation and catalog prepared with AI assistance.
