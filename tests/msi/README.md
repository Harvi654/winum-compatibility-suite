# Windows Installer transactions

[All cases](../README.md) · [Report template](../../framework/reporting/report.md)

**msi.repair** · Planned manual case

Build an original WiX MSI containing two independent components with file key paths and an optional feature. Install only the core feature in a disposable snapshot. Record product state, selected features, file contents and registry views. Remove the owned key file, request repair, recheck both components, then uninstall.

## Control and evidence

Keep an unrelated sentinel next to the fixture and verify it survives. Record whether repair restores the missing file, whether the optional feature stayed absent, and the final registration state. Save the first differing action from a sanitized verbose log.

## Follow-up coverage

Cover MSP patching, MST transforms, internal/external CAB, deferred and immediate EXE/DLL/managed actions, rollback after a controlled failure, major/minor upgrades, shared components, COM registration, services, advertised shortcuts, source resolution, locked files, Restart Manager and reboot requests. Use distinct snapshots for each branch.
