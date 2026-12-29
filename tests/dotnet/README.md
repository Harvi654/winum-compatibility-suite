# Modern .NET

[All cases](../README.md) · [Report template](../../framework/reporting/report.md)

**dotnet.runtime-selection** · Planned manual case

Publish a small desktop program for .NET 8 and 10 as framework-dependent and self-contained x64 builds, then repeat on x86 where available. Print the actual runtime, architecture and loaded desktop framework. Open a window and perform a known action.

## Control and evidence

Use a separate image lacking the requested shared desktop runtime. Record the host diagnostic and actual roll-forward decision. Keep SDK build success separate from deployment.

## Follow-up coverage

Track base Runtime, Windows Desktop Runtime, ASP.NET Core Runtime and SDK separately. Add .NET 6 for installed applications. Reserve Core 3.1, 5, 7 and 9 for historical comparisons in isolated images.
