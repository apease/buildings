# Review of the legacy SigmaKEE files (decision D1)

Date: 2026-12-28. Files: `~/.sigmakee/KBs/Cement.kif`, `Steel.kif` and
`Sand.kif` (all dated November 2020). None is in the sumo repository or in
`config.xml`, and none of their terms is defined anywhere in the sumo
repository, so bringing a term in does not duplicate anything.

Following the default for D1, generally useful terms are brought into
`BuildingMaterials.kif` under their original names and completed to the
AGENTS.md section 2 standard. Vendor- and standard-specific grade classes are
left out.

## Defects found

These must not be copied as they are:

- `Steel.kif` uses the unit `Milimeter`, which is undefined (SUMO has
  `Millimeter`).
- `Steel.kif` asserts `standardLength` and `standardDiameter` of the class
  `Rebar` rather than of instances. SUMO's `diameter` (Merge.kif, an
  `Object` to a `LengthMeasure`) should be used on instances instead, or a
  class-level rule written explicitly.
- `Cement.kif` makes `concreteSlumpTest` a subclass of `relation`, which is
  undefined.
- `Cement.kif` declares `RatioByVolumeTotalFn` both a `BinaryFunction` and a
  `TernaryFunction`, and gives some of these functions two `domain`
  statements for the same argument.
- The `Ferrosilicon` axiom uses `?PROCESS` and `?Process` as if they were the
  same variable; they are different variables, so the rule says almost
  nothing.
- The `Gypsum` documentation contains a non-ASCII middle dot in its chemical
  formula.
- Documentation strings do not hyperlink SUMO terms with `&%`, and several
  axioms are only partial.

## Term by term

| Term | File | Verdict | Notes |
|---|---|---|---|
| `Gypsum` | Cement | bring in | needed by `GypsumBoard` and `Plaster`; parent should be `Mineral`, as `Asbestos` is |
| `FlyAsh`, `Slag`, `Clinker`, `SiliconFume` | Cement | bring in, low priority | cement constituents; full definitions needed |
| `compressiveStrength` | Cement | bring in, redefine | range `PressureMeasure`; used by the concrete-strength tests |
| `BlendedCement`, `WhiteCement` | Cement | later | a generic `PortlandCement` (new, missing from SUMO) comes first |
| `Opc43GradeCement`, `Opc53GradeCement`, `PortlandPozzolanaCement`, `PortlandSlagCement` | Cement | leave out | grades under one national standard (BIS) |
| `ReadyMixConcreteM20` ... `M40` | Cement | leave out | strength grades; a generic `ReadyMixConcrete` may be added |
| `RatioByWeightTotalFn` and the other ratio functions | Cement | leave out unless needed | defective as written; revisit if mix-proportion tests need them |
| `concreteSlumpTest` | Cement | leave out | if needed, redo as a `Measuring` subclass |
| `Ferrosilicon`, `Smelting` | Cement | leave out | metallurgy, not building materials |
| `Rebar` | Steel | bring in | fix the unit and the class-level facts |
| `yieldStrength`, `DuctilityFn` | Steel | bring in with `compressiveStrength` if the tests need them | |
| `Fe415TmtBar` ... `Fe600DTmtBar` | Steel | leave out | rebar grades |
| `RccHumePipe`, `NP1Class` ... `NP4Class` | Steel | leave out | pipe classes under one standard; relate to the new `Pipe` |
| `Rubble` | Sand | bring in | common-sense; relate to `Urbanite` |
| `WashedSand`, `UnwashedSand` | Sand | leave out | |
| `Aggregate6mm` ... `Aggregate80mm` | Sand | leave out | a generic construction aggregate term comes first; the aggregate head noun is also a large gap in the coverage check |
| `Murum` | Sand | leave out | regional term |
