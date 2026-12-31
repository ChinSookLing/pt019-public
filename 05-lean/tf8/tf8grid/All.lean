import TF8G.P131
import TF8G.P137
import TF8G.P139
import TF8G.P149
import TF8G.P151
import TF8G.P157
import TF8G.P163
import TF8G.P167
import TF8G.P173
import TF8G.P179
import TF8G.P181
import TF8G.P191
import TF8G.P193
import TF8G.P197
import TF8G.P199
import TF8G.P211
import TF8G.P223
import TF8G.P227
import TF8G.P229
import TF8G.P233
import TF8G.P239
import TF8G.P241
import TF8G.P251

/-- all 23 seed primes pass the 8p grid check -/
theorem TF8.grid_all : ∀ p ∈ [131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251], TF8.gridCheck p = true := by
  intro p hp
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
  rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  · exact TF8.grid131
  · exact TF8.grid137
  · exact TF8.grid139
  · exact TF8.grid149
  · exact TF8.grid151
  · exact TF8.grid157
  · exact TF8.grid163
  · exact TF8.grid167
  · exact TF8.grid173
  · exact TF8.grid179
  · exact TF8.grid181
  · exact TF8.grid191
  · exact TF8.grid193
  · exact TF8.grid197
  · exact TF8.grid199
  · exact TF8.grid211
  · exact TF8.grid223
  · exact TF8.grid227
  · exact TF8.grid229
  · exact TF8.grid233
  · exact TF8.grid239
  · exact TF8.grid241
  · exact TF8.grid251

#print axioms TF8.grid_all
