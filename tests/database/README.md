# ODBC and data access

[All cases](../README.md) · [Report template](../../framework/reporting/report.md)

**database.roundtrip** · Planned manual case

Use a disposable local data source. Insert Unicode labels, decimal values and NULL, then fetch through an architecture-matched ODBC client.

## Control and evidence

Compare NULL with an empty string. Record driver, types, exact values and rollback state. Exclude connection secrets.
