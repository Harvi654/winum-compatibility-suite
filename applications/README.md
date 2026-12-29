# Choosing an application

Choose the smallest workload that reaches the operation under study. Visual Studio offers broad desktop coverage. TIA Portal is useful even if only setup runs. Power BI adds a locally checkable data result. These are selection hypotheses, not compatibility scores.

| Protocol | Main reason to run it |
| --- | --- |
| [Visual Studio 2022 Community](visual-studio/README.md) | WPF, Framework 4.8, installer and MEF |
| [Siemens TIA Portal V20](tia-portal/README.md) | Setup, services, restart and SQL integration |
| [Power BI Desktop](power-bi/README.md) | WebView2, managed UI and data processing |
| [Office 2016 MSI edition](office/README.md) | OLE, COM, fonts and printing |
| [LabVIEW](labview/README.md) | Package dependencies and service state |
| [Inventor, AutoCAD, SOLIDWORKS and Revit](cad/README.md) | Product-level correctness |

## Additional candidates

| Workload | First experiment |
| --- | --- |
| SQL Server Management Studio | Compare installer and editor startup with Visual Studio. Query an owned test database and check typed results. |
| ANSYS Workbench | Reopen a small project and compare geometry handoff and a controlled calculation. |
| MATLAB and Simulink | Run a deterministic model, check plotted values and native or Java UI integration where present. |
| Altium Designer | Toggle layers in an original PCB and compare plotted output. |
| EPLAN Electric P8 | Reopen a small schematic and check a local parts lookup and generated list. |
| CATIA V5 | Rotate a model, select a face and verify an automation readback. |
| Adobe Acrobat | Compare font coverage, search and print dimensions in an owned PDF. |
| Paint.NET | Run a repeatable image transform and compare exported pixels. |
| PowerShell 7 MSI | Vary PATH integration, check command discovery in a fresh process, repair and uninstall. |

Start with [isolated cases](../tests/README.md) when a complete product adds unrelated blockers. Check exact version requirements before committing to a workload. Keep trials local and record missing prerequisites.
