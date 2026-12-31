/- PT-019, join of concentrated and dispersed bands. Lean 4.16 core.
   (8), (9) in the note use rationals. Represent T, K=B*D, and (p,Dprev/Dolder,1)
   in three independent common integer units. Denominator for (p,Dprev/Dolder,1) is M.
   No claim about the analytic input (8) is made in this file. -/
namespace PT019.Join

-- X is previous shifted mass, Y older mass, K the previous weight, J older.
theorem look {X Y K J D M : Nat} (hk : 0 < K)
    (hist : Y*K ≤ X*J) (localRatio : 9*D*J ≤ 10*M*K) :
    9*D*Y ≤ 10*M*X := by
  apply Nat.le_of_mul_le_mul_left _ hk
  rw [Nat.mul_comm K, Nat.mul_comm K]
  calc
    9*D*Y*K = 9*D*(Y*K) := by ac_rfl
    _ ≤ 9*D*(X*J) := Nat.mul_le_mul_left _ hist
    _ = 9*D*J*X := by ac_rfl
    _ ≤ 10*M*K*X := Nat.mul_le_mul_right X localRatio
    _ = 10*M*X*K := by ac_rfl

theorem budget {X Y Z D M p : Nat} (hm : 0 < M)
    (comp : 9*D*Y ≤ 10*M*X)
    (cost : 80*M*X ≤ 80*M*Z + 81*p*Y) :
    8*D*X ≤ 8*D*Z + 9*p*X := by
  have h : 80*(M*D*X) ≤ 80*(M*D*Z) + 90*(M*p*X) := by
    calc
      _ = D*(80*M*X) := by ac_rfl
      _ ≤ D*(80*M*Z+81*p*Y) := Nat.mul_le_mul_left _ cost
      _ = 80*(M*D*Z) + 9*p*(9*D*Y) := by
        rw [Nat.mul_add]; congr 1 <;> ac_rfl
      _ ≤ 80*(M*D*Z) + 9*p*(10*M*X) :=
        Nat.add_le_add_left (Nat.mul_le_mul_left _ comp) _
      _ = 80*(M*D*Z) + 90*(M*p*X) := by
        rw [show 90 = 9*10 from rfl]; ac_rfl
  apply Nat.le_of_mul_le_mul_left _ hm
  rw [Nat.mul_add]
  rw [show M*(8*D*X) = 8*(M*D*X) by ac_rfl,
      show M*(8*D*Z) = 8*(M*D*Z) by ac_rfl,
      show M*(9*p*X) = 9*(M*p*X) by ac_rfl]
  omega

theorem pay {X Z D p K W : Nat} (hd : 0 < D)
    (loss : 8*D*X ≤ 8*D*Z+9*p*X)
    (reserve : 8*D*W + 9*p*K ≤ 8*D*K) :
    X*W ≤ Z*K := by
  have p1 : 8*(D*X*W) + 9*(p*X*K) ≤ 8*(D*X*K) := by
    calc
      _ = (8*D*W+9*p*K)*X := by rw [Nat.add_mul]; congr 1 <;> ac_rfl
      _ ≤ 8*D*K*X := Nat.mul_le_mul_right X reserve
      _ = _ := by ac_rfl
  have p2 : 8*(D*X*K) ≤ 8*(D*Z*K) + 9*(p*X*K) := by
    calc
      _ = 8*D*X*K := by ac_rfl
      _ ≤ (8*D*Z+9*p*X)*K := Nat.mul_le_mul_right K loss
      _ = _ := by rw [Nat.add_mul]; congr 1 <;> ac_rfl
  apply Nat.le_of_mul_le_mul_left _ hd
  rw [← Nat.mul_assoc, ← Nat.mul_assoc]
  omega

theorem cross {A X Z H K W : Nat} (hk : 0<K)
    (old : A*K ≤ X*H) (now : X*W ≤ Z*K) : A*W ≤ Z*H := by
  apply Nat.le_of_mul_le_mul_left _ hk
  rw [Nat.mul_comm K, Nat.mul_comm K]
  calc
    A*W*K = A*K*W := by ac_rfl
    _ ≤ X*H*W := Nat.mul_le_mul_right W old
    _ = X*W*H := by ac_rfl
    _ ≤ Z*K*H := Nat.mul_le_mul_right H now
    _ = Z*H*K := by ac_rfl

-- T is shifted surviving length, K the weight, D and p are pre-step values.
theorem retain (T K D p j : Nat → Nat) (M m : Nat) (hm : 0 < M)
    (pos : ∀ i, i < m → 0 < K i ∧ 0 < D i)
    (earlier : ∀ i, i < m → j i ≤ i)
    (ratio : ∀ i, i < m → 9*D i*K (j i) ≤ 10*M*K i)
    (cost : ∀ i, i < m → 80*M*T i ≤ 80*M*T (i+1)+81*p i*T (j i))
    (res : ∀ i, i < m → 8*D i*K (i+1)+9*p i*K i ≤ 8*D i*K i) :
    ∀ a, a ≤ m → T a*K m ≤ T m*K a := by
  have loop : ∀ i, i ≤ m → ∀ a, a ≤ i → T a*K i ≤ T i*K a := by
    intro i
    induction i with
    | zero =>
      intro _ a ha
      have : a = 0 := by omega
      subst a; exact Nat.le_refl _
    | succ i ih =>
      intro hi a ha
      by_cases h : a = i+1
      · subst a; exact Nat.le_refl _
      have lt : i < m := hi
      obtain ⟨hk,hd⟩ := pos i lt
      have prev := ih (by omega)
      have recent := look hk (prev (j i) (earlier i lt)) (ratio i lt)
      have step := pay hd (budget hm recent (cost i lt)) (res i lt)
      exact cross hk (prev a (by omega)) step
  exact loop m (Nat.le_refl _)


-- Total transfer between later light bands and earlier decreases.
def total (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | k+1 => total f k + f k

theorem swap (a : Nat → Nat → Nat) (m n : Nat) :
    total (fun i => total (a i) n) m =
    total (fun j => total (fun i => a i j) m) n := by
  induction m with
  | zero =>
    induction n with
    | zero => rfl
    | succ n ih => simp only [total] at *; omega
  | succ m ih =>
    rw [total, ih]
    clear ih
    induction n with
    | zero => rfl
    | succ n hn =>
      simp only [total] at *
      omega

theorem rowBound (a : Nat → Nat → Nat) (b d : Nat → Nat) (m n : Nat)
    (h : ∀ i, i < m → d i ≤ b i + total (a i) n) :
    total d m ≤ total b m + total (fun i => total (a i) n) m := by
  induction m with
  | zero => simp [total]
  | succ m ih =>
    have u := ih (fun i hi => h i (by omega))
    have v := h m (by omega)
    simp only [total]
    omega

theorem colBound (f d : Nat → Nat) (n : Nat)
    (h : ∀ j, j < n → 40*f j ≤ d j) :
    40*total f n ≤ total d n := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    have u := ih (fun j hj => h j (by omega))
    have v := h n (by omega)
    simp only [total]
    omega

theorem debt (a : Nat → Nat → Nat) (b d : Nat → Nat) (m M : Nat)
    (base : 160*total b m ≤ 153*M)
    (row : ∀ i, i < m → d i ≤ b i + total (a i) m)
    (column : ∀ j, j < m → 40*total (fun i => a i j) m ≤ d j) :
    52*total d m ≤ 51*M := by
  have r := rowBound a b d m m row
  rw [swap] at r
  have c := colBound (fun j => total (fun i => a i j) m) d m column
  omega

theorem allowance {N s : Nat} (hn : 100 ≤ N) (hs : 100*s ≤ N) :
    40*9*s ≤ 4*N-9 := by omega

theorem lightUpdate {N A B C : Nat} (h : (4*N-9)*(B-C) = 9*(A-B))
    (n : 100 ≤ N) (bc : C ≤ B) (ab : B ≤ A) :
    (4*N-9)*C+9*A = 4*N*B := by
  have g : (4*N-9)*B = (4*N-9)*(B-C)+(4*N-9)*C := by
    rw [← Nat.mul_add, Nat.sub_add_cancel bc]
  have g' : 4*N*B = (4*N-9)*B+9*B := by
    rw [← Nat.add_mul, Nat.sub_add_cancel (show 9 ≤ 4*N by omega)]
  omega

theorem uniformDecay : 400^100 < 10*391^100 := by decide +kernel
theorem shiftedPositive {N : Nat} (hn : 100 ≤ N) : 520 < 120*N := by omega
theorem anchors {n r j b : Nat} (few : 20*(r+4) ≤ 3*n)
    (collision : 20*j < 3*n+60) (candidates : 3*n ≤ 10*(b+1)) :
    r+j < b := by omega

#print axioms look
#print axioms budget
#print axioms pay
#print axioms cross
#print axioms retain
#print axioms swap
#print axioms rowBound
#print axioms colBound
#print axioms debt
#print axioms allowance
#print axioms lightUpdate
#print axioms uniformDecay
#print axioms shiftedPositive
#print axioms anchors
end PT019.Join
