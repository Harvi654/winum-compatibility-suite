# How to compare one behavior

## Design

Write the question before testing. Define one operation, the expected observation type, units, allowed variation, deadline and a control. A useful control deliberately changes the input so that a broken observer cannot silently pass. Keep the same fixture revision on every system.

Use disposable Windows snapshots and separate Wine prefixes. A prefix is not a security boundary. Record [environment details](../framework/environment/README.md). Keep Windows 10 and 11 separate even when they agree. A missing runtime on a clean machine is a prerequisite issue unless installation of that runtime is the subject.

## Paired runs

1. Obtain the Windows observations and verify that the control changes the reading.
2. Compare upstream Wine and Winum from the same base. Repeat from the same initial state. Record overrides and whether the app used the requested renderer.
3. For attribution, compare two builds differing only in the candidate change. A new Wine base or different DLL selection introduces another variable.
4. Repeat on a second desktop or GPU. Keep X11, XWayland and native Wayland separate. Record compositor, scale, output and GPU selection, especially on hybrid laptops.
5. If the behavior changes, publish the smallest reproducible input and the first divergence. Include earlier contradictory runs. Mark each explanation as measured, inferred from source, or a hypothesis.

## Avoid false passes

Verify focus by sending a known character to the intended control. Verify resize by measuring the client rectangle before and after. Distinguish frame production from visible presentation using a unique frame marker and an independent screen observation. Establish that a dependent process actually ran. A successful process exit alone answers none of these questions.

## Performance

Measure cold and warm starts separately. Choose a visible completion event, such as a usable first document, and record at least five repetitions per setup where practical. Report the individual times, median and range, with failures shown separately. Track large-assembly open, 3D PDF export, solver time, idle paints and resource growth across repeated open/close cycles. Investigate a median shift above 20% as a proposed triage threshold. Correctness takes priority.

## Publishing

Apply the [decision table](../framework/comparison/README.md). Save only redacted, reviewable observations. Document any missing stage. Never turn a blocked downstream stage into a successful test.
