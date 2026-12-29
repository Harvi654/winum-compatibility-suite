# .NET Framework

[All cases](../README.md) · [Report template](../../framework/reporting/report.md)

**dotnet-framework.activation** · Planned manual case

Build one x86 and one x64 managed probe targeting 4.8. Start each in clean 4.8 and 4.8.1 snapshots. Capture registry Release, actual CLR identity, process architecture, assembly load and an observable WPF action.

## Control and evidence

Change the requested assembly to an absent fixture and check that the observer distinguishes a load failure. Separate runtime installation, activation and UI results.

## Follow-up coverage

Framework 4.x updates replace earlier 4.x versions. Use separate snapshots for 4.0, 4.5.2, 4.6.2, 4.7.2, 4.8 and 4.8.1. Test 2.0/3.5 SP1 legacy workloads separately where supported. Record the Windows image's preinstalled version and skip impossible combinations.
