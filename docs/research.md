# Why measure engineering software?

Research snapshot · 29 December 2026 · [Reviewed revisions](sources.md)

A common runtime lets a fix discovered in one product help others. The test for that claim is transfer. For example, isolate an XML selection operation after a Content Center failure, compare it with native Windows, and reuse the case in a second application. Count separately whether the XML operation matches and whether the original workflow recovers.

## Evidence already available

These are observations from the linked projects. The suite has yet to reproduce them.

| Evidence | Interpretation and next question |
| --- | --- |
| [Winum series](https://github.com/Harvi654/winum/blob/a0ad8347361eb9ab31816bccdfcc8a440dde80c1/patches/series) and [validation policy](https://github.com/Harvi654/winum/blob/a0ad8347361eb9ab31816bccdfcc8a440dde80c1/scripts/check-series.sh) | Of 90 patch records, 78 carried L1, 10 L3-only and two known-deviation markers. Markers describe evidence categories. They cannot establish a product pass rate. |
| [COM activation context](https://github.com/Harvi654/winum/blob/a0ad8347361eb9ab31816bccdfcc8a440dde80c1/docs/patches/combase-stub-activation-context.md) and [shell autocomplete](https://github.com/Harvi654/winum/blob/a0ad8347361eb9ab31816bccdfcc8a440dde80c1/docs/patches/shell32-autocomplete-responsive.md) | Retain separate native expectations for apartment context and provider execution even when an application benefits from the workaround. |
| [Content Center ISO filter](https://github.com/Harvi654/winum/blob/a0ad8347361eb9ab31816bccdfcc8a440dde80c1/docs/patches/msxml3-selection-removeall.md) | Compare selection removal and persistence after restarting Inventor. Several plausible earlier explanations failed the application retest. |
| [11.23-2 notes](https://github.com/Harvi654/winum/blob/a0ad8347361eb9ab31816bccdfcc8a440dde80c1/docs/release/winum-11.23-2.md) | A location in urlmon appeared in the first paired run and reversed on repeat. Retain the [first run](https://github.com/Harvi654/winum/actions/runs/51100586984) and [repeat](https://github.com/Harvi654/winum/actions/runs/51126233209). |
| [Cursor confinement](https://github.com/Harvi654/winum/blob/a0ad8347361eb9ab31816bccdfcc8a440dde80c1/patches/candidates/winewayland-cursor-clip/README.md) | Windows reached 24/24 cases. KWin went from 18/24 to 24/24 with the candidate. Retest multi-window owners and application menus separately. |
| [Layered first frame](https://github.com/Harvi654/winum/blob/a0ad8347361eb9ab31816bccdfcc8a440dde80c1/patches/candidates/win32u-layered-first-picture/README.md) | A focused test recorded 9 white frames in 100 rounds and 183 in the growth case, then zero in those cases. A separate sequence still showed a white frame. Check X11, DPI changes and actual CAD windows. |
| [Wayland integration](https://github.com/Harvi654/winum/blob/a0ad8347361eb9ab31816bccdfcc8a440dde80c1/docs/compatibility/review-step5.md) | The padding experiment matched 1,344 Windows 11 numbers. A step7 AutoCAD session still exited with code 96. Check native shutdown and saved files before interpreting that code. |

## Application readiness

- **Inventor 2026/2027** has the strongest evidence for parts, assemblies, drawings, Content Center, STEP, STL, PDF and analysis. [Issue 59](https://github.com/Harvi654/Autodesk-Inventor-for-Linux/issues/59) describes repeated components disappearing from the DX12 view. Use DX11 as a comparison and record the cost to GPU ray tracing. Separate visibility, model state and exported geometry.
- **AutoCAD 2027** records setup, sign-in, drawing, orbit and DWG save/open on the maintainer's hardware and additional VM trials. Extend to XREF, fonts, hatching, plotting, AutoLISP and independent installations. Separate software rendering from GPU evidence.
- **SOLIDWORKS 2026** has experimental Installation Manager and licensed Wayland sessions. The base installer, vendor manager and working viewport are distinct milestones. Test a clean prefix, compare installed key files, exercise the feature tree, selection and extrusion with Enhanced Graphics Performance both ways. Marketplace, CAM and Plastics remain separate questions.
- **Revit** provides a useful managed-runtime comparison. Keep it exploratory while the primary Wayland cases stabilize.

## Why keep investing?

External users confirmed fixes for [Korean startup](https://github.com/Harvi654/Autodesk-Inventor-for-Linux/issues/60), [sign-in](https://github.com/Harvi654/Autodesk-Inventor-for-Linux/issues/53) and [MX Linux installation](https://github.com/Harvi654/Autodesk-Inventor-for-Linux/issues/93). [Startup failures](https://github.com/Harvi654/Autodesk-Inventor-for-Linux/issues/111) also remained. The review counted 220 binary downloads across five [Winum releases](https://github.com/Harvi654/winum/releases), from 11.22-1 through 11.23-2. Downloads include repeat installations and automation. Independent work sessions and intact files give stronger evidence of utility.

The review counted 948 files under Winum's wine-repro and 421 in the SOLIDWORKS documentation archive. Preserve historical evidence while keeping one current status per scenario. Distinguish the published build, installer default and trial override. At review time 11.23-2 was published while Inventor selected 11.23-1.

Long-term costs include carrying patches across Wine releases, maintaining hardware coverage and supporting too many applications at once. Track retired patches and hours per rebase. Seek human review of threading, surface lifetime and COM alongside AI-assisted review. Publish small original reproducers and keep vendor data private.

Potential audiences include students, schools, engineers and small teams. Treat sponsorship, funded fixes, hardware loans and support as possibilities pending evidence of repeat usage, maintenance capacity and license review. No production guarantee follows from this research.
