# Execution contract

1. Allocate a private run directory and a clean snapshot or prefix. Verify fixture identity and prerequisites before launch.
2. Run the control, record its output, then run one case with a bounded deadline. Track only processes created for this run.
3. Record start, observable progress, exit status, actual observations and cleanup. Keep screenshots only when they answer a specific question.
4. On timeout distinguish an application stall from a broken observer. Never terminate unrelated processes by name. Restore only the disposable fixture environment.
5. Preserve failed attempts. Rerun a fresh copy for the next runtime.

A future tool should support selecting one suite such as msi, wpf or dotnet, one case, or the full eligible matrix. Proprietary application trials require locally provided media and explicit selection.
