# Verdicts per stage

| Verdict | Evidence required |
| --- | --- |
| SKIP | A required prerequisite is absent or an earlier stage blocked execution. State why. |
| INVALID | A control failed, observation is missing, wrong runtime ran or capture failed. |
| CRASH | Verified unexpected process termination. Preserve exit details. |
| HANG | A verified running application stopped progressing past the predeclared deadline with a working observer. |
| UNVERIFIED | A valid observation exists but a comparable native reference is unavailable. |
| FAIL | A valid comparable result differs beyond a declared tolerance. |
| PASS | Every required observation agrees with the specified native reference within tolerance. |

First establish that the case ran and the observer worked. Classify abnormal termination or a confirmed stall before comparing values. Record a native crash separately and avoid treating it as a desired behavior. When Windows builds disagree, report a comparison against each.

Summarize counts for all seven outcomes per subsystem and revision. Show eligible, attempted and comparable counts. Pair identical case IDs and fixture versions before claiming a regression. If a repeat reverses the result, report the distribution and investigate. A skipped case cannot improve a pass count.
