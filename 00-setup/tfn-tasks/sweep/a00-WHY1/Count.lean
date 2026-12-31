import Tick
namespace Direct
variable {X Y : Type}

def rows (s : List X) (f : X → List Nat) : List (X × Nat) :=
  s.flatMap fun i => (f i).map fun t => (i,t)

theorem mem_rows {s : List X} {f : X → List Nat} {i t} :
    (i,t) ∈ rows s f ↔ i ∈ s ∧ t ∈ f i := by
  simp [rows]

theorem nd_rows {s : List X} {f : X → List Nat} (hs : s.Nodup)
    (hf : ∀ i, (f i).Nodup) : (rows s f).Nodup := by
  induction s with
  | nil => simp [rows]
  | cons a l ih =>
    obtain ⟨notin,ok⟩ := List.nodup_cons.mp hs
    have same : rows (a::l) f = ((f a).map fun x => (a,x)) ++ rows l f := by simp [rows]
    rw [same]
    apply List.pairwise_append.mpr
    refine ⟨List.Pairwise.map _ (fun _ _ h e => h (congrArg Prod.snd e)) (hf a),ih ok,?_⟩
    intro i hi j hj eq
    obtain ⟨x,_,rfl⟩ := List.mem_map.mp hi
    subst j
    exact notin (mem_rows.mp hj).1

theorem len_rows (s : List X) (n : Nat) :
    (rows s (fun _ => List.range n)).length=s.length*n := by
  induction s with
  | nil => simp [rows]
  | cons i l ih =>
    have same : rows (i::l) (fun _ => List.range n) =
        ((List.range n).map fun x => (i,x)) ++ rows l (fun _ => List.range n) := by simp [rows]
    rw [same,List.length_append,List.length_map,List.length_range,ih,List.length_cons,Nat.succ_mul]
    omega

theorem tickets {d : List X} {b : List Y} (hd : d.Nodup) (F : X → Y → Prop)
    (all : ∀ x, x ∈ d → ∃ y, y ∈ b ∧ F x y)
    (unique : ∀ x z y, F x y → F z y → x=z) : d.length ≤ b.length := by
  classical
  induction d generalizing b with
  | nil => simp
  | cons x l ih =>
    obtain ⟨notin,nd⟩ := List.nodup_cons.mp hd
    obtain ⟨y,hy,fy⟩ := all x (by simp)
    have r : l.length ≤ (b.erase y).length := by
      apply ih nd
      intro a ha
      obtain ⟨z,hz,fz⟩ := all a (by simp [ha])
      have ne : z≠y := by
        intro e
        subst z
        exact notin ((unique a x y fz fy) ▸ ha)
      exact ⟨z,(List.mem_erase_of_ne ne).mpr hz,fz⟩
    rw [List.length_erase_of_mem hy] at r
    have h : 0<b.length := List.length_pos_of_mem hy
    rw [List.length_cons]
    omega

def windows (p T : Nat) (L : Nat → Nat) :=
  rows (List.range' 1 (p-1)) (fun j => List.range' (L j) (T+1-L j))

theorem in_window {p T : Nat} {L : Nat → Nat} {j t} :
    (j,t) ∈ windows p T L ↔ 0<j ∧ j<p ∧ L j≤t ∧ t≤T := by
  simp only [windows,mem_rows,List.mem_range',Nat.one_mul]
  constructor
  · rintro ⟨⟨x,hx,rfl⟩,⟨u,hu,rfl⟩⟩
    omega
  · rintro ⟨a,b,c,d⟩
    exact ⟨⟨j-1,by omega,by omega⟩,⟨t-L j,by omega,by omega⟩⟩

theorem same_windows (p T l : Nat) :
    (windows p T (fun _ => l)).length = (p-1)*(T+1-l) := by
  have h (s : List Nat) :
      (rows s (fun _ => List.range' l (T+1-l))).length = s.length*(T+1-l) := by
    induction s with
    | nil => simp [rows]
    | cons a s ih =>
      simp only [rows,List.flatMap_cons,List.length_append,List.length_map,List.length_range',
        List.length_cons,Nat.succ_mul] at *
      omega
  rw [windows,h,List.length_range']
end Direct
#print axioms Direct.mem_rows
#print axioms Direct.nd_rows
#print axioms Direct.len_rows
#print axioms Direct.tickets
#print axioms Direct.in_window
#print axioms Direct.same_windows
