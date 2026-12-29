# Frequency and the minimum number of projected letters

## 1. A two-sided comparison

Let \(M\) be closed, connected and smooth. Use the all-order positive-gap record of [F](../dcet2/lead_frame.md). Let \(W_k\) be its propagated half space through \(k\) letters. An equivalent definition is the closed span of projected multiplication products of length at most \(k\) on \(1\), allowing arbitrary energy projections. This follows from the spectral theorem for any one positive heat step as in F. Put
\[
            V_R=\bigoplus_{\sqrt{\lambda}\le R} H_\lambda
\]
in the reached space. The argument uses frequency \(R\) and Laplace eigenvalue \(R^2\). Denote the gradient algebra by \(\mathcal A\) and assume that some \(d=\dim M\) of its elements have independent differentials at a point. Assume also the spanning hypothesis [SV](../dcet21/lead_spanning.md), so that the analytic finite quotient [AQ](../dcet21/lead_analytic.md) and the regular coordinates of [AT](../dcet21/lead_lifts.md) are available. In particular these assumptions hold under the original full-rank all-order high-rank comparison.

**Theorem SC.** There is \(C<\infty\) such that for all \(R\ge1\),
\[
                       V_R\subset W_{\lceil C R\rceil}.          \tag{SC1}
\]
If the initial spaces of the nonzero blocks \(\Pi_\mu A_p|_{H_\lambda}\) have bounded overlap degree on each level, uniformly over the levels, then also
\[
                       W_k\subset V_{C(1+k)} .                    \tag{SC2}
\]
The latter conclusion also applies to the bounded-valence short-loop resolutions covered by [QV5](uv_ore.md). Under both inclusions,
\[
    \dim W_k\asymp(1+k)^d,\qquad
    C_1^{-1}(1+\lambda)\le1+\mu\le C_1(1+\lambda)
            \quad\text{if }\Pi_\mu A_p\Pi_\lambda\ne0.             \tag{SC3}
\]
The overlap version of (SC2) does not bound the ranks of the individual blocks or require a Gram factorization. In fact bounded overlap suffices for the spanning hypothesis of SC, given full gradient rank at a point.

## 2. Approximating on one regular patch

Use a fixed finite tuple \(F\) of gradient expressions on the analytic cover \(X\) from AQ. We require a value \(F(o)\) with fiber one regular orbit of the finite isometry group \(G\), on which all reached functions are invariant. Such a tuple exists by [AT §2](../dcet21/lead_lifts.md). Include in \(F\) some \(d\) entries \(u\) furnishing analytic coordinates there. All lifts use probability volume. Fix small disjoint translated neighborhoods of \(o\) covering the fiber, with the \(u\) coordinates translated from the first one. By compactness, sufficiently small sublevel sets of \(|F-F(o)|\) are contained in this union.

Take a real reached eigenfunction \(f\) with \(\|f\|_2=1\) and energy \(\le R^2\). On a fixed complex coordinate polydisk about \(u(o)\) it has a holomorphic extension with supremum \(\le \exp(CR)\) for \(R\ge1\). Also on each fixed smaller real ball centered at the origin of these coordinates its maximum is at least \(\exp(-C' R)\), with \(C'\) depending on the ball. Use the [real doubling estimate of Donnelly and Fefferman](https://sites.math.washington.edu/~blwilson/Nodal/Donnelly-Fefferman1988_Article_NodalSetsOfEigenfunctionsOnRei.pdf#page=14) and their [analytic continuation estimate](https://sites.math.washington.edu/~blwilson/Nodal/Donnelly-Fefferman1988_Article_NodalSetsOfEigenfunctionsOnRei.pdf#page=20). The global real supremum is bounded by a polynomial in \(R\) by elliptic regularity. The lower bound follows by chaining finitely many overlapping fixed real balls from a global maximum. Cauchy's derivative estimate on the real ball turns the stated maximum bound into an integral estimate on a slightly larger ball. The value persists up to a factor two on a ball of radius at least \(e^{-C''R}\), after adjusting constants. Thus \(\int_U f^2\ge e^{-C_U R}\) for every fixed open neighborhood \(U\) of \(o\). Constants are uniform on the entire normalized eigensphere.

Choose an analytic weight \(b=1-c|F-F(o)|^2\), with \(1/2\le b\le1\) and \(c>0\) fixed. On an open union \(D\) of sufficiently small neighborhoods of the fiber, the Taylor polynomial \(p_m(u)\) of degree \(m\) of \(f\) at \(o\) satisfies
\[
     \sup_D|f-p_m|\le e^{A R-\gamma m},\qquad
     \sup_X|p_m|\le e^{A R+B m}
\]
for constants \(A,B,\gamma>0\). Restrict the real coordinates to a strictly smaller fraction of the common polydisk and sum the coefficient bounds. Invariance of \(f\) and \(u\) makes the same polynomial work on every translate. The global estimate uses only boundedness of \(u\).

Outside \(D\), \(b\le e^{-\sigma}\) for some fixed \(\sigma>0\). Take an integer \(L_0\) with \(L_0\sigma>B+\gamma\). Then choose an open neighborhood \(U\subset D\) with \(b^{L_0}\ge e^{-\gamma/2}\) on \(U\). This order of choices matters, since \(C_U\) can be large. We get
\[
   \int_X f b^{L_0m}p_m
       \ \ge\ e^{-C_U R-\gamma m/2}-2 e^{A R-\gamma m},
\]
using \(\|f\|_1\le1\) for the two errors and keeping the nonnegative main term on \(D\). The result is strictly positive for \(m=\lceil C_0 R\rceil\) with fixed sufficiently large \(C_0\).

The polynomial \(b^{L_0m}p_m\) belongs to \(W_{C_2m}\) for fixed integral \(C_2\). Every fixed gradient expression is an operator combination of letters and \(L\) by \(-[[L,M_g],M_h]/2=M_{\Gamma(g,h)}\), and each letter increases half depth by at most one. Powers of \(L\) cost no letters on the finite spectral words in use. Thus no nonzero eigenfunction of frequency at most \(R\) can be orthogonal to that half space. Since \(W_k\) splits by energy and real and imaginary parts may be taken separately, this proves (SC1).

## 3. The opposite direction at bounded overlap

Let \(F_B=\operatorname{ran} B^*\) for a nonzero block \(B\). These spaces span each original energy by unique continuation and joint injectivity. Any \(v\in F_B\) has a uniformly bounded number of outputs under any letter, by bounded overlap. Each individual projected output under a prescribed letter lies in one \(F_{B'^*}\). Thus each fixed differential word has a bounded number of outputs on such vectors, and SV applies. Starting with the one-dimensional constant space, every individual nonzero projected product vector after the first multiplication belongs to one of these spaces. At the next projection the finite choices of output energies may depend on the path, but their number is bounded by a fixed integer. Ordinary scalar polynomial interpolation in \(L\) therefore realizes the desired next operation on this specific vector using a bounded number of differential letters. By induction the whole \(W_k\) belongs to the span of differential words of length \(O(1+k)\) on \(1\).

Now use [V §4](../dcet21/lead_valence.md) and [QV §6](uv_ore.md). On a fixed regular chart such words are in a finite algebraic function field with numerator and denominator degrees \(O(1+k)\) in a fixed representation. The line restriction of the norm polynomial of \(f-b\) for \(f\in W_k\) implies a bound \(O(1+k)\) on preimages of almost every scalar \(b\), uniformly over lines through the regular chart center. Jensen's formula in QV gives complex maximum growth at most \(\exp(C(1+k))\) between fixed concentric polydisks. On some successive pair among \(k+1\) equal radial subdivisions the maximum grows by at most a constant. Cauchy's estimate and the eigen-equation there give \(\lambda\le C(1+k)^2\) for each eigenvector in \(W_k\). This application of QV uses only the bounded cost of individual words established above. In particular it does not need a whole-level valence bound. This proves (SC2).

By the Weyl bound and the lower count on the regular quotient in [AQ §5](../dcet21/lead_analytic.md), the two inclusions imply the asserted sharp size. To compare adjacent energies, start with \(H_\lambda\subseteq W_{\lceil C(1+\sqrt\lambda)\rceil}\), apply one observed multiplication and project to \(H_\mu\). A nonzero result belongs to the next half space. Its upper spectral bound gives \(1+\mu\le C_1(1+\lambda)\). Reverse the operation using adjunction to obtain the other half of (SC3). \(\square\)

## 4. Consequences for sites and jumps

At any fixed positive minimum time, the preceding bounds and [DZ](depth_size.md) give an exact order \(N^d\) for the least finite site count through \(N\) observations, and \(N^{d/n}\) for the least diameter in units of spacing in \(n\) coordinates. For a common infinite subset of a compact positive interval [DF](depth_lower.md) gives a necessary jump of order at least \(N^{d/n-1}\) for \(n<d\) and at least \((1+\log N)^{1/d}\) when \(n=d\). No group action is needed for these bounds. They involve comparisons chosen anew at each depth. SC does not provide the same uniform count on balls of bounded radius about arbitrarily high starting frequencies.
