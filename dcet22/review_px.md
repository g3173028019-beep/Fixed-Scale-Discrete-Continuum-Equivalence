# Independent check of PX

**Verdict.** [PX](post_paths.md) passes under its Section 1 assumptions. The bound on the absolute matrix in Section 4 is valid, including for ill-conditioned and redundant path expansions. It supplies the missing hypothesis for the covariance construction of [DMP](dual_review_mp.md). The conclusion is qualitative existence in a finite separated dimension with sufficiently late times. The review uses the earlier MP and UG-P inputs.

## 1. The absolute matrix estimate

Let \(k\) bound the number of active singular features of any packet vector \(v_a\), and let \(\Delta\) bound the degree of the scalar nonorthogonality graph. The latter follows from the overlap degree times the common rank bound. Let \(N\) bound the number of connected sets of size at most \(k\) containing a fixed index. Such a bound depends only on \(\Delta,k\), since these sets are contained in a ball of radius \(k-1\).

Fix a letter \(p\) and write \(w_a=A_p v_a\). Each paired input feature contributes at most one reversed feature to its expansion, so at most \(k\) output indices occur. If two distinct components of this active list had nonorthogonal spans, some pair of their generating features would have nonzero inner product, contradicting the component partition. Hence for this \(a\) the decomposition into component spans is orthogonal. For a component \(J\) the resulting vector is exactly \(P_J w_a\), regardless of any dependence inside \(J\). This is the point that permits large scalar cancellations.

With \(A_J,B_J\) as in PX, Parseval gives
\[
 \sum_{a\in A_J}\|P_J w_a\|^2
 \le \operatorname{tr}(P_J A_p^2 P_J)\le k\|A_p\|^2,\qquad
 \sum_{b\in B_J}\|P_J v_b\|^2=\operatorname{rank} P_J\le k .
\]
On nonnegative finitely supported tests \(x,y\), entrywise absolute values therefore satisfy
\[
 \sum_{a,b} x_a y_b |\langle v_b,A_p v_a\rangle|
 \le k\|A_p\|\sum_J\|x|_{A_J}\|_2\,\|y|_{B_J}\|_2
 \le k^2\sqrt N\,\|A_p\|\,\|x\|_2\|y\|_2 .
\]
Indeed \(a\) belongs to at most \(k\) first sets. If \(P_Jv_b\ne0\), at least one generating feature in \(J\) pairs nontrivially with \(v_b\), so \(b\) belongs to at most \(kN\) second sets. This argument needs no global orthogonality across choices of \(a\), no estimate on individual expansion terms and no bounded cardinality of the rectangles. Density proves the claimed operator bound.

In applying DMP choose its positive-vector constant \(C\) larger than \(\sum_p k^2\sqrt N\|A_p\|\), or simply larger than the actual norm of the sum of absolute matrices. Its earlier illustrative value for individual blocks need not work with the path expansion. The two-column construction now gives the exact ordinary covariance and \(B_p=R A_p R^*\), with uniformly bounded coefficients and marks. Its nonzero columns meet only incident packets, since a nonzero block in (PX1) requires at least one joining arrow. Multiplication of (PX3) by \(R^*\) on the unrestricted leg gives (MP3) at polynomial extra cost.

## 2. Paths, congruences and heat

Bounded reuse is used on the necessity side. Every nonzero action on a projected row requires one active word specification, and a bounded-depth spatial row span allows uniformly finitely many such specifications. The same count applies on the images of the opposite projected rows under \(P_i^*\). At most the rank bound many of these images suffice to span \(F_i\), which proves the stated overlap bound.

For sufficiency, (PX1) and bounded overlap imply a uniformly finite set of possible successor spaces on an entire \(F_i\). Fixed projected prefixes therefore permit interpolation at bounded cost on this whole space. In expanding a long projected product by (PX1), each individual arrow resets the input for the next step to one opposite space. This is why the differential word length grows linearly. One never needs a bound on the number of energies reached by an entire eigenspace. The unit lies in one such \(F_i\) since its energy is simple and the spaces span. This gives the SC argument at the unit and the [UG-P](../dcet21/unbounded_new_gram.md) operator growth argument at arbitrary starts. Every nonzero arrow has at least one nonzero original path, so a fixed number of original energy comparisons suffices for its endpoints.

The singular decomposition uses separate indexed copies of the input and output spaces for a pair of distinct adjoint arrows, including when their energies agree. A self-paired arrow admits symmetric diagonalization. Componentwise choices take place within bounded graph distance in the AM bases. The resulting scalar feature graph and anchor argument are thus available independently of the sizes and signs of \(c_{pi}\).

In (MP4) the right side uses the **source** selector \(Q\). For the new output list each active input has only one paired index. Parseval over the physical rows and (PX2) bound the squared coefficient sums by \(e^{O(h_P+h_Q)}\) up to polynomial factors. Including all joining arrows in the incidence relation is essential, since a zero physical transition may still have a nonzero formal image. In (MP6) every extra exponential coefficient factor occurs within boundedly many incident steps of a heat factor. Comparability of heights gives \(C(1+t)e^{C h-c t h}\) as in PX. The same support bounds give the singleton targets and the Gram-then-reversal matching used in MP. Thus the prior symmetric transport and US realization apply.

The illustration in Section 6 should be read subject to the standing requirement of finitely many path labels at each initial energy. Uniformly bounded ranks of individual retained paths alone do not supply that requirement by counting. Under test 1 it also follows by coloring the overlap graph in each finite-dimensional energy space. This qualification does not change the theorem.
