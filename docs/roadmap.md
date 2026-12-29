# Proposed sequence

These are research priorities, not release dates. Each stage has an observable exit condition.

| Stage | Work | Evidence to move on |
| --- | --- | --- |
| 1 · Establish controls | First MSI repair, Framework 4.8/4.8.1, WPF focus and .NET 8/10 cases | Native observations and a deliberately failing control for each case |
| 2 · Stabilize the runtime | Finish the 11.23 Wayland comparison, check step8/9 on both primary products, add NVIDIA/Hyprland and fractional scale | Same inputs on AMD and NVIDIA, known differences recorded, no unresolved loss of frames or input in the selected paths |
| 3 · Rebase separately | Compare Wine 12.0 with the frozen reference once available for the chosen build. Retest visibility, MSI transforms, dialogs and renderers. Remove redundant fixes | Per-patch decisions, paired reruns, CAD retest and sustained use |
| 4 · Broaden installation coverage | PowerShell MSI, Build Tools, Visual Studio, Power BI and offline TIA setup | First divergence isolated for each blocked stage or clean install/repair/remove cycle |
| 5 · Prove useful work | Inventor and AutoCAD round trips, then clean SOLIDWORKS setup and viewport | Reopened Windows files, repeatable measurements and independent reports |
| 6 · Consolidate | Reuse proven checkpoint, recovery and product profile logic. Revisit Revit and other products | Explicit maintainer and reproducible configuration per supported product |

## Suggested allocation for the next 100 engineering hours

Spend 25 hours on Wayland stability, 25 on integrity and regression cases, 15 on Inventor, 15 on the Wine rebase, 10 on AutoCAD, 7 on SOLIDWORKS and 3 on documentation and tester coordination. Reallocate if a data-loss issue appears.

## Community milestone

Aim for five independent testers completing a month of Inventor or AutoCAD work with a Windows reopen check. Report failures and dropouts alongside successes. Include Intel, AMD, NVIDIA and hybrid laptops where possible. Record desktop, driver, scale and renderer for every run. A larger application catalog should never hide regressions in the primary products.
