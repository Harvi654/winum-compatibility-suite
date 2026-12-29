# Window ownership and presentation

[All cases](../README.md) · [Report template](../../framework/reporting/report.md)

**windowing.overlap** · Planned manual case

Overlap a local child, a foreign-process child and a popup. Raise each, redraw, minimize, restore and resize.

## Control and evidence

Use independent color and frame IDs to distinguish stale frames from incorrect stacking. Compare visible owner and click recipient. Repeat with 0, 300, 499 and 501 ms frame gaps.
