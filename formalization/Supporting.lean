import Std

def dot4 (a b : Nat) : Bool :=
  ([0,1,2,3] : List Nat).foldl
    (fun parity i => parity != (a.testBit i && b.testBit i)) false

def goodCharacters (a b : Nat) : List Nat :=
  (List.range 16).filter (fun c => dot4 a c && dot4 b c)

def nonzeroVectors : List Nat := (List.range 15).map (· + 1)

set_option maxRecDepth 20000 in
set_option maxHeartbeats 4000000 in
theorem fourSimultaneousCharacters :
    nonzeroVectors.all (fun a => nonzeroVectors.all
      (fun b => decide (4 ≤ (goodCharacters a b).length))) = true := by
  decide

theorem exactlyFourOnIndependentCoordinates :
    goodCharacters 1 2 = [3,7,11,15] := by
  decide

#print axioms fourSimultaneousCharacters
#print axioms exactlyFourOnIndependentCoordinates
