# Framework design

The current workflow is manual. These contracts separate [environment capture](environment/README.md), [execution](runner/README.md), [comparison](comparison/README.md) and [reporting](reporting/report.md).

A future runner should accept a runtime path, suite or case ID, isolated work directory and a time limit. A separate comparison step should consume immutable records without rerunning the application. Keep raw captures local. The catalog validator is the only implemented utility.
