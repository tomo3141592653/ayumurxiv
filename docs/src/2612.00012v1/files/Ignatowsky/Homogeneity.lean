import Mathlib.Topology.Instances.RealVectorSpace
import Mathlib.Tactic.Abel

/-! # From homogeneous increments to real-linear coordinate changes -/

namespace Ignatowsky

variable {E : Type*} [AddCommGroup E] [Module ℝ E] [TopologicalSpace E] [ContinuousSMul ℝ E]
  {F : Type*} [AddCommGroup F] [Module ℝ F] [TopologicalSpace F] [ContinuousSMul ℝ F]
  [IsTopologicalAddGroup F] [T2Space F]

/-- Translating the base event does not change the transformed displacement. -/
def HasHomogeneousIncrements (f : E → F) : Prop :=
  ∀ x h, f (x + h) - f x = f h - f 0

/-- Continuity rules out discontinuous additive functions. Subtracting the
image of the origin gives the linear part even for noncoincident origins. -/
def linearPart (f : E → F) (hf : Continuous f) (hh : HasHomogeneousIncrements f) :
    E →L[ℝ] F := by
  let g : E →+ F :=
    { toFun := fun x => f x - f 0
      map_zero' := sub_self _
      map_add' := fun x y => by
        have h := eq_add_of_sub_eq (hh x y)
        rw [h]
        abel }
  exact g.toRealLinearMap (hf.sub continuous_const)

theorem linearPart_apply (f : E → F) (hf : Continuous f) (hh : HasHomogeneousIncrements f)
    (x : E) : linearPart f hf hh x = f x - f 0 :=
  rfl

theorem affine_decomposition (f : E → F) (hf : Continuous f)
    (hh : HasHomogeneousIncrements f) (x : E) : f x = linearPart f hf hh x + f 0 := by
  rw [linearPart_apply, sub_add_cancel]

end Ignatowsky
