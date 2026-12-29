# WPF popup focus

[All cases](../README.md) · [Report template](../../framework/reporting/report.md)

**wpf.popup-focus** · Planned manual case

Use the same locally built WPF program on each runtime. From the Microsoft WPF samples or an original fixture, choose an editable ComboBox and a second TextBox. Record the sample revision, target framework, build settings and binary identity. Start at 100% scaling.

1. Focus the combo, expand its list with Alt+Down, choose the next item and press Enter.
2. Reopen, cancel with Escape, press Tab and type W17. Record selected index, open state, focused element and which field receives W17.
3. Resize the host, move it to a second output where available, then repeat at 125% and 150%. Capture popup bounds relative to its owner.

## Control and evidence

First click directly into the second field and type a different marker. Clear both fields before each trial. If the fixture cannot expose focus or receive text, mark the run INVALID. Compare each transition with the native record.

## Follow-up coverage

Prioritize HwndHost, WindowsFormsHost, D3DImage, Dispatcher, Popup and Viewport3D. Then add TreeView, Ribbon, DataGrid, DockPanel, ToolTip, RichTextBox, FlowDocument, binding, clipboard, drag/drop, IME, printing and UI Automation. See [sample sources](../../docs/sources.md).
