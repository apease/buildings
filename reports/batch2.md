# Batch 2: concrete, masonry, and the decay and preservation of wood

Date: 2026-12-28. File: `BuildingMaterials.kif` (second batch).
Tests: `tests/Buildings/BLD020` to `BLD033N`, 18 files.

## Terms

| Term | Kind | Parent | Notes |
|---|---|---|---|
| `PoundForcePerSquareInch` | unit | `CompositeUnitOfMeasure` | 1 psi = 6894.757 `Pascal` |
| `compressiveStrength` | relation | `BinaryPredicate` | `Object` to `PressureMeasure`, single-valued (stated directly); legacy `Cement.kif` name, redefined |
| `concreteGradeStrength` | relation | `BinaryPredicate` | the strength 28 days after curing begins: a `holdsDuring` rule plus a first-order snapshot over `age` |
| `ConcreteCuring` | process | `ChemicalProcess` | the concrete is `Fluid` at the beginning and `Solid` at the end; poured no later than curing begins |
| `Rebar` | class | `BuildingMaterial` | `LongAndThin`; `Likely` made of `Steel`; purpose: part of `ReinforcedConcrete`; steel rebar can rust (`Possibility` of `Rusting`) |
| `ReinforcedConcrete` | class | `Concrete` | has a non-concrete part; `Likely` contains `Rebar` |
| `PrecastConcrete` | class | `Concrete` | curing, then `Transportation`, then `Constructing`, ordered with `earlier`, including the composed step |
| `ConcreteBlock` | class | `BoardOrBlock`, `BuildingMaterial` | made of `Concrete`, possibly with a hole; part of a `Wall`; disjoint from `Brick` |
| `MasonryMortar` | class | `Mixture`, `BuildingMaterial` | `Fluid`, then `Solid`; `Likely` contains `Sand` and `Cement`; joins two blocks of a `Wall`; disjoint from `Mortar` (the weapon) |
| `WoodDecay` | process | `ChemicalDecomposition` | a `Fungus` agent; the patient is made of `Wood` or is a `WoodProduct`, and is `Wet` while it decays; wet `Lumber` can decay |
| `WoodPreserving` | process | `Protecting` | its purpose is that the wood not undergo `WoodDecay` |
| `TreatedLumber` | class | `Lumber` | has undergone `WoodPreserving` |

Sources: the Wikipedia articles Concrete (revision 1393580753, for the
28-day grade strength), Reinforced concrete (1391622954), Rebar
(1391623138), Mortar (masonry) (1374140810), Concrete block (1382833404),
Precast concrete (1388349506), Wood preservation (1391318979), Wood-decay
fungus (1386693561) and Pound per square inch (1379284880).

Validation: `sumo validate` reports nothing in the file, every `&%` link
resolves, and the file is ASCII. Documentation was read against the axioms,
and five claims were narrowed.

WordNet (`WordNetMappings.patch`): reinforced concrete becomes
`&%ReinforcedConcrete=` (was `Cement+`), masonry mortar `&%MasonryMortar=`
(was `Cement+`), psi `&%PoundForcePerSquareInch=` (was `UnitOfMeasure@`),
and cinder block `&%ConcreteBlock+` (was `Artifact+`). The "rot" and
"curing" synsets are broader than `WoodDecay` and `ConcreteCuring`, so
they are unchanged.

## Test results, batches 1 and 2

Two tq-batch runs (2026-12-28, 19:51-20:47 and 20:51-21:10), with every
prover and a knowledge base built per test from its `(file ...)` lines.
Status codes: `Thm` is a proof that uses the negated conjecture; `Thm*` is a
proof the batch could not check (SUPr prints none, and Leo-III's went
through E); `T/O` is a timeout; `n/a` means the prover does not take that
language.

| Test | Expected | Vampire | E | SUPr | Leo-III | THA-Vampire | cvc5 | iProver |
|---|---|---|---|---|---|---|---|---|
| BLD001 | Theorem | Thm | Thm | Thm* | Thm* | Thm | Thm | Thm |
| BLD002 | Theorem | Thm | Thm | Thm* | Thm* | Thm | Thm | Thm |
| BLD003 | Theorem | Thm | Thm | Thm* | Thm* | Thm | Thm | Thm |
| BLD003N | not proved | T/O | T/O | T/O | T/O | T/O | T/O | T/O |
| BLD004 | Theorem | Thm | Thm | Thm* | Thm* | Thm | Thm | Thm |
| BLD005 | Theorem | Thm | Thm | Thm* | Thm* | Thm | Thm | Thm |
| BLD005N | not proved | T/O | T/O | T/O | T/O | T/O | T/O | T/O |
| BLD006 | Theorem | Thm | Thm | Thm* | Thm* | Thm | Thm | Thm |
| BLD006N | not proved | T/O | T/O | T/O | T/O | T/O | T/O | T/O |
| BLD007 | Theorem | Thm | Thm | Thm* | T/O | T/O | T/O | Thm |
| BLD008 | Theorem | Thm | Thm | Thm* | Thm* | Thm | T/O | Thm |
| BLD009 | Theorem | Thm | Thm | Thm* | Thm* | Thm | Thm | Thm |
| BLD010 | Theorem | T/O | GaveUp | GaveUp | n/a | T/O | Thm | T/O |
| BLD010N | not proved | T/O | GaveUp | GaveUp | n/a | T/O | T/O | T/O |
| BLD011 | Theorem | T/O | GaveUp | GaveUp | error | Thm | Thm | T/O |
| BLD014 | Theorem | T/O | GaveUp | Thm* | T/O | T/O | GaveUp | Unknown |
| BLD020 | Theorem | Thm | Thm | Thm* | Thm* | Thm | Thm | Thm |
| BLD021 | Theorem | Thm | Thm | Thm* | Thm* | Thm | Thm | Thm |
| BLD022 | Theorem | Thm | Thm | Thm* | Thm* | Thm | Thm | Thm |
| BLD023 | Theorem | Thm | Thm | Thm* | Thm* | Thm | Thm | Thm |
| BLD024 | Theorem | Thm | Thm | Thm* | T/O | Thm | T/O | T/O |
| BLD024N | not proved | T/O | T/O | T/O | T/O | T/O | T/O | T/O |
| BLD025 | Theorem | T/O | GaveUp | GaveUp | n/a | Thm | Thm | T/O |
| BLD025N | not proved | T/O | GaveUp | GaveUp | n/a | Thm, WRONG (finding 2) | T/O | T/O |
| BLD026 | Theorem | T/O | GaveUp | GaveUp | n/a | Thm | Thm | T/O |
| BLD027 | Theorem | Thm | Thm | GaveUp | Thm* | Thm | Thm | Thm |
| BLD028 | Theorem | Thm | Thm | Thm* | T/O | Thm | T/O | Thm |
| BLD028N | not proved | T/O | T/O | T/O | T/O | T/O | T/O | T/O |
| BLD030 | Theorem | T/O | GaveUp | Thm* | T/O | Thm | GaveUp | Unknown |
| BLD030N | not proved | T/O | GaveUp | GaveUp | T/O | T/O | GaveUp | Unknown |
| BLD031 | Theorem | T/O | GaveUp | Thm* | Thm* | Thm | GaveUp | Unknown |
| BLD032 | Theorem | T/O | GaveUp | Thm* | Thm* | Thm | GaveUp | Unknown |
| BLD033 | Theorem | T/O | GaveUp | Thm* | T/O | Thm | GaveUp | Unknown |
| BLD033N | not proved | T/O | GaveUp | GaveUp | T/O | T/O | GaveUp | Unknown |

In summary:
- 23 of the 24 positive tests have a checked proof from at least one prover.
  BLD014 (a two-by-four inherits the purpose of dimensional lumber) is
  proved only by SUPr, unchecked.
- 9 of the 10 negative controls are not proved by any prover. BLD025N is
  proved by THA-Vampire for the wrong reason (finding 2).
- No knowledge-base contradiction remains (finding 1 was one, and it is
  fixed).
- The per-test knowledge bases removed the selection failures seen in batch
  1 against the full 80-file database. BLD004, BLD005 and BLD007 now prove
  on Vampire.

## Findings

1. **A contradiction I introduced, now fixed.** The draft rule
   `(=> (instance ?L Lumber) (material Wood ?L))` made every piece of lumber
   inconsistent. `material` makes its second argument a `CorpuscularObject`,
   but Economy.kif puts `Lumber` under `WoodProduct`, which it makes a
   subclass of `OrganicCompound` and so of `Substance`; Merge.kif declares
   `Substance` and `CorpuscularObject` disjoint. THA-Vampire found this on
   BLD030 and BLD030N with proofs that did not use the conjecture. The rule
   was removed, `WoodDecay` and `WoodPreserving` now accept "made of `Wood`,
   or a `WoodProduct`", and the test that depended on the rule (BLD029) was
   dropped. A rerun shows no contradiction.
   - The underlying SUMO problem: `(subclass WoodProduct OrganicCompound)` in
     Economy.kif makes boards and planks chemical compounds. This is a
     candidate fix in the sumo repository, outside this project.
2. **The THF translation treats `holdsDuring` as timeless.** THA-Vampire
   proves the negative control BLD025N ("concrete 27 days old has its grade
   strength") without using the 648-hour age. The translation gives the
   formula argument of `holdsDuring` a single truth value. So the 28-day rule,
   `(holdsDuring (EndFn ?I) (compressiveStrength ?K ?P))`, together with the
   negated conjecture, yields `holdsDuring` of False. Mid-level-ontology.kif's
   Teenager axiom (line 388), whose antecedent is a `holdsDuring`, turns that
   into a contradiction. In effect, "true 28 days after curing" becomes "true
   now" in THF. The ontology is right; the translation does not distinguish
   times. Time-sensitive negative controls are not reliable on THF provers
   until it does. This is a candidate issue for sigma-rs.
3. **Unit arithmetic works on the provers built for it.** THA-Vampire and
   cvc5 prove the time-and-unit tests (BLD011, BLD025, BLD026: 672 hours =
   28 days, 4000 psi = 27,579,028 Pa). The FOF and TFF Vampire, E and
   iProver runs do not.
4. Batch 1's findings still stand: `Millimeter` has no conversion axiom in
   Merge.kif, and `contraryAttribute` is dropped by the translation.

## Not done in this batch

- BLD014 still has no checked proof.
- Deontic tests (`Obligation`, `Prohibition`) wait for `BuildingCode` in
  `BuildingComponents.kif`.
