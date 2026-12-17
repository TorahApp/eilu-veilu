/-!
# EiluVeilu.Core

An independent check, in Lean, of what `tools/stance_logic.py` claims: whether one reading of an authority can be one
rule written in a principle's case features.

The model:

* A principle has features `0 … n-1`, each with a finite domain `0 … dom g - 1` (`Ctx.doms`), and cases whose values
  on some features are recorded (`Ctx.known`).
* An `Atom` is one stance over a region: on a feature its row's condition names, the values the condition lists; on
  any other feature, its case's recorded value, or that case's unrecorded value.
* An unrecorded `(case, feature)` value is an unknown. A `Completion` gives every unknown one value, shared by every
  atom of that case. It must lie in what the case's own rows allow (`allowed`, the rule of `stance_logic.space()`).
* A rule over a feature set `S` is a stance for each point that depends only on the point's `S` features
  (`ReadsOnly`). It agrees with an atom when it gives the atom's stance at every point of the atom's region.

Three claims are kept apart, each with a witness that some allowed completion exists:

* `FitsAsRecorded`: one rule over `S` agrees with every atom under every completion;
* `FitsIfFilled F`: the fill `F` gives unknowns allowed values, and one rule over `S` agrees with every atom under
  every completion that extends it;
* `NoCompletionFits`: under every completion, no rule over `S` agrees with every atom. Here the rule may depend on
  the completion, so this is the strong negative. It is certified by a core: clashing pairs that, under every
  assignment to the unknowns they use, contain a pair whose regions meet on every feature of `S`.

In the two fit claims the rule comes before the completion (`∃ f, ∀ σ`): it does not depend on how the unknowns
are filled. `NoCompletion` covers the case where the rows' conditions leave some unknown no value at all.
`PartsAsRecorded`, `PartsIfFilled` and `NoParts` make the same statements about clashing pairs across two lists:
a link's two ends, or a dropped row and the rest of its reading.

Each claim is a `Prop`. The generated files prove it from a computable `Bool` check (`fitsB`, `partsB`, `coreB`,
`corePartsB`, `emptyB`) run by `decide +kernel`, through the soundness theorems at the end of this file, which are
proved by hand. So a passing build certifies the logical statements over the encoded data, not only that a function
returned `true`.

What this certifies is the computation over the data as encoded. It says nothing about whether a reading, a row's
stance or a case value is right.

Credit: the idea of supported / pending / excluded statuses (here: fits as recorded, fits if filled, no completion
fits), and of claims checked by `decide` against a computable
function tied to its logical meaning by a hand-proved theorem, comes from Shulchan Aruch Lab
(https://github.com/matanpaul/lean-shulchan-aruch, MIT). No code is copied from it.
-/

namespace EiluVeilu

inductive Stance where
  | yesh
  | ein
  | safek
  deriving DecidableEq, Repr

/-- One stance over a region. `row` groups the two sides of one split; `clause` holds, per feature, the values the
row's condition lists (`some vs`) or nothing (`none`). -/
structure Atom where
  row : Nat
  case : Nat
  stance : Stance
  clause : List (Option (List Nat))
  deriving DecidableEq, Repr

/-- The schema's domain sizes, and per case the recorded value of each feature (`none`: unrecorded). -/
structure Ctx where
  doms : List Nat
  known : List (List (Option Nat))

namespace Ctx
def nfeat (c : Ctx) : Nat := c.doms.length
def dom (c : Ctx) (g : Nat) : Nat := c.doms.getD g 0
def knownAt (c : Ctx) (k g : Nat) : Option Nat := (c.known.getD k []).getD g none
end Ctx

def Atom.named (a : Atom) (g : Nat) : Option (List Nat) := a.clause.getD g none

/-- The atom's values on `g` when the data fix them: its condition's, else its case's recorded value. -/
def fixed (c : Ctx) (a : Atom) (g : Nat) : Option (List Nat) :=
  match a.named g with
  | some vs => some vs
  | none => (c.knownAt a.case g).map fun v => [v]

/-- A value for every `(case, feature)`; only the unrecorded ones matter. -/
abbrev Completion := Nat → Nat → Nat
abbrev Point := Nat → Nat
/-- A partial completion: `((case, feature), value)`. -/
abbrev Fill := List ((Nat × Nat) × Nat)

def region (c : Ctx) (σ : Completion) (a : Atom) (g : Nat) : List Nat :=
  (fixed c a g).getD [σ a.case g]

/-! ## What the case's own rows allow (`stance_logic.space()`) -/

/-- The atom's other named features allow its case's recorded values. -/
def consistent (c : Ctx) (a : Atom) (g : Nat) : Bool :=
  (List.range c.nfeat).all fun h => h == g ||
    match a.named h, c.knownAt a.case h with
    | some vs, some v => vs.contains v
    | _, _ => true

/-- One row (its sides) allows value `v` for its case's unknown `g`. -/
def rowAllows (c : Ctx) (sides : List Atom) (g v : Nat) : Bool :=
  let fit := sides.filter (consistent c · g)
  !(fit.any fun a => (a.named g).isSome) ||
    fit.any fun a => match a.named g with
      | some vs => vs.contains v
      | none => true

/-- The values the rows of case `k` in `sp` allow for its unknown `g`. -/
def allowed (c : Ctx) (sp : List Atom) (k g : Nat) : List Nat :=
  (List.range (c.dom g)).filter fun v =>
    sp.all fun a => a.case != k || rowAllows c (sp.filter (·.row == a.row)) g v

/-- σ gives every unknown of a case in `sp` a value its rows allow. -/
def Respects (c : Ctx) (sp : List Atom) (σ : Completion) : Prop :=
  ∀ a ∈ sp, ∀ g, g < c.nfeat → c.knownAt a.case g = none → σ a.case g ∈ allowed c sp a.case g

def Fill.get : Fill → Nat → Nat → Option Nat
  | [], _, _ => none
  | ((k', g'), v) :: rest, k, g => if k' = k ∧ g' = g then some v else Fill.get rest k g

def Extends (σ : Completion) (F : Fill) : Prop := ∀ k g v, F.get k g = some v → σ k g = v

/-- Every entry names an unknown of a case in `sp`, once, with a value its rows allow. -/
def FillOK (c : Ctx) (sp : List Atom) (F : Fill) : Prop :=
  (F.map (·.1)).Nodup ∧ ∀ e ∈ F, e.1.2 < c.nfeat ∧ c.knownAt e.1.1 e.1.2 = none ∧
    (∃ a ∈ sp, a.case = e.1.1) ∧ e.2 ∈ allowed c sp e.1.1 e.1.2

/-! ## Rules and the claims -/

def ReadsOnly (S : List Nat) (f : Point → Stance) : Prop :=
  ∀ p q : Point, (∀ g ∈ S, p g = q g) → f p = f q

def InRegion (c : Ctx) (σ : Completion) (a : Atom) (p : Point) : Prop := ∀ g, p g ∈ region c σ a g

def Agrees (c : Ctx) (σ : Completion) (f : Point → Stance) (a : Atom) : Prop :=
  ∀ p, InRegion c σ a p → f p = a.stance

/-- Some rule over `S` agrees with every atom of `L` under `σ`. -/
def RuleFits (c : Ctx) (L : List Atom) (σ : Completion) (S : List Nat) : Prop :=
  ∃ f, ReadsOnly S f ∧ ∀ a ∈ L, Agrees c σ f a

/-- `a` and `b` take no common value on some feature of `S`. -/
def Parted (c : Ctx) (σ : Completion) (S : List Nat) (a b : Atom) : Prop :=
  ∃ g ∈ S, ∀ v ∈ region c σ a g, v ∉ region c σ b g

/-- Every clashing pair across `A` and `B` is parted on `S`. -/
def PartsAll (c : Ctx) (σ : Completion) (S : List Nat) (A B : List Atom) : Prop :=
  ∀ a ∈ A, ∀ b ∈ B, a.stance ≠ b.stance → Parted c σ S a b

/-- Claim (b), fits if filled: `F` is allowed, some completion extends it, and one rule over `S` agrees with every
atom of `L` under every completion that extends it. -/
def FitsIfFilled (c : Ctx) (L : List Atom) (S : List Nat) (F : Fill) : Prop :=
  FillOK c L F ∧ (∃ σ, Respects c L σ ∧ Extends σ F) ∧
    ∃ f, ReadsOnly S f ∧ ∀ σ, Respects c L σ → Extends σ F → ∀ a ∈ L, Agrees c σ f a
/-- Claim (a), fits as recorded: no fill needed. -/
def FitsAsRecorded (c : Ctx) (L : List Atom) (S : List Nat) : Prop := FitsIfFilled c L S []
/-- Claim (c), no completion fits: a completion exists, and under each one no rule over `S` agrees with all of `L`. -/
def NoCompletionFits (c : Ctx) (L : List Atom) (S : List Nat) : Prop :=
  (∃ σ, Respects c L σ) ∧ ∀ σ, Respects c L σ → ¬ RuleFits c L σ S
/-- The rows' conditions leave some unknown no value. -/
def NoCompletion (c : Ctx) (sp : List Atom) : Prop := ¬ ∃ σ, Respects c sp σ
/-- Every clash across `A` and `B` is parted on `S` under every completion of `sp` that extends the allowed fill `F`. -/
def PartsIfFilled (c : Ctx) (sp : List Atom) (S : List Nat) (F : Fill) (A B : List Atom) : Prop :=
  FillOK c sp F ∧ (∃ σ, Respects c sp σ ∧ Extends σ F) ∧
    ∀ σ, Respects c sp σ → Extends σ F → PartsAll c σ S A B
def PartsAsRecorded (c : Ctx) (sp : List Atom) (S : List Nat) (A B : List Atom) : Prop :=
  PartsIfFilled c sp S [] A B
/-- A completion of `sp` exists, and under each one some clash across `A` and `B` is not parted on `S`. -/
def NoParts (c : Ctx) (sp : List Atom) (S : List Nat) (A B : List Atom) : Prop :=
  (∃ σ, Respects c sp σ) ∧ ∀ σ, Respects c sp σ → ¬ PartsAll c σ S A B

/-! ## The computable checks -/

/-- The values `a` may take on `g`: fixed, filled, or what its case's rows allow. -/
def vals (c : Ctx) (sp : List Atom) (F : Fill) (a : Atom) (g : Nat) : List Nat :=
  match fixed c a g with
  | some vs => vs
  | none => match F.get a.case g with
    | some v => [v]
    | none => allowed c sp a.case g

def disjointB (xs ys : List Nat) : Bool := xs.all fun v => !ys.contains v

def partedB (c : Ctx) (sp : List Atom) (F : Fill) (S : List Nat) (a b : Atom) : Bool :=
  S.any fun g => g < c.nfeat && disjointB (vals c sp F a g) (vals c sp F b g)

def fillOKB (c : Ctx) (sp : List Atom) (F : Fill) : Bool :=
  decide (F.map (·.1)).Nodup && F.all fun e => decide (e.1.2 < c.nfeat) && c.knownAt e.1.1 e.1.2 == none &&
    sp.any (·.case == e.1.1) && (allowed c sp e.1.1 e.1.2).contains e.2

/-- Every unknown of a case in `sp` is filled or has an allowed value. -/
def coverB (c : Ctx) (sp : List Atom) (F : Fill) : Bool :=
  sp.all fun a => (List.range c.nfeat).all fun g =>
    c.knownAt a.case g != none || (F.get a.case g).isSome || !(allowed c sp a.case g).isEmpty

/-- The atom has one clause entry per feature, and every condition lists at least one value, each in the domain. -/
def wfB (c : Ctx) (a : Atom) : Bool :=
  a.clause.length == c.nfeat && (List.range c.nfeat).all fun g => match a.named g with
    | some vs => !vs.isEmpty && vs.all (· < c.dom g)
    | none => true

def partsAllB (c : Ctx) (sp : List Atom) (F : Fill) (S : List Nat) (A B : List Atom) : Bool :=
  A.all fun a => B.all fun b => a.stance == b.stance || partedB c sp F S a b

def fitsB (c : Ctx) (L : List Atom) (S : List Nat) (F : Fill) : Bool :=
  S.all (· < c.nfeat) && L.all (wfB c) && fillOKB c L F && coverB c L F && partsAllB c L F S L L

def partsB (c : Ctx) (sp : List Atom) (S : List Nat) (F : Fill) (A B : List Atom) : Bool :=
  (A ++ B).all (wfB c) && fillOKB c sp F && coverB c sp F && (A ++ B).all sp.contains && partsAllB c sp F S A B

def emptyB (c : Ctx) (sp : List Atom) : Bool :=
  sp.any fun a => (List.range c.nfeat).any fun g => c.knownAt a.case g == none && (allowed c sp a.case g).isEmpty

def unpartedB (c : Ctx) (σ : Completion) (S : List Nat) (a b : Atom) : Bool :=
  S.all fun g => (region c σ a g).any fun v => (region c σ b g).contains v

/-- The unknowns the atoms read on `S`, each once. -/
def slotsOf (c : Ctx) (S : List Nat) (as : List Atom) : List (Nat × Nat) :=
  (as.flatMap fun a => (S.filter fun g => (fixed c a g).isNone).map fun g => (a.case, g)).eraseDups

/-- Every choice of one value from each list. -/
def choices : List (List Nat) → List (List Nat)
  | [] => [[]]
  | vs :: rest => vs.flatMap fun v => (choices rest).map (v :: ·)

/-- The completion that gives the listed slots the listed values (0 elsewhere). -/
def assign : List (Nat × Nat) → List Nat → Completion
  | (k', g') :: ss, v :: vs, k, g => if k' = k ∧ g' = g then v else assign ss vs k g
  | _, _, _, _ => 0

/-- Every assignment of allowed values to the unknowns the core reads leaves some core pair meeting on all of `S`. -/
def coreHoldsB (c : Ctx) (sp : List Atom) (S : List Nat) (core : List (Atom × Atom)) : Bool :=
  S.all (· < c.nfeat) &&
    let slots := slotsOf c S (core.flatMap fun ab => [ab.1, ab.2])
    (choices (slots.map fun s => allowed c sp s.1 s.2)).all fun vs =>
      core.any fun ab => unpartedB c (assign slots vs) S ab.1 ab.2

/-- A core certificate for `NoCompletionFits`: clashing pairs of `L`. -/
def coreB (c : Ctx) (L : List Atom) (S : List Nat) (core : List (Atom × Atom)) : Bool :=
  L.all (wfB c) && coverB c L [] &&
    core.all (fun ab => L.contains ab.1 && L.contains ab.2 && ab.1.stance != ab.2.stance) && coreHoldsB c L S core

/-- A core certificate for `NoParts`: clashing pairs from `A` to `B`. -/
def corePartsB (c : Ctx) (sp : List Atom) (S : List Nat) (A B : List Atom) (core : List (Atom × Atom)) : Bool :=
  coverB c sp [] && (A ++ B).all sp.contains &&
    core.all (fun ab => A.contains ab.1 && B.contains ab.2 && ab.1.stance != ab.2.stance) && coreHoldsB c sp S core

/-! ## Soundness, proved by hand -/

section Proofs

variable {c : Ctx} {sp L A B : List Atom} {S : List Nat} {F : Fill} {σ : Completion}

theorem Fill.get_mem : ∀ {F : Fill} {k g v}, F.get k g = some v → ((k, g), v) ∈ F
  | [], _, _, _, h => by simp [Fill.get] at h
  | ((k', g'), w) :: rest, k, g, v, h => by
    unfold Fill.get at h
    split at h
    · rename_i hk
      obtain ⟨rfl, rfl⟩ := hk
      cases h
      exact List.mem_cons_self
    · exact List.mem_cons_of_mem _ (Fill.get_mem h)

theorem known_none_of_fixed (h : fixed c a g = none) : c.knownAt a.case g = none := by
  unfold fixed at h
  split at h
  · cases h
  · cases hk : c.knownAt a.case g <;> simp_all

theorem region_sub_vals (hR : Respects c sp σ) (hE : Extends σ F) (ha : a ∈ sp) (hg : g < c.nfeat) :
    ∀ v ∈ region c σ a g, v ∈ vals c sp F a g := by
  intro v hv
  unfold region at hv
  unfold vals
  cases hf : fixed c a g with
  | some vs => simp_all
  | none =>
    simp only [hf, Option.getD_none, List.mem_singleton] at hv
    subst hv
    cases hF : F.get a.case g with
    | some w => simp [hE _ _ _ hF]
    | none => exact hR a ha g hg (known_none_of_fixed hf)

theorem parted_of_partedB (hR : Respects c sp σ) (hE : Extends σ F) (ha : a ∈ sp) (hb : b ∈ sp)
    (h : partedB c sp F S a b = true) : Parted c σ S a b := by
  simp only [partedB, List.any_eq_true, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨g, hgS, hg, hd⟩ := h
  refine ⟨g, hgS, fun v hva hvb => ?_⟩
  have hin : (vals c sp F b g).contains v = true :=
    List.contains_iff_mem.mpr (region_sub_vals hR hE hb hg v hvb)
  simp only [disjointB, List.all_eq_true] at hd
  have := hd v (region_sub_vals hR hE ha hg v hva)
  simp_all

theorem headD_mem {l : List Nat} (h : l ≠ []) : l.headD 0 ∈ l := by
  cases l with
  | nil => exact absurd rfl h
  | cons x xs => simp

theorem fillOK_of (h : fillOKB c sp F = true) : FillOK c sp F := by
  simp only [fillOKB, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true, beq_iff_eq, List.any_eq_true,
    List.contains_iff_mem] at h
  refine ⟨h.1, fun e he => ?_⟩
  obtain ⟨⟨⟨h1, h2⟩, ⟨a, ha, hc⟩⟩, h4⟩ := h.2 e he
  exact ⟨h1, h2, ⟨a, ha, hc⟩, h4⟩

theorem fillOKB_nil : fillOKB c sp [] = true := by simp [fillOKB]

theorem under_of (h1 : fillOKB c sp F = true) (h2 : coverB c sp F = true) :
    FillOK c sp F ∧ ∃ σ, Respects c sp σ ∧ Extends σ F := by
  refine ⟨fillOK_of h1, fun k g => (F.get k g).getD ((allowed c sp k g).headD 0), ?_, ?_⟩
  · intro a ha g hg hk
    cases hF : F.get a.case g with
    | some v =>
      simp only [hF, Option.getD_some]
      exact ((fillOK_of h1).2 _ (Fill.get_mem hF)).2.2.2
    | none =>
      simp only [hF, Option.getD_none]
      apply headD_mem
      simp only [coverB, List.all_eq_true, List.mem_range, Bool.or_eq_true, bne_iff_ne, ne_eq] at h2
      rcases h2 a ha g hg with (h | h) | h
      · exact absurd hk h
      · simp [hF] at h
      · simpa using h
  · intro k g v hF
    simp [hF]

/-- With no fill, a covered space has a completion. -/
theorem exists_of_cover (h : coverB c sp [] = true) : ∃ σ, Respects c sp σ :=
  let ⟨σ, hR, _⟩ := (under_of fillOKB_nil h).2
  ⟨σ, hR⟩

theorem partsAll_of (hR : Respects c sp σ) (hE : Extends σ F) (hA : ∀ a ∈ A, a ∈ sp) (hB : ∀ b ∈ B, b ∈ sp)
    (h : partsAllB c sp F S A B = true) : PartsAll c σ S A B := by
  intro a ha b hb hne
  simp only [partsAllB, List.all_eq_true, Bool.or_eq_true, beq_iff_eq] at h
  rcases h a ha b hb with h | h
  · exact absurd h hne
  · exact parted_of_partedB hR hE (hA a ha) (hB b hb) h

/-- Claim (b) (and (a) with the empty fill) from its check. The rule: at each point, the stance of the first atom
whose possible values (`vals`, which do not depend on the completion) meet the point on `S`. -/
theorem fits_of_check (h : fitsB c L S F = true) : FitsIfFilled c L S F := by
  simp only [fitsB, Bool.and_eq_true, List.all_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨⟨⟨hS, _⟩, h1⟩, h2⟩, h3⟩ := h
  refine ⟨fillOK_of h1, (under_of h1 h2).2, ?_⟩
  let pred : Point → Atom → Bool := fun p b => S.all fun g => (vals c L F b g).contains (p g)
  refine ⟨fun p => match L.find? (pred p) with | some b => b.stance | none => .yesh, ?_, ?_⟩
  · intro p q hpq
    have : pred p = pred q := by
      funext b
      apply Bool.eq_iff_iff.mpr
      simp only [pred, List.all_eq_true]
      exact ⟨fun hh g hg => hpq g hg ▸ hh g hg, fun hh g hg => (hpq g hg).symm ▸ hh g hg⟩
    simp only [this]
  · intro σ hR hE a ha p hp
    have hva : ∀ g ∈ S, p g ∈ vals c L F a g := fun g hg => region_sub_vals hR hE ha (hS g hg) _ (hp g)
    have hpa : pred p a = true := by
      simp only [pred, List.all_eq_true]
      exact fun g hg => List.contains_iff_mem.mpr (hva g hg)
    cases hf : L.find? (pred p) with
    | none => exact absurd hpa (List.find?_eq_none.mp hf a ha)
    | some b =>
      show (match L.find? (pred p) with | some b => b.stance | none => .yesh) = a.stance
      rw [hf]
      by_cases hs : b.stance = a.stance
      · exact hs
      · exfalso
        simp only [partsAllB, List.all_eq_true, Bool.or_eq_true, beq_iff_eq] at h3
        rcases h3 a ha b (List.mem_of_find?_eq_some hf) with h | h
        · exact hs h.symm
        · simp only [partedB, List.any_eq_true, Bool.and_eq_true, decide_eq_true_eq, disjointB,
            List.all_eq_true] at h
          obtain ⟨g, hgS, _, hd⟩ := h
          have hpb := List.find?_some hf
          simp only [pred, List.all_eq_true] at hpb
          have h1 := hd (p g) (hva g hgS)
          have h2 := hpb g hgS
          simp only [Bool.not_eq_true'] at h1
          rw [h1] at h2
          exact Bool.false_ne_true h2

theorem fitsAsRecorded_of_check (h : fitsB c L S [] = true) : FitsAsRecorded c L S := fits_of_check h

theorem parts_of_check (h : partsB c sp S F A B = true) : PartsIfFilled c sp S F A B := by
  simp only [partsB, Bool.and_eq_true, List.all_eq_true, List.contains_iff_mem, List.mem_append] at h
  obtain ⟨⟨⟨⟨_, h1⟩, h2⟩, hsub⟩, h3⟩ := h
  exact ⟨fillOK_of h1, (under_of h1 h2).2, fun σ hR hE =>
    partsAll_of hR hE (fun a ha => hsub a (Or.inl ha)) (fun b hb => hsub b (Or.inr hb)) h3⟩

theorem partsAsRecorded_of_check (h : partsB c sp S [] A B = true) : PartsAsRecorded c sp S A B :=
  parts_of_check h

theorem noCompletion_of_empty (h : emptyB c sp = true) : NoCompletion c sp := by
  rintro ⟨σ, hR⟩
  simp only [emptyB, List.any_eq_true, List.mem_range, Bool.and_eq_true, beq_iff_eq, List.isEmpty_iff] at h
  obtain ⟨a, ha, g, hg, hk, he⟩ := h
  have := hR a ha g hg hk
  rw [he] at this
  exact List.not_mem_nil this

theorem choices_mem : ∀ (ss : List (Nat × Nat)) (al : Nat × Nat → List Nat) (f : Nat × Nat → Nat),
    (∀ s ∈ ss, f s ∈ al s) → ss.map f ∈ choices (ss.map al)
  | [], _, _, _ => by simp [choices]
  | s :: ss, al, f, h => by
    simp only [List.map_cons, choices, List.mem_flatMap, List.mem_map]
    exact ⟨f s, h s List.mem_cons_self, ss.map f,
      choices_mem ss al f (fun t ht => h t (List.mem_cons_of_mem _ ht)), rfl⟩

theorem assign_get : ∀ (ss : List (Nat × Nat)) (σ : Completion) (k g : Nat), (k, g) ∈ ss →
    assign ss (ss.map fun s => σ s.1 s.2) k g = σ k g
  | [], _, _, _, h => by simp at h
  | (k', g') :: ss, σ, k, g, h => by
    simp only [List.map_cons, assign]
    split
    · rename_i hk
      obtain ⟨rfl, rfl⟩ := hk
      rfl
    · rename_i hk
      rcases List.mem_cons.mp h with h | h
      · cases h
        exact absurd ⟨rfl, rfl⟩ hk
      · exact assign_get ss σ k g h

theorem region_assign {ss : List (Nat × Nat)} (hslot : (fixed c a g).isNone = true → (a.case, g) ∈ ss) :
    region c (assign ss (ss.map fun s => σ s.1 s.2)) a g = region c σ a g := by
  unfold region
  cases hf : fixed c a g with
  | some vs => rfl
  | none => simp [assign_get ss σ _ _ (hslot (by simp [hf]))]

theorem named_none_of_ge {a : Atom} {g : Nat} (hl : a.clause.length = c.nfeat) (hg : c.nfeat ≤ g) : a.named g = none := by
  unfold Atom.named
  rw [List.getD_eq_getElem?_getD, List.getElem?_eq_none (hl ▸ hg)]
  rfl

theorem wf_nonempty (hw : wfB c a = true) : region c σ a g ≠ [] := by
  simp only [wfB, Bool.and_eq_true, beq_iff_eq, List.all_eq_true, List.mem_range] at hw
  obtain ⟨hl, hall⟩ := hw
  unfold region fixed
  cases hn : a.named g with
  | some vs =>
    have hg : g < c.nfeat := by
      apply Nat.lt_of_not_le
      intro hge
      rw [named_none_of_ge hl hge] at hn
      cases hn
    have := hall g hg
    rw [hn] at this
    simp only [Bool.and_eq_true, Bool.not_eq_true', List.isEmpty_eq_false_iff] at this
    simpa using this.1
  | none => cases c.knownAt a.case g <;> simp

/-- Two atoms with different stances whose regions meet on every feature of `S` cannot both agree with one rule
over `S`. -/
theorem not_both (hwa : wfB c a = true) (hwb : wfB c b = true) (hu : unpartedB c σ S a b = true)
    (hne : a.stance ≠ b.stance) (f : Point → Stance) (hf : ReadsOnly S f) (ha : Agrees c σ f a)
    (hb : Agrees c σ f b) : False := by
  let common : Nat → Nat := fun g => ((region c σ a g).find? fun v => (region c σ b g).contains v).getD 0
  have hcommon : ∀ g ∈ S, common g ∈ region c σ a g ∧ common g ∈ region c σ b g := by
    intro g hg
    simp only [unpartedB, List.all_eq_true, List.any_eq_true] at hu
    obtain ⟨v, hv, hvb⟩ := hu g hg
    have hs : ((region c σ a g).find? fun v => (region c σ b g).contains v).isSome :=
      List.find?_isSome.mpr ⟨v, hv, hvb⟩
    obtain ⟨w, hw⟩ := Option.isSome_iff_exists.mp hs
    simp only [common, hw, Option.getD_some]
    exact ⟨List.mem_of_find?_eq_some hw, List.contains_iff_mem.mp (List.find?_some hw)⟩
  let p : Point := fun g => if g ∈ S then common g else (region c σ a g).headD 0
  let q : Point := fun g => if g ∈ S then common g else (region c σ b g).headD 0
  have hp : InRegion c σ a p := fun g => by
    by_cases hg : g ∈ S
    · simp only [p, hg, ↓reduceIte]; exact (hcommon g hg).1
    · simp only [p, hg, ↓reduceIte]; exact headD_mem (wf_nonempty hwa)
  have hq : InRegion c σ b q := fun g => by
    by_cases hg : g ∈ S
    · simp only [q, hg, ↓reduceIte]; exact (hcommon g hg).2
    · simp only [q, hg, ↓reduceIte]; exact headD_mem (wf_nonempty hwb)
  have hpq : f p = f q := hf p q fun g hg => by simp [p, q, hg]
  exact hne (by rw [← ha p hp, ← hb q hq, hpq])

/-- Regions that meet on every feature of `S` are not parted on `S`. -/
theorem not_parted (hu : unpartedB c σ S a b = true) : ¬ Parted c σ S a b := by
  rintro ⟨g, hg, hdis⟩
  simp only [unpartedB, List.all_eq_true, List.any_eq_true] at hu
  obtain ⟨v, hv, hvb⟩ := hu g hg
  exact hdis v hv (List.contains_iff_mem.mp hvb)

/-- Under any completion that respects `sp`, some core pair meets on all of `S`. -/
theorem core_unparted {core : List (Atom × Atom)} (h : coreHoldsB c sp S core = true) (hR : Respects c sp σ)
    (hsp : ∀ ab ∈ core, ab.1 ∈ sp ∧ ab.2 ∈ sp) : ∃ ab ∈ core, unpartedB c σ S ab.1 ab.2 = true := by
  simp only [coreHoldsB, Bool.and_eq_true, List.all_eq_true, decide_eq_true_eq] at h
  obtain ⟨hS, hall⟩ := h
  have hslot : ∀ x ∈ core.flatMap (fun ab => [ab.1, ab.2]), ∀ g ∈ S, (fixed c x g).isNone = true →
      (x.case, g) ∈ slotsOf c S (core.flatMap fun ab => [ab.1, ab.2]) := by
    intro x hx g hg hn
    exact List.mem_eraseDups.mpr
      (List.mem_flatMap.mpr ⟨x, hx, List.mem_map.mpr ⟨g, List.mem_filter.mpr ⟨hg, hn⟩, rfl⟩⟩)
  have hinsp : ∀ x ∈ core.flatMap (fun ab => [ab.1, ab.2]), x ∈ sp := by
    intro x hx
    simp only [List.mem_flatMap, List.mem_cons, List.not_mem_nil, or_false] at hx
    obtain ⟨ab, hab, rfl | rfl⟩ := hx
    · exact (hsp ab hab).1
    · exact (hsp ab hab).2
  have hmem := choices_mem (slotsOf c S (core.flatMap fun ab => [ab.1, ab.2]))
    (fun s => allowed c sp s.1 s.2) (fun s => σ s.1 s.2) (by
      intro s hs
      obtain ⟨x, hx, hs⟩ := List.mem_flatMap.mp (List.mem_eraseDups.mp hs)
      obtain ⟨g, hg, rfl⟩ := List.mem_map.mp hs
      obtain ⟨hgS, hn⟩ := List.mem_filter.mp hg
      exact hR x (hinsp x hx) g (hS g hgS) (known_none_of_fixed (Option.isNone_iff_eq_none.mp hn)))
  obtain ⟨ab, hab, hu⟩ := List.any_eq_true.mp (hall _ (by simpa using hmem))
  have hx1 : ab.1 ∈ core.flatMap (fun ab => [ab.1, ab.2]) := List.mem_flatMap.mpr ⟨ab, hab, by simp⟩
  have hx2 : ab.2 ∈ core.flatMap (fun ab => [ab.1, ab.2]) := List.mem_flatMap.mpr ⟨ab, hab, by simp⟩
  refine ⟨ab, hab, ?_⟩
  simp only [unpartedB, List.all_eq_true] at hu ⊢
  intro g hg
  rw [← region_assign (hslot _ hx1 g hg), ← region_assign (hslot _ hx2 g hg)]
  exact hu g hg

/-- Claim (c) from a core certificate. -/
theorem noFit_of_core {core : List (Atom × Atom)} (h : coreB c L S core = true) : NoCompletionFits c L S := by
  simp only [coreB, Bool.and_eq_true, List.all_eq_true, List.contains_iff_mem, bne_iff_ne, ne_eq] at h
  obtain ⟨⟨⟨hwf, hcov⟩, hcore⟩, hholds⟩ := h
  refine ⟨exists_of_cover hcov, fun σ hR ⟨f, hf, hag⟩ => ?_⟩
  obtain ⟨ab, hab, hu⟩ := core_unparted hholds hR fun ab hab => (hcore ab hab).1
  obtain ⟨⟨h1, h2⟩, hst⟩ := hcore ab hab
  exact not_both (hwf _ h1) (hwf _ h2) hu hst f hf (hag _ h1) (hag _ h2)

/-- `NoParts` from a core certificate of pairs from `A` to `B`. -/
theorem noParts_of_core {core : List (Atom × Atom)} (h : corePartsB c sp S A B core = true) :
    NoParts c sp S A B := by
  simp only [corePartsB, Bool.and_eq_true, List.all_eq_true, List.contains_iff_mem, List.mem_append, bne_iff_ne,
    ne_eq] at h
  obtain ⟨⟨⟨hcov, hsub⟩, hcore⟩, hholds⟩ := h
  refine ⟨exists_of_cover hcov, fun σ hR hP => ?_⟩
  obtain ⟨ab, hab, hu⟩ := core_unparted hholds hR fun ab hab =>
    ⟨hsub _ (Or.inl (hcore ab hab).1.1), hsub _ (Or.inr (hcore ab hab).1.2)⟩
  obtain ⟨⟨h1, h2⟩, hst⟩ := hcore ab hab
  exact not_parted hu (hP _ h1 _ h2 hst)

end Proofs

end EiluVeilu
