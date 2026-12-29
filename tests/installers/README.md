# Chained installation

[All cases](../README.md) · [Report template](../../framework/reporting/report.md)

**installers.resume** · Planned manual case

Chain two owned packages with WiX Burn. Record detection, plan, cache, apply and final state. In a separate snapshot request a restart at the package boundary and check which packages run again after resuming.

## Control and evidence

Compare with an uninterrupted install. Count executions and verify file contents, repair and removal. A Wine prefix restart and a Windows system restart are different observations.

## Follow-up coverage

Try 7-Zip MSI, PowerShell 7 MSI with PATH selection, Python optional features, Visual C++ Redistributable, Desktop Runtime and Build Tools before vendor setups. Compare Autodesk ODIS and SOLIDWORKS Installation Manager separately.
