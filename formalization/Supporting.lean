import Lean
namespace TernarySwap

theorem doubleTwo (ia ib : Int)
    (improves : ia + ib < 4) :
    (if ia = 2 then 1 else 0) + (if ib = 2 then 1 else 0) < (2 : Int) := by
  split <;> split <;> omega

theorem doubleOne (ia ib : Int)
    (improves : ia + ib < 2) :
    (if ia = 1 then 1 else 0) + (if ib = 1 then 1 else 0) < (2 : Int) := by
  split <;> split <;> omega

theorem mixedSource (ia ib : Int) (ha : 0 ≤ ia) (hb : 0 ≤ ib)
    (improves : ia + ib < 3) (heavy : ia = 2 ∨ ib = 2) :
    (ia = 2 ∧ ib = 0) ∨ (ia = 0 ∧ ib = 2) := by
  rcases heavy with h | h <;> omega

theorem mixedTie (jc ja jb : Int)
    (hc : 0 ≤ jc ∧ jc ≤ 1) (ha : 0 ≤ ja) (hb : 0 ≤ jb)
    (noNewHeavy : ja ≠ 2 ∧ jb ≠ 2)
    (ca : ja ≤ 2) (cb : jb ≤ 2)
    (noNewLight : (1 : Int) + (if ja = 1 then 1 else 0) +
      (if jb = 1 then 1 else 0) ≤ jc) :
    jc = 1 ∧ ja = 0 ∧ jb = 0 := by
  split at noNewLight <;> split at noNewLight <;> omega

end TernarySwap
#print axioms TernarySwap.doubleTwo
#print axioms TernarySwap.doubleOne
#print axioms TernarySwap.mixedSource
#print axioms TernarySwap.mixedTie
