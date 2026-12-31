import Wide
namespace Rise
open Chain Cross ZBridge
variable {N m r a D w u c : Nat} {V : Fin m → Nat} {W : Fin r → Nat}

def Fits (N : Nat) (V : Fin m → Nat) : Prop :=
  Pos V ∧ Limit N V ∧
  ((m<N ∧ Prime (N+1) ∧ ∀ i, ¬(N+1)∣V i) ∨
  (¬Has V N ∧ ∀ b, N/6≤b → b<N → Has V (N+1+b) → ¬Has V b))

theorem transfer (ha : a<D) (good : ok N u a D)
    (cong : (c*w)%D=u%D ∨ (c*w+u)%D=0) :
    ok N w ((a*c)%D) D := by
  have eq : (a*c%D*w)%D=(a*(c*w))%D := by
    rw [← Nat.mul_assoc a c w,Nat.mod_mul_mod]
  have byres : ∀ y, ok N u y D → (a*(c*w))%D=(y*u)%D → ok N w ((a*c)%D) D := by
    intro y h e
    unfold ok at h ⊢
    rw [eq,e]
    exact h
  rcases cong with same|op
  · apply byres a good
    rw [Nat.mul_mod a (c*w),Nat.mul_mod a u,same]
  · apply byres (D-a) (mirror (by omega) (by omega) good)
    have de : a*(c*w)+(a*u)=a*(c*w+u) := by rw [Nat.mul_add]
    have g : (a*(c*w)+a*u)%D=0 := by
      rw [de,Nat.mul_mod,op,Nat.mul_zero,Nat.zero_mod]
    have z : ((D-a)*u+a*u)%D=0 := by
      rw [← Nat.add_mul,Nat.sub_add_cancel (by omega : a≤D),Nat.mul_mod_right]
    have mm : (a*(c*w)+a*u+(D-a)*u)%D=((D-a)*u+a*u+a*(c*w))%D := by
      congr 1; omega
    rw [Nat.add_mod (a*(c*w)+a*u),g,Nat.zero_add,Nat.mod_mod,
        Nat.add_mod ((D-a)*u+a*u),z,Nat.zero_add,Nat.mod_mod] at mm
    exact mm.symm

theorem lift (pn : 44≤N) (nm : 0<m) (base : Fits N W)
    (matchD : ∀ a D, Sample N a D → ∃ c, ∀ i, ∃ j,
      (c*V i)%D=W j%D ∨ (c*V i+W j)%D=0) :
    ∃ b D, 0<b ∧ b<D ∧ D≤4*N*N ∧ ∀ i, ok N (V i) b D := by
  obtain ⟨a,D,s,pa,ad,lim,g⟩ := D3 pn base.1 base.2.1 base.2.2
  obtain ⟨c,all⟩ := matchD a D s
  have okall (i) : ok N (V i) (a*c%D) D := by
    obtain ⟨j,h⟩ := all i
    exact transfer ad (g j) h
  have nz : a*c%D ≠ 0 := by
    intro z
    have h := okall ⟨0,nm⟩
    simp [ok,z] at h
    omega
  exact ⟨a*c%D,D,by omega,Nat.mod_lt _ (by omega),lim,okall⟩

theorem signed (v : Fin m → Int) (pn : 44≤N)
    (fits : Fits N (fun i => (v i).natAbs)) :
    Win N (fun i => (v i).natAbs) := by
  obtain ⟨a,D,_,p,l,_,good⟩ := D3 pn fits.1 fits.2.1 fits.2.2
  exact ⟨a,D,p,l,good⟩

theorem word_zero {i : Fin m} {k P G} (pn : 44≤N) (word : Word N i k P G)
    (cut : ∀ v, Sol G i (2*k) v →
      (∀ j, (∃ b, Back G i (2*k) j b) →
        Back G i (2*k) j (v j) ∧ ∀ b, Back G i (2*k) j b → v j ≤ b) →
      Fits N v) :
    ∃ x, Back G i (2*k) x 0 := by
  apply Classical.byContradiction
  intro no
  obtain ⟨v,sol,reach⟩ := assemble (by omega) word (fun x h => no ⟨x,h⟩)
  have fit := cut v sol reach
  obtain ⟨a,D,_,p,l,_,good⟩ := D3 pn fit.1 fit.2.1 fit.2.2
  exact sol_no_win word sol ⟨a,D,p,l,good⟩
end Rise
#print axioms Rise.transfer
#print axioms Rise.lift
#print axioms Rise.signed
#print axioms Rise.word_zero
