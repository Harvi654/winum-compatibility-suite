# Siemens TIA Portal V20

[Catalog](../README.md) · [Sources](../../docs/sources.md) · [Record a run](../../framework/reporting/report.md)

**Research target** — Setup, services, restart and SQL integration. Supply licensed media locally. No support status is implied.

## Procedure

Use a disposable offline test environment disconnected from industrial networks. Record exact media, language, installed options and native prerequisites. Start with STEP 7 alone. Treat WinCC and its applicable SQL instance as a separate configuration.

1. Observe setup launch, requirement checks and selected features.
2. Record prerequisite packages in order, exit codes, service state and the first missing component.
3. Where requested, restart the test environment. Check whether setup resumes at the right package without duplication.
4. Verify installed components and compare Modify, update, Repair and Uninstall from separate snapshots where offered.
5. Optionally start the shell and reopen an owned offline project.

## Interpreting the run

Each stage yields independent evidence. A failed shell launch need not invalidate a verified repair. Exclude live PLC connections, PROFINET, device drivers, PLCSIM Advanced and real-time operation. Respect licensing and record unsupported prerequisites.
