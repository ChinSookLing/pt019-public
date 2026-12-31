import Origin
namespace Rise
open Cross Chain Direct ZBridge
variable {N S a k j w l x y : Nat}

def Prime (p : Nat) := 2≤p ∧ ∀ d, d∣p → d=1 ∨ d=p

theorem perm_sep (hk : Nat.gcd S k=1) (hx : x<S) (hy : y<S)
    (eq : x*k%S=y*k%S) : x=y := by
  have ord : ∀ i b, i<b → b<S → i*k%S=b*k%S → False := by
    intro i b ib bs e
    have q := Nat.div_add_mod (i*k) S
    have r := Nat.div_add_mod (b*k) S
    have m := Nat.mul_le_mul_right k (Nat.le_of_lt ib)
    have z : (b-i)*k=S*(b*k/S)-S*(i*k/S) := by
      rw [Nat.mul_sub_right_distrib]; omega
    have c : S ∣ (b-i)*k := by
      rw [z,← Nat.mul_sub_left_distrib]
      exact Nat.dvd_mul_right _ _
    have g := cancel_to_gcd c
    rw [hk,Nat.mul_one] at g
    have := Nat.le_of_dvd (by omega : 0<b-i) g
    omega
  rcases Nat.lt_trichotomy x y with h|h|h
  · exact False.elim (ord x y h hy eq)
  · exact h
  · exact False.elim (ord y x h hx eq.symm)

theorem inverse (p : Prime S) (pk : 0<k) (ks : k<S) :
    ∃ a j, a<S ∧ a*k=S*j+1 ∧ j<k := by
  have ps := p.1
  have g : Nat.gcd S k = 1 := by
    rcases p.2 _ (Nat.gcd_dvd_left S k) with h|h
    · exact h
    · have := Nat.le_of_dvd pk (Nat.gcd_dvd_right S k); omega
  have ex : ∃ a, a<S ∧ a*k%S=1 := by
    apply Classical.byContradiction
    intro no
    have mem : 1 ∈ List.range S := List.mem_range.mpr (by omega)
    have u : (List.range S).length ≤ ((List.range S).erase 1).length := by
      apply tickets (List.nodup_range S) (fun b c => b<S ∧ b*k%S=c)
      · intro b hb
        have h := List.mem_range.mp hb
        have ne : b*k%S≠1 := fun e => no ⟨b,h,e⟩
        exact ⟨_,(List.mem_erase_of_ne ne).mpr (List.mem_range.mpr (Nat.mod_lt _ (by omega))),h,rfl⟩
      · intro i b c t u
        exact perm_sep g t.1 u.1 (t.2.trans u.2.symm)
    rw [List.length_erase_of_mem mem,List.length_range] at u
    omega
  obtain ⟨b,bs,e⟩ := ex
  have z := Nat.div_add_mod (b*k) S
  refine ⟨b,b*k/S,bs,by omega,?_⟩
  rw [Nat.div_lt_iff_lt_mul (by omega : 0<S),Nat.mul_comm k S]
  exact Nat.mul_lt_mul_of_pos_right bs pk

theorem shift_mod (k2 : 2≤k) (kn : k≤N) (pw : 0<w) (cap : w+2≤3*N)
    (inv : a*k=(N+1)*j+1)
    (hit : Arc N w l (N*j+1) (N*k)) :
    (N+1)∣w ∨ w%(N+1)=N+1-k := by
  have pn : 0<N := by omega
  unfold Arc at hit
  have xx : N*l*(N*k)=N*(N*(k*l)) := by
    simp only [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm]
  have yy : N*(N*j+1)*w=N*(N*(j*w)+w) := by
    rw [Nat.mul_assoc N (N*j+1),Nat.add_mul,Nat.one_mul,Nat.mul_assoc]
  rw [xx,yy,← Nat.mul_add,← Nat.mul_add] at hit
  have c := Nat.lt_of_mul_lt_mul_left hit.1
  have b := Nat.lt_of_mul_lt_mul_left hit.2
  have le : j*w≤k*l := by
    by_cases h : k*l<j*w
    · have z := Nat.mul_le_mul_left N (show k*l+1≤j*w by omega)
      rw [Nat.mul_add,Nat.mul_one] at z
      omega
    · omega
  let z := k*l-j*w
  have eq : z+j*w=k*l := Nat.sub_add_cancel le
  have u := congrArg (fun t => N*t) eq
  dsimp at u
  rw [Nat.mul_add] at u
  have zk : z≤k := by
    by_cases h : k<z
    · have s := Nat.mul_le_mul_left N (show k+1≤z by omega)
      rw [Nat.mul_add,Nat.mul_one] at s
      by_cases m : k=2
      · subst k; simp only [Nat.mul_two] at s; omega
      · have t := Nat.mul_le_mul_left N (show 3≤k by omega)
        rw [Nat.mul_comm N 3] at t
        omega
    · omega
  have aux : (N+1)*z+k*(a*w)=w+k*((N+1)*l) := by
    have g := congrArg (fun t => (N+1)*t) eq
    dsimp at g
    rw [Nat.mul_add,← Nat.mul_assoc (N+1) j, Nat.mul_left_comm (N+1) k l] at g
    rw [Nat.mul_left_comm k a,← Nat.mul_assoc a,inv,Nat.add_mul ((N+1)*j) 1 w,Nat.one_mul]
    omega
  let X := (N+1)*z
  have s : X=N*z+z := by unfold X; rw [Nat.add_mul,Nat.one_mul]
  have d : X=w ∨ X=w+k := by
    change X+k*(a*w)=w+k*((N+1)*l) at aux
    rcases Nat.lt_trichotomy (a*w) ((N+1)*l) with m|m|m
    · by_cases h : (N+1)*l=a*w+1
      · rw [h,Nat.mul_add,Nat.mul_one] at aux; omega
      · have r := Nat.mul_le_mul_left k (show a*w+2≤(N+1)*l by omega)
        rw [Nat.mul_add,Nat.mul_two] at r; omega
    · rw [m] at aux; omega
    · have r := Nat.mul_le_mul_left k (show (N+1)*l+1≤a*w by omega)
      rw [Nat.mul_add,Nat.mul_one] at r; omega
  rcases d with d|d
  · exact Or.inl ⟨z,d.symm⟩
  · right
    have zz : z≠0 := by intro h; unfold X at d; rw [h,Nat.mul_zero] at d; omega
    have t : w=(N+1-k)+(N+1)*(z-1) := by
      rw [Nat.mul_sub_left_distrib,Nat.mul_one]
      change (N+1)*z=w+k at d
      rw [d]
      have m := Nat.mul_le_mul_left (N+1) (show 1≤z by omega)
      rw [Nat.mul_one] at m
      omega
    rw [t,Nat.add_mul_mod_self_left,Nat.mod_eq_of_lt (by omega)]
end Rise
#print axioms Rise.perm_sep
#print axioms Rise.inverse
#print axioms Rise.shift_mod
