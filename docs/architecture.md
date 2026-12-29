# Scope and ownership

| Location | Keep here |
| --- | --- |
| [Winum](https://github.com/Harvi654/winum) | Wine changes, candidates, Wine conformance tests inside patches, build recipes, patch decisions and release validation |
| This suite | Independent probes, owned fixtures, portable measurements, comparison rules and application scenarios |
| [Inventor](https://github.com/Harvi654/Autodesk-Inventor-for-Linux), [AutoCAD](https://github.com/Harvi654/Autodesk-AutoCAD-on-Linux), [SOLIDWORKS](https://github.com/Harvi654/Solidworks-on-Linux) | Media discovery, installation, prefix migrations, launch, user support and product-specific checks |
| Possible future Winum Setup | Shared runtime selection, prefix management, diagnostics, recovery and product profiles |

A regression starts as a visible failure. Reproduce the smallest operation with original inputs, establish native behavior, then compare upstream and patched Wine. Link the case revision from the patch review. After a fix, rerun both the isolated probe and the original workflow.

## Moving existing material

Keep the existing Winum wine-repro history intact. Extract one reusable probe at a time after checking attribution and redistribution terms. Pin its original revision, preserve counterexamples and compare old and new measurements before redirecting readers. Avoid two independently maintained copies. Keep narrowly patch-specific diagnostics beside their patch.

## Relationship to Winum validation

The suite can supply evidence for native observations (L1), paired regression work (L2), focused reproductions (L3), product exercises (L4) and sustained usage (L5). L0 build checks stay with the runtime. Winum decides which evidence satisfies each level. A catalog entry grants no credit.

Keep vendor trials as scenarios while support is experimental. A product repository makes sense once someone owns repeatable setup, a supported configuration and issue triage. Shared setup can eventually reuse checkpoint and recovery code proven by the SOLIDWORKS installer.
