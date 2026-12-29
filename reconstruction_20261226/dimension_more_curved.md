# A curved four-dimensional locality classification

This extends the [uniform orbit criterion](dimension_more_local.md) beyond character bands. In the example below a jump all the way to the antipode is forced at certain times by the **complete** spectral cutoff. Dropping that single requirement permits a smaller jump radius for the same measured moments and the same action on the observed functions.

## 1. A finite orbit test

Let \(V\) be a complete real heat band at threshold \(\beta>0\) on a closed Riemannian manifold. Set \(K=e^{-\tau\Delta}\). Let \(F_j\) be the span of ordinary products of at most \(j\) members of \(V\), including 1, and suppose \(KF_j\subseteq F_j\) for \(1\le j\le q\). Take \(l=2q\) or \(2q+1\), with \(q\ge2\). Suppose the observed evaluations recover a finite set \(D\) of distinct samples of the continuum band with uniform law. This assumption is checked intrinsically in the example below. Hidden repetitions with arbitrary positive conditional weights are allowed. Suppose also that a finite group of continuum isometries acts transitively on \(D\), preserving the permitted relation on pairs of samples.

For each permitted orbit \(O\) of **unordered** pairs, including any permitted loops, let \(Q_O\) be the matrix that averages uniformly over that relation in each row. It is symmetric since every row degree on an orbit is the same. Write \(J\) for evaluation on \(D\) and use the uniform inner product there.

**Proposition X18.** A reversible finite model in this class exists matching the full spectral cutoff and all stationary words through \(l\) insertions at arbitrary integer waits if and only if uniform integration on \(D\) is exact on \(F_l\) and there exist nonnegative \(p_O\) of sum one with
\[
      Q=\sum_O p_O Q_O,\qquad
      QJf=JKf\ (f\in F_q),\qquad
      Q|_{(JV)^\perp}<\beta I .
\]
For a positive semidefinite realization additionally impose \(Q\ge0\). These are finite linear matrix inequalities, with a common strict slack in the last upper bound. If the \(Q_O\) commute the spectral inequalities reduce to ordinary linear inequalities in their common eigenbasis.

**Proof.** In any realization let \(J_X\) be evaluation lifted to all microscopic sites. Exact static data imply the integration condition and make \(J_X\) an isometry on \(F_q\). The correlations with groups of at most \(q\) factors at gaps 1 and 2 give
\[
      \|P J_X f\|^2=\|Kf\|^2,\qquad
      \langle P J_X f,J_X Kf\rangle=\|Kf\|^2 .
\]
The second identity uses \(Kf\in F_q\). Hence \(PJ_Xf=J_XKf\). Compress to functions of the observed sample by averaging each fiber conditionally. This symmetric stochastic matrix has the prescribed action and the strict spectral upper bound on the complement by the Rayleigh principle. Averaging its conjugates by the group preserves these properties since isometries commute with heat and preserve the band and product spaces. The resulting invariant symmetric matrix has exactly the stated orbit form. Positivity of the operator, if required, passes through both steps.

Conversely use \(Q\) itself on \(D\). The invariances through \(q\) transport each half word with at most \(q\) factors. Integrating a pair of halves with a possible middle factor uses only \(F_l\). The spectral inequality ensures completeness. \(\square\)

## 2. A complete classification on two round spheres

Use the product \(S_R^2\times S_R^2\) with normalized volume. Write \(x,y\) for the unit triples of coordinate functions. The first eigenspace is their six-dimensional span, of energy \(2/R^2\). Set \(m=e^{-2\tau/R^2}\in(0,1)\), retaining the whole band of multipliers at least \(m\), of dimension seven including the constant. Require stationary words through **five** insertions at arbitrary integer waits. The second spherical degree has energy \(6/R^2\), hence multiplier \(m^3\), and mixed coordinates \(x_i y_j\) have multiplier \(m^2\). These facts also follow from the ordinary spherical harmonic eigenvalues \(j(j+1)/R^2\) obtained by separating the Euclidean Laplacian in polar coordinates.

The two triples are determined by the observations up to rotation or reflection within each and interchange of the factors. To see this, use first-space coordinates normalized to covariance \(I/3\). Test which symmetric quadratic forms are constant by their variance, known from the second and fourth tensors. On the product of unit spheres a constant form has zero off-diagonal block by replacing \(x\) with \(-x\). Each diagonal block must be scalar by evaluation on all unit vectors. A nonscalar such matrix therefore recovers the two three-dimensional eigenspaces of the matrix. Their normalized evaluation triples have length one identically, by the same variance test on the finite side.

Consider the class in which the recovered evaluation tuples have uniform joint law on a product of two regular icosahedra. This is a property of the recovered coordinates, imposing no initial identification of individual sites. The 144 distinct evaluations may have hidden repetitions. Measure the radius of a jump by the larger of its angular changes in the two factors. Multiply by \(R\) for the corresponding one-factor geodesic length.

Write
\[
  s=1/\sqrt5,\qquad
  m_-=\frac{\sqrt{9/5}-1}{2},\qquad
  m_+=\frac{\sqrt{3+6/\sqrt5}-1}{2}.
\]
Equivalently \(5m_-^2+5m_-=1\) and \(m_+^2+m_+=(1+3/\sqrt5)/2\).

**Theorem X19.** The precise minimum angular jump radius for this class is

| Range | Minimum maximum coordinate angle |
|---|---:|
| \(m_+<m<1\) | No model |
| \(m=m_+\) | \(\arccos s\) |
| \(m_-<m<m_+\) | \(\arccos(-s)\) |
| \(0<m\le m_-\) | \(\pi\) |

All feasible minima are attained with a positive semidefinite reversible stochastic matrix on the 144 distinct sites. The lower bounds allow arbitrary reversible transitions with hidden sites and correlated factors. At \(m=m_-\) the strict distinction between including the entire cutoff and matching only a designated invariant band is necessary.

### The finite geometry and the hidden three dimensions

The unit vertices \(D_0\) of the icosahedron are the cyclic coordinate permutations of \((0,\pm1,\pm\varphi)/\sqrt{1+\varphi^2}\), \(\varphi=(1+\sqrt5)/2\). Each vertex has five others at inner product \(s\), five at \(-s\) and one at \(-1\), by substitution using \(\varphi^2=\varphi+1\). The uniform moments through degree five agree with the unit sphere. Independent sign changes kill every odd coordinate power. The second moments are \(1/3\). The pure and mixed even fourth moments are respectively
\[
        \frac{1+\varphi^4}{3(1+\varphi^2)^2}=\frac15,
          \qquad\frac{\varphi^2}{3(1+\varphi^2)^2}=\frac1{15},
\]
the sphere values by integrating the uniform height coordinate and using the unit norm identity. Thus \(D_0^2\) is exact through five coordinate factors.

On a single \(D_0\) write \(A\) for averaging over the five vertices at inner product \(s\) and \(J\) for the antipodal permutation. The following table gives the full orthogonal decomposition.

| Space | Dimension | \(A\) | \(J\) |
|---|---:|---:|---:|
| constants | 1 | 1 | 1 |
| coordinates | 3 | \(s\) | \(-1\) |
| even mean-zero functions | 5 | \(-1/5\) | 1 |
| odd functions perpendicular to the coordinates | 3 | \(-s\) | \(-1\) |

Indeed for a vertex \(p\), \(\sum_{v\in D_0}(p\cdot v)v=4p\). Pairing antipodes gives the coordinate eigenvalue \(s\). For an even mean-zero function \(f\), its values sum to zero over the six antipodal pairs, giving \(Af(p)=-f(p)/5\). For an odd function orthogonal to the coordinates, \(\sum_v(p\cdot v)f(v)=0\), giving \(Af(p)=-f(p)/(5s)=-s f(p)\). The five independent traceless quadratics exhaust the even mean-zero part by degree-four cubature.

### Necessity without a symmetry assumption on the walk

In a stationary step in one factor let \(p_0,p_1,p_2,p_3\) be the unconditional probabilities of inner products \(1,s,-s,-1\) respectively. The first moment of this inner product is \(m\). Its second moment is \((1+2m^3)/3\), since the traceless quadratics have multiplier \(m^3\) by the four-factor observations. For instance decompose \(x_i x_j\) into \(\delta_{ij}/3\) and its traceless part, and sum their delayed autocorrelations. Thus
\[
  a=p_0+p_3=\frac{1+5m^3}{6},\qquad b=p_1+p_2=\frac{5(1-m^3)}6,
       \qquad z=p_0-p_3,\qquad p_1-p_2=(m-z)/s .
 \tag{1}
\]
The **average Rayleigh quotient** on the last three-dimensional space in the table, pulled back from this factor, equals
\[
                       2z-m.
 \tag{2}
\]
Indeed the kernel of the projection onto the odd functions for the uniform probability is \(6(\mathbf 1_{v=p}-\mathbf 1_{v=-p})\). Subtract the coordinate projection kernel \(3p\cdot v\), take its expectation over a stationary pair and divide by the remaining dimension three. The three functions are orthogonal to the entire retained band by the uniform joint law. Hence completeness forces \(2z-m<m\), or \(z<m\). This proof did not suppose that these functions are eigenfunctions of the given chain.

Positivity of all probabilities gives \(z\le a\) and \(m-z\le sb\). Consequently \(m-a\le sb\), equivalent after canceling \(1-m>0\) to \(m\le m_+\). If only staying and nearest neighbors are allowed there must be equality \(m-a=sb\), so \(m=m_+\). With antipodes prohibited, one must have \(z=a\), so the strict spectral condition requires \(a<m\), equivalent to \(m>m_-\). This proves all lower bounds, including the equality convention at \(m_-\).

### Explicit realizations

For \(m_-<m\le m_+\) use \(z=a\). The four probabilities in (1) are nonnegative, with \(p_2=0\) exactly at \(m_+\). For \(0<m\le m_-\) use \(z=m/2\). Here \(a\ge m\), and \(m/2\le sb\) follows directly from \(m_-<1/5\). Thus again all probabilities are nonnegative. Put
\[
                      T=p_0 I+p_1 A+p_2 JA+p_3 J .
\]
The multipliers in table order are \(1,m,m^3,2z-m\). For \(z=m/2\) the last one is zero. For \(z=a\) it is below \(m\) and positive, since \(2a-m=(1+5m^3-3m)/3\) has minimum \((1-2/\sqrt5)/3>0\) on \([0,1]\). The product transition \(T\otimes T\) is therefore positive semidefinite and has precisely the seven required eigenvectors through the threshold. It agrees with heat on every product of at most two band functions. Splitting the words into two halves, with a possible central factor, and applying degree-five cubature proves exactness through five insertions at arbitrary integer waits. This completes X19. \(\square\)

If completeness is dropped, \(z=a\) works even for \(0<m\le m_-\). In that range \(m-a\le0\) and \(|m-a|\le sb\), since \(|5m^2+5m-1|\le1\) and \(1\le\sqrt5(1+m+m^2)\). The designated seven-dimensional band, its dynamics and all the stated tensors still match. The extra three-dimensional mode now has multiplier at or above the declared cutoff.

This example has fixed recovered nearest separation \(R\arccos(1/\sqrt5)>0\). For any requested \(a>0\) one can choose \(R=a/\arccos(1/\sqrt5)\). Its wavelength-to-spacing ratio is fixed, so it serves as a curved illustration of a cutoff-sensitive locality law. The wide separation constructions are in [X7](dimension_time.md).

The [companion check](dimension_more_curved_checks.py) verifies the threshold factorizations symbolically, then constructs the vertices numerically, checks the shell counts and monomials through degree five, and diagonalizes the actual 144-site matrices at \(m=0.1,m_-,0.5,m_+\). At \(m_-\) the admissible antipodal rule gives seven retained modes. Keeping only the two closer shells gives thirteen, including the six additional modes from the two copies of the last table row. The cutoff contradiction at \(m=0.8>m_+\) is checked through its violated inequality. The analytic proof covers the full intervals.
