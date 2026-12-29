# Source ledger

## Reviewed project snapshots

| Project | Revision and evidence |
| --- | --- |
| Winum | [a0ad834 · compatibility guide](https://github.com/Harvi654/winum/tree/a0ad8347361eb9ab31816bccdfcc8a440dde80c1/docs/compatibility) · [testing](https://github.com/Harvi654/winum/blob/a0ad8347361eb9ab31816bccdfcc8a440dde80c1/docs/testing.md) |
| SOLIDWORKS | [43a916b · installer design and phase records](https://github.com/Harvi654/Solidworks-on-Linux/blob/43a916bbd22e6233af7e48a7616a03fd40397d23/docs/installer-design.md) |
| AutoCAD | [9e249be · trial configurations](https://github.com/Harvi654/Autodesk-AutoCAD-on-Linux/blob/9e249beba916061b64215c1df0df4847c2f9803f/README.md) |
| Inventor | [f591f20 · feature matrix](https://github.com/Harvi654/Autodesk-Inventor-for-Linux/blob/f591f2020b03e3a5c6bfbf985f6a029a60b08c3c/docs/compatibility.md) |

## Vendor and upstream references

These sources explain technology choices. Check the edition and revision at test time. Requirements do not prove compatibility under Wine.

- Microsoft [Visual Studio 2022 requirements](https://learn.microsoft.com/en-us/visualstudio/releases/2022/system-requirements), [workload changes](https://learn.microsoft.com/en-us/visualstudio/install/modify-visual-studio) and [WPF editor extensions](https://learn.microsoft.com/en-us/visualstudio/extensibility/editor-and-language-service-extensions).
- Siemens [TIA Portal V20 requirements](https://docs.tia.siemens.cloud/r/en-us/v20/installation/system-requirements-for-installation/general-software-and-hardware-requirements) and [installation sequence](https://docs.tia.siemens.cloud/r/en-us/v20/installation/starting-installation).
- Microsoft [Power BI Desktop prerequisites](https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-get-the-desktop) and [SSMS installation](https://learn.microsoft.com/en-us/ssms/install/install).
- Microsoft [.NET Framework system requirements](https://learn.microsoft.com/en-us/dotnet/framework/get-started/system-requirements), [modern .NET on Windows](https://learn.microsoft.com/en-us/dotnet/core/install/windows) and [PowerShell MSI options](https://learn.microsoft.com/en-us/powershell/scripting/install/install-powershell-on-windows).
- Microsoft [WPF samples](https://github.com/microsoft/WPF-Samples) and [Framework branch](https://github.com/microsoft/WPF-Samples/tree/netframework). Pin the sample commit and review its license before reuse.
- [WiX Toolset](https://github.com/wixtoolset/wix) and [Burn bundle concepts in WiX 3](https://docs.firegiant.com/wix3/bundle/). Use syntax appropriate to the selected toolset.
- Autodesk [Revit migration from .NET Framework 4.8 to .NET 8](https://help.autodesk.com/view/RVT/2025/ENU/?caas=caas%2Fblog%2Fthebuildingcoder.typepad.com%2Fblog%2F2024%2F04%2Fmigrating-from-net-48-to-net-core-8.html).
