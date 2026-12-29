# Does the saved model survive?

Use disposable copies of original models. Define units, precision and tolerances on Windows before looking at Wine results. Keep one untouched source and a Windows-only edit as the control.

1. Create a plate with two holes, a repeated fastener assembly and a drawing with a section and dimensions. Record the expected count and coordinates.
2. On native Windows change one dimension, rebuild, save under a new name, close and reopen. Export STEP and PDF. Capture the reference values.
3. Repeat from the original on upstream Wine and Winum. Reopen each output on Windows. Reimport the STEP file into a fresh document.
4. Compare the edited model, reopened model and exports separately. Keep the first discrepant stage. Never overwrite the source during a trial.

| Fixture | Compare |
| --- | --- |
| Part and complex feature history | Units, dimensions, suppressed features, volume, mass with fixed material, rebuild errors |
| Assembly | Occurrence count, stable IDs where available, transforms, constraints, visibility at several zoom levels |
| Drawing | Views, cuts, scale, dimensions, symbols, label positions and missing glyphs |
| STEP / STL | Imported bodies, bounds and geometry under declared export and tessellation settings |
| DWG | Layers, entities, coordinates, XREF resolution, hatches, fonts and plot scale |
| PDF / 3D PDF | Page size, visible text, clipping, view availability and export time |
| Stress Analysis | Same mesh, material, loads, constraints, solver and units. Compare chosen displacements and reactions with predeclared tolerances. |

For a scalar accept an absolute difference up to the larger of the declared absolute tolerance and relative tolerance times the absolute reference value. Use exact counts for occurrences. Do not equate binary file differences caused by timestamps with lost geometry.

## First regression exercise

Place 26 identical fasteners at unique known positions. Count model occurrences independently of what the viewport shows. Capture views before save, after reopen, and after zooming out on DX11 and DX12. Check the same saved assembly on Windows. A rendering discrepancy can coexist with intact data. Report both outcomes.

A passing fixture gives evidence for that input only. Engineering validation of real designs remains separate.
