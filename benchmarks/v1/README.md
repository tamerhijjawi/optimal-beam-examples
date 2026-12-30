# Linear elastic 2D structural analysis benchmarks

**Version 1.0.0 · Tamer Hijjawi, Optimal Beam · 30 December 2026**

[Zenodo record and citation](https://doi.org/10.5281/zenodo.25813979)

These 16 small models let you compare a structural analysis program with reference solutions. The collection includes one axial bar, nine beams, an inclined member, three pin-jointed trusses and two rigid-jointed frames. Each case specifies geometry, restraints, member properties, applied loads and selected results. The [verification centre](https://optimalbeam.com/verification/) describes the checks and their scope.

## Start with a simply supported beam

Find `OB-V-BEAM-003` in [benchmarks.json](benchmarks.json). Apply 10 kN/m downward over 6 m to a prismatic member with E = 200 GPa and I = 200,000,000 mm⁴. With no added self-weight, each vertical reaction is 30 kN upward, the peak moment is 45 kN·m and the maximum displacement magnitude is 4.21875 mm. Compare your results with the eight rows for this case in [checks.csv](checks.csv).

For a visual check, enter the same inputs in the [Beam Calculator](https://optimalbeam.com/beam-calculator.php). For a multi-member case, follow the model link in [cases.csv](cases.csv) to the corresponding worked example and open its model in [2D Structural Analysis](https://optimalbeam.com/2d-structural-analysis/).

## Reading the files

All files use UTF-8. The CSV files have a header row and comma separators. Empty fields are inapplicable. Join the files by `case_id` in CSV and `cases[].id` in JSON. Each pair of case ID and check label is unique.

| File | Contents |
| --- | --- |
| cases.csv | One row per model, with family, reference method, counts and a relevant calculator or worked example. |
| benchmarks.json | Solver-independent model inputs, reference methods and equations, plus all check records. The JSON follows the schema below and is intended for programmatic use. |
| checks.csv | 142 checks in the same order as the JSON. Use `expected` as the comparison target. The `actual` column records one Optimal Beam run for reproducibility. |

### Model conventions

- Coordinates and member stations are in metres. Global x points right, y points up and positive rotation is counterclockwise. A member's local x runs from its start node I to its end node J. Rotate local x counterclockwise by 90 degrees for local y.
- Material E is in GPa. A is in mm² and I is in mm⁴. Member properties override the model defaults. Frame members use Euler–Bernoulli bending and axial stiffness. Pin-ended truss members carry axial force only. Use the specified loads without additional gravity or self-weight.
- `fixed` restrains both translations and rotation, `pin` restrains translations, `rollerY` restrains global y, and `free` provides no restraint. Explicit Boolean restraints use true for a restrained degree of freedom. Omit rotational degrees of freedom at truss-only joints.
- Boolean member releases `startRz` and `endRz` release local end moments. Missing releases default to false. In BEAM-004 the member has a rotational release at J even though the node is fixed.
- Nodal forces fx and fy are in global kN and mz is in kN·m. Point forces on members follow the indicated coordinate system. Distributed loads vary linearly from qStart to qEnd in kN/m over the stated local stations. For the gable frame these act along local y per metre of actual rafter length.

### Outputs and comparison rules

- `target` and `id` identify the node, member, overall metric or diagnostic. Node reactions rx, ry and rm follow the global axes. Node translations ux and uy are signed. Read the rotation unit on each row because rz uses radians or milliradians.
- Axial force is positive in tension. End actions momentI and momentJ are signed local nodal actions on the member. Peak axial force, shear and moment are absolute magnitudes. Maximum displacement is the magnitude of the translation vector, including member interiors. Fields ending in At give the distance from I along the member.
- Of the 142 checks, 120 use `close`, 16 use `maximum` and six use `equal`. For close checks use `abs(value - expected) <= absoluteTolerance + relativeTolerance * abs(expected)` in the listed units. For maximum checks use `value <= expected`. Equal checks require the stated stability classification.
- The dimensionless relative residual is the largest of the scaled free-equation residual and the scaled global x, y and moment imbalances. The former uses the largest absolute load or reaction as its scale. Each global component uses the sum of absolute contributions, including force lever arms for moments. Scales have a floor of one in N and N·m. Compare diagnostic values only when your solver uses the same definitions.

## Evidence and limitations

Reference methods include closed-form solutions, joint and section equilibrium, virtual work and independently assembled frame stiffness equations. Reference equations summarize the method and may show rounded intermediate values. Use the numeric check records for comparison. The exported models were reanalysed and reproduced all 142 recorded results. Stability and residual checks are numerical diagnostics. They do not constitute independent physical measurements.

The examples assume small displacements and first-order linear elasticity. They do not establish member capacity, connection behaviour, buckling resistance, code compliance or fitness for a particular project. No customer projects, proprietary solver implementation or third-party section catalogues are included.

## Citation and reuse

Hijjawi, T. (2026). *Linear elastic 2D structural analysis benchmarks: 16 bar, beam, truss and frame models with 142 reference checks* (version 1.0.0). Zenodo. [doi:10.5281/zenodo.25813979](https://doi.org/10.5281/zenodo.25813979).

The data and documentation in this folder are licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Credit Tamer Hijjawi, Optimal Beam, link the licence and indicate changes.
