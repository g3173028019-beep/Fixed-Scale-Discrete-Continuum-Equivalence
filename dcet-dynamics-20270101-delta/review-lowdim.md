# Independent review of the four-dimensional classification

The list, the test by \((R,\nabla R)\), the necessity of derivative information, and the alternate isotropy criterion in [L4](lowdim.md) pass the following checks. Sections 3–5 below replace the maximal free-abelian rank case by a direct Fourier argument valid in every dimension. This proof uses local homogeneity, a finite spectral algebra and trigonometric restrictions. It avoids the global Lagrangian and no-conjugate-points results otherwise invoked for that case.

## 1. Homogeneity, fibers and twists

The finite placement implications use the rank-four variant of [SR](sumrank.md), including its geodesic conclusion for the gradient algebra. They need virtual abelianity from [AT §§2–4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_lifts.md), rather than a claim that a local metric must admit a transitive global group on the compact quotient. For a separating tuple the direct limiting-torus argument of [SF §5](review-sumrank.md) gives another route to virtual abelianity. One-point rank alone is weaker than separation, so that alternative does not cover all of L4.

**The harmonic coordinates.** In the proof that bounded harmonic functions are constant, translate the near-maximizers into a compact fundamental set and precompose the functions by the inverse translations. The difference in these new coordinates is still taken with the same deck element because the deck subgroup is abelian. Compact convergence of bounded harmonic functions and the strong maximum principle give a constant difference for the limit. Iterating the deck element forces that constant to vanish, and applying the argument to the negative function handles the infimum. Every fixed deck displacement function is periodic and bounded. This proves that bounded-gradient harmonic functions transform by additive constants under deck translations. Subtracting the corresponding linear combination of the period functions gives a harmonic function on the compact space. The full period lattice also ensures uniqueness and continuity of the resulting affine representation of the isometry group.

The affine representation is proper by evaluation at a single point and properness of the action upstairs. The image of the connected isometry group acts transitively on the image of the coordinate map. To verify the surjectivity argument in L4 §2, the closed subgroup of translations has vector-space identity component. For every connected linear part \(A\), commutators with the deck translations put \((A-I)v\) in that component, since \(A\) can be joined to the identity there. For their span \(W\), orthogonality and spanning by lattice vectors imply that all those linear parts fix \(W^\perp\) pointwise. The orbit in \(W^\perp\) is then an affine subspace: the translation image of the connected Lie group under this homomorphism is a vector subspace. Invariance of the orbit under the full lattice forces that subspace to be the whole complement. With the \(W\) translations this proves surjectivity. Global trivialization by radial horizontal lifts is justified by compact preimages of bounded base sets and smooth dependence. The fiber is compact, connected and simply connected, which excludes \(b=3\). Its pointwise stabilizer in the kernel acts trivially on horizontal tangent spaces by the submersion differential. Thus the kernel acts effectively on the fiber.

**Compact classification.** The semisimple reduction by the commutator is valid because the latter's orbits are connected and the abelian homogeneous quotient is a torus. Simple connectivity kills that quotient. A semisimple compact Lie algebra of dimension four or five is impossible by the stated three-form calculation: in dimension five the brackets from \(\alpha e^{345}+\beta e^{125}\) give a Jacobi term of magnitude \(|\alpha\beta|\) on \(e_1,e_2,e_3\), and if one coefficient vanishes there is a nonzero center. The list of subalgebras of the rotational algebra in dimension four follows by projecting to its two simple factors, treating the graph case by inner automorphisms of \(\mathfrak{su}(2)\).

In the torus-isotropy case in dimension four, the two planes have linearly independent real infinitesimal characters. The same-plane brackets are the two corresponding dual vectors for the invariant isotropy inner product, up to nonzero factors. Equivariance kills mixed brackets, and Jacobi with two vectors of one plane and one of the other forces each isotropy vector to act only on its own plane. The product decomposition and independent round scales follow. The diagonal simple isotropy leaves a line fixed. The adjoint of a fixed vector preserves the complement of the isotropy by skew symmetry and commutes there with the isotropy action. On a trivial line plus the standard three-dimensional module the only such skew endomorphism is zero, giving the forbidden center.

For one quaternionic isotropy factor the brackets obtained by pairing with the invariant inner product are proportional to \(i,k,-j\) on \((1,i),(i,j),(j,1)\), respectively. Their cyclic actions on the third arguments all give \(k\), so Jacobi fails. With the extra right \(i\)-action the only added term in that Jacobi triple is \((j)i=-k\). Its coefficient is therefore three times the common left coefficient. The two summands determine the entire bracket because \(-I\) kills the tangent part of \([V,V]\), and invariance determines the isotropy part. Rescaling \(V\) matches the standard projective model. Full isotropy gives ordinary positive constant curvature. The passage to simply connected models uses the connected stabilizer in the simply connected transitive group, as required. This verifies the three compact four-dimensional possibilities, not just their underlying diffeomorphism types.

**Base ranks one and two.** In the plane case the fiber is a round two-sphere and the connected effective transitive kernel on it is \(SO(3)\). Averaging the lifted translations over the compact kernel leaves their images unchanged, and their bracket is both in the kernel and central in its Lie algebra, hence zero. The independent fiber isotropy forbids a mixed metric term. In rank one there is only a single averaged translation to lift. The transitive \(SU(2)\) on the fiber can indeed be chosen normal in the connected kernel. In the round case the two simple factors of the connected rotational group are preserved individually by connected conjugation. In the other case the effective semisimple subgroup has dimension three and acts freely and transitively by simple connectivity. No commutation of the entire transitive group with the deck generator is asserted. Only the averaged translation needs it.

For (L4.3), a detail on taking the finite-dimensional span is useful. The initial \(t\)-translation span need not be invariant under the Laplacian. For purposes of *dimension counting*, embed it in the finite sum of ambient eigenspaces containing the lifted expressions. That larger space admits simultaneous diagonalization of the Laplacian and the commuting unitary translations. For each fixed translation frequency, the original coefficient \(\phi(g)\) therefore lies in a finite sum of eigenspaces of the corresponding elliptic operator on \(SU(2)\), which is invariant under left translations. The actual enlarged observation span is generated by isometric translates of the original expressions. No claim about trigonometricity after an arbitrary spectral projection is needed.

On this span the equivariant immersion has constant positive Gram determinant in an adjoint-invariant frame, so (L4.5) follows by taking the adjugate. At \(k=0\) put \(u=a_2-a_1,\ v=a_3-a_2\) for the ordered principal values of \(A\). For the indicated orbit,
\[
 p_1=\sqrt{v/(u+v)}\,\operatorname{sech}(2\sqrt{uv}\,s),\quad
 p_2=-\tanh(2\sqrt{uv}\,s),\quad
 p_3=\sqrt{u/(u+v)}\,\operatorname{sech}(2\sqrt{uv}\,s).
\]
These solve the Euler equation and yield the nonconstant squared speed with limit \(a_2^2\). Thus \(A\) repeats a principal value. In the axial case both quaternion exponentials have constant generators. A nonzero translation-frequency component of the immersed tuple then recovers \(e^{i\lambda t(s)}\) by applying the inverse group representation and a fixed nonzero coordinate functional. A trigonometric sum of unit modulus has one term, so the component of \(C\) perpendicular to the axis must vanish by varying the transverse initial momentum with nonzero axial part. When \(A\) is scalar, choose the axis along \(C\), or any axis if \(C=0\). The shear in L4 §4 removes the mixed block by the Schur complement \(A-CC^\top/B\); rotation in the shear preserves the original block and \(C\). Positivity gives the required positive Berger metric.

For the compact quotient of a product the projection to the Euclidean isometry group is discrete by compactness of the other isometry group. Passing to a lattice, then centralizing the finite kernel and taking common powers, gives commuting lifts. A further finite-index subgroup has compact parts in a torus, including potentially irrational elements. With fixed angle representatives the twisted phases (L4.6) give complete Fourier systems because the ordinary Fourier basis on a fundamental parallelotope is merely multiplied by a fixed phase per compact type. In a product the signed weights add, so lattice labels add *exactly*, with no carry depending on the size of the labels. The spherical degree bounds, right and left weight bounds and realification in §5 are consistent with four integer coordinates. No descent of the individual compact factors through an irrational twist is required.


## 2. Curvature review and a smaller third-jet test

For a Killing field \(Y\) with value \(x\), \(S_x(V)=\nabla_VY\) is skew. The Lie derivative of a fully covariant tensor is its covariant derivative along \(Y\) plus insertion of \(S_x\) in each covariant slot. Thus (L4.7) holds with the sign stated, including in the derivative slots. If the infinitesimal stabilizer of the model's curvature stabilizes all higher derivatives, equality of \(R,\nabla R\) forces equality of every curvature derivative by induction. Symmetric models satisfy this immediately. In the nonround Berger product the curvature nullity is exactly the line direction, and the two different Ricci eigenvalues on its orthogonal three-plane distinguish the axial line. The connected curvature stabilizer is the actual rotation group of the horizontal plane. This remains true when the horizontal Ricci eigenvalue or sectional curvature is zero. Analyticity in homogeneous coordinates and the Jacobi equation identify a normal neighborhood, and continuation on the complete simply connected homogeneous spaces yields the global isometry, as in L4 §6.

In fact one can replace the full tensor \(\nabla R\) by its **squared norm**. Use the standard norm of the fully covariant four-slot curvature tensor, so the corresponding curvature operator on two-forms has squared norm \(\|R\|^2/4\).

**Theorem L4S.** Under the local homogeneity hypotheses of L4, equality of the orthogonal type of \(R\) and the scalar \(\|\nabla R\|^2\) with one of the listed models is necessary and sufficient. More explicitly, for a curvature tensor of a nonround Berger product write \(k>0\) for the common sectional curvature of the two axial planes and \(l\ne k\) for that of the remaining plane in the three-dimensional factor. Then
\[
                \|\nabla R\|^2\ \ge\ 16k(k-l)^2,               \tag{LS1}
\]
with equality exactly for the corresponding Berger product on the universal cover. The Berger parameters must be positive: in the normalization of (L4.8) they are \(c=2\sqrt k,\ a=b=(l+3k)/c\). For the symmetric candidates the derivative norm must simply be zero.

**Proof.** Work with the nonround curvature type. Local homogeneity makes the pointwise type constant, so near each point we can choose a smooth local unit field \(T\) spanning curvature nullity, a smooth axial unit \(U\perp T\), and the horizontal two-plane \(H=(T,U)^\perp\). On \(T^\perp\) the Ricci tensor has eigenvalues
\[
                     r=k+l,\quad r=k+l,\quad s=2k
\]
with \(s\ne r\). The nullity, rather than a possibly zero Ricci eigenvalue, singles out \(T\). Write \(C X=-\nabla_X T\) on \(T^\perp\).

The second Bianchi identity and curvature nullity give
\[
 (\nabla_T R)(X,Y,\cdot,\cdot)=
     R(CX,Y,\cdot,\cdot)+R(X,CY,\cdot,\cdot)
                       \qquad (X,Y\perp T).
 \tag{LS2}
\]
Indeed differentiate the other two curvature terms with a \(T\)-argument in the cyclic identity. Inserting \(T\) also in the third slot shows \(\nabla_T T\) belongs to the nullity, hence is zero. Along \(T\), curvature nullity and the geodesic equation give \(\nabla_T C=C^2\), by expanding \(R(T,X)T=0\). The functions \(\operatorname{tr}(C^j)\) are locally constant, since local isometries preserve them up to a possible sign from \(T\), and a continuous function with only two possible values is locally constant. Thus
\[
                         \operatorname{tr} C^j=0\quad(j\ge2).
\]
In particular \(C\) is nilpotent, for instance by applying the ordinary power-sum identities to \(C^2\), and \(\operatorname{tr} C=0\).

Identify two-forms on the oriented three-plane \(T^\perp\) with that three-plane by the Hodge star. The curvature operator there becomes \(A=\operatorname{diag}(k,k,l)\) in an adapted frame. In a parallel frame along \(T\), (LS2) gives
\[
                 A'=A\big((\operatorname{tr}C)I-C^\top\big)
                    =-A C^\top.
\]
This is the infinitesimal action of \(C\) on bivectors, obtained by differentiating \(\det(I+tC)(I+tC)^{-\top}\). The derivative of \(A=kI+(l-k)U\otimes U\) has zero diagonal blocks in the splitting \(H\oplus\mathbb R U\). Thus \(C|_{H\to H}=0\), and the vanishing trace also gives \(C|_{U\to U}=0\), even if \(l=0\). Write
\[
                  C=\begin{pmatrix}0&v\\ w^\top&0\end{pmatrix}.
\]
Symmetry of \(A'\) implies \(k w=l v\), and \(\operatorname{tr}(C^2)=2v\cdot w=0\). Consequently \(w=0\), and \(C=0\) unless \(l=0\). In all cases \(C^\top U=0\), so \(\nabla_X U\) has values in \(H\) for **all** \(X\).

Use the contracted Bianchi identity on
\[
              \operatorname{Ric}=r\,g+(s-r)U^\flat\otimes U^\flat
                                     -r\,T^\flat\otimes T^\flat .
\]
The scalar curvature is constant, \(\operatorname{div}T=0\) and \(T\) is geodesic. Since \(s\ne r\), the \(U\)-term therefore gives \(\operatorname{div}U=0,\ \nabla_U U=0\). With \(D X=\nabla_X U\), tracing the geodesic Riccati equation gives
\[
        0=U(\operatorname{div}U)=-\operatorname{tr}(D^2)-s .
\]
Thus \(\|D\|^2\ge s\), with equality precisely when \(D\) is skew, by \(\|D+D^\top\|^2=2\|D\|^2+2\operatorname{tr}D^2\).

In the covariant derivative of \(R\), retain only the terms with all four curvature arguments in \(T^\perp\), leaving the derivative argument unrestricted. Equivalently these are the induced covariant derivative of \(A\), since any inserted \(T\)-component kills \(R\). The metric connection of the three-plane preserves its Hodge star. Hence the retained squared norm is \(4\cdot 2(k-l)^2\|D\|^2\). This proves (LS1). Equality forces every term with a nullity argument to vanish. Differentiating \(R(T,\cdot,\cdot,\cdot)=0\) then shows \(\nabla_XT=0\) for every \(X\), including the case \(l=0\). Equality also makes \(D\) skew, with image in \(H\), so it kills \(U,T\) and rotates \(H\) infinitesimally at speed \(\sqrt{s/2}=\sqrt k\), up to sign. The nonround Berger model has exactly these data from \(\nabla_{E_1}E_3=-c E_2/2,\ \nabla_{E_2}E_3=c E_1/2\). Choosing the planar orientation matches \(D\) and hence \(\nabla R\). The original curvature criterion finishes the proof. \(\square\)

The derivative information cannot be dropped. In the two examples in L4 the three-dimensional Ricci triples are both \((0,0,4)\), so \(k=2,l=-2\). The squared Ricci-derivative norms given there are \(160\) and \(128\). On each three-dimensional product factor the scalar curvature is constant and the three-dimensional contraction identity gives \(\|\nabla R\|^2=4\|\nabla\operatorname{Ric}\|^2\). Thus the values are \(640\) and \(512\), the latter exactly saturating (LS1). The first bracket triple is triaxial, while the second is Berger. These examples also show why even a repeated Ricci eigenvalue does not certify the universal-cover type.


## 3. Direct maximal-rank flatness in all dimensions

**Theorem LF.** Let \(X\) be a simply connected complete homogeneous Riemannian \(d\)-manifold with a cocompact deck group \(\Gamma\simeq\mathbb Z^d\). Suppose finitely many smooth real functions \(f_1,\ldots,f_d\) on \(X/\Gamma\) have independent differentials somewhere. Assume:

1. The \(f_i\) and \(f_i f_j\) are finite spectral sums for its Laplacian.
2. Every \(f_i\) restricts to a trigonometric sum on each complete affinely parametrized geodesic.

Then \(X\) is flat. No bound common to the geodesic frequency counts and no full-rank condition outside one patch is needed.

Indeed for L4 these assumptions follow by lifting the indicated gradient expressions and their products. The use of a finite cover only transfers the functions and their properties, without transferring the hidden realization.

By the harmonic-coordinate reduction in L4 §2, \(X=\mathbb R^d\) in global harmonic coordinates, with a periodic metric and deck lattice \(\Gamma\). Some auxiliary Euclidean structure makes the entire isometry group act by affine Euclidean motions. Use the connected transitive component. Let \(E\) be the span of the Fourier frequencies of the metric entries other than zero, identified with vectors as in L4 §7. Let \(D=E^\perp\), and use coordinates \(y\in D,\ x\in E\). Both the metric and the cometric are invariant under every \(D\)-translation. Each connected linear part fixes \(E\) pointwise: the metric Fourier support is discrete and preserved by the linear parts, by uniqueness of the absolutely convergent series. The projection of \(\Gamma\) to \(E\) is a lattice \(L\), since \(E\) is spanned by dual lattice vectors, and \(\Gamma\cap D\) is a lattice of \(D\).

Write the cometric in these coordinates as
\[
                         \begin{pmatrix}
                            A(x)&C(x)\\ C(x)^\top&B
                         \end{pmatrix}.                           \tag{LF1}
\]
The \(E\)-block \(B\) is constant, and the Riemannian volume is constant in these coordinates by Euclidean orthogonality of the transitive action. In fact \(A,C\) are **finite** trigonometric polynomials on \(E/L\). For every translation in \(E\), transitivity supplies an isometry with that translation part and a fixed orthogonal rotation in \(D\). Hence every translate of each matrix entry is a linear combination of the finitely many entries. The finite-dimensional translation-invariant span consists of torus characters, by simultaneous unitary diagonalization. If \(E=0\) the proof is already complete. If \(D=0\) every connected linear part is the identity and translation invariance gives the same conclusion.

The harmonicity of the \(y\)-coordinates, with constant volume, yields
\[
                            C_\lambda\lambda=0
                  \quad(0\ne\lambda\in L^*),                   \tag{LF2}
\]
where the frequency convention is \(e^{i\lambda\cdot x}\), with \(2\pi\) included in the dual lattice.

## 4. The off-diagonal block is constant

The \(D\)-translations act through a compact torus on \(X/\Gamma\) and preserve each eigenspace. Each \(f_i\) therefore decomposes into finitely many functions
\[
                     f_p(y,x)=e^{ip\cdot y}\psi_p(x).
\]
The symbol \(p\) indexes a frequency in \((\Gamma\cap D)^*\); the original function index is suppressed. Each component is a finite linear combination of translates of the original function, by finite dimensionality. It still has trigonometric restrictions to every geodesic. Choose \(\eta\in E\) such that \((p,\eta)\) is a dual lattice vector of \(\Gamma\), possible since \(\Gamma\cap D\) is primitive in \(\Gamma\). Write \(\psi_p=e^{i\eta\cdot x}\psi\) with periodic \(\psi\) on \(E/L\). The occurring nonzero \(p\)'s span \(D^*\), since otherwise the original differentials vanish in a common nonzero direction of \(D\).

For geodesics with momentum zero in \(D\) and initial covector \(k\) in \(E\), Hamilton's equations reduce exactly to
\[
          \dot x=B k,\qquad \dot y=C(x)k,\qquad \dot k=0.
\]
The \(A\)-block does not enter. Choose \(k\) such that the flow \(x\mapsto x+tBk\) is dense in \(E/L\). This holds on the complement of countably many proper hyperplanes. Writing \(C_0\) for the average of \(C\), define the real vector trigonometric polynomial
\[
                H_k(x)=\sum_{\lambda\ne0}
                 \frac{C_\lambda k}{i\,\lambda\cdot Bk}
                                       e^{i\lambda\cdot x}.
\]
Then \(y(t)=y(0)+t C_0 k+H_k(x(t))-H_k(x(0))\). Removing a pure exponential and a constant from \(f_p\) along this geodesic shows
\[
                     \psi(x)\exp(i p\cdot H_k(x))                \tag{LF3}
\]
restricts to a trigonometric sum on a dense linear flow. It is therefore a trigonometric polynomial on the whole torus. To see this, take time means along that flow against each frequency \(e^{i\lambda\cdot Bk\,t}\). Uniform approximation by ordinary trigonometric polynomials shows these recover all Fourier coefficients up to initial phases. Distinct \(\lambda\)'s have distinct time frequencies, so only finitely many coefficients can be nonzero.

For two such \(k,k'\), the two Laurent polynomials in (LF3), with the same nonzero \(\psi\), differ by the factor \(\exp(i p\cdot(H_k-H_{k'}))\). This forces \(p\cdot(H_k-H_{k'})\) constant. Indeed otherwise restrict to an integral one-dimensional subtorus with a generic starting point so the phase polynomial remains nonconstant and the denominator is not identically zero. Such a direction can be chosen separating the finitely many phase frequencies, and a starting point with nonzero \(\psi\) suffices. The exponential of a nonconstant Laurent polynomial has an essential singularity at zero or infinity, contradicting equality to a rational function after analytic continuation from an open arc. Since the \(p\)'s span and each \(H_k\) has mean zero, \(H_k\) is independent of \(k\).

Comparing the individual coefficients for dense \(k\) gives
\[
                        C_\lambda=v_\lambda\lambda^\top B
                   \qquad(\lambda\ne0)
\]
for fixed complex vectors \(v_\lambda\). Equation (LF2) and positivity of \(B\) force all these vectors to vanish. Thus \(C\) is constant. In (LF3) the phase correction is now absent, so \(\psi\) itself has finite Fourier support. Each \(f_i\), and consequently each \(f_i f_j\), is an ordinary finite trigonometric polynomial in the harmonic coordinates.

## 5. Finite spectral products force the remaining block to be constant

Act on one fixed \(D\)-frequency \(p\). With the constant volume and constant \(C,B\), the nonnegative Laplacian reduces to
\[
                  P_p(\partial_x)+p^\top A(x)p ,
\]
where \(P_p\) is a constant-coefficient differential operator. The harmless torus twist \(\eta\) may be removed by shifting the derivatives. The \(D\)-components of each \(f_i\) and \(f_i f_j\) are finite spectral sums because the translations preserve eigenspaces.

For every \(p\) actually occurring in one of these functions, \(p^\top A(x)p\) must be constant. Otherwise choose a real linear functional on the frequency lattice space giving that real nonconstant potential a unique maximal frequency \(\lambda_*\) of strictly positive functional value, and giving the nonzero finite input a unique maximal frequency \(\nu_*\). At the \(n\)-th power of the Laplacian the unique highest term occurs at \(\nu_*+n\lambda_*\), with coefficient the input top coefficient times the \(n\)-th power of the potential top coefficient. The constant-coefficient differential part does not shift frequencies. This proves linear independence of all powers on the input, contradicting finite spectral support.

For each nonzero frequency \(\lambda\) of the matrix \(A\), the constant operator
\[
                Q_\lambda=\sum_{a,b}(A_\lambda)_{ab}
                                      \partial_{y_a}\partial_{y_b}
\]
therefore annihilates every \(f_i\) and \(f_i f_j\). The product rule gives
\[
            2(d_y f_i)^\top A_\lambda\,d_y f_j=0
                            \qquad\text{for all }i,j .
\]
At the full-rank point these restricted covectors span \(D^*\). Hence \(A_\lambda=0\). This avoids assuming that arbitrary products of independently translated individual frequency components have finite spectral support. Only products of the original functions were used. The cometric is constant, proving LF.

### Check of the alternate isotropy criterion

The independent criterion in L4 §7 does not assume finite placement in the reverse implication. In the maximal-rank case its origin stabilizer projected to rotations is normal in the connected linear image \(P\), because the kernel of the homomorphism recording \(E\)-translation realizes precisely those rotations after adjusting by \(D\)-translations. If the metric is nonconstant then \(\dim D\le3\) in dimension four. The positive-dimensional stabilizer has Lie algebra an ideal of \(\operatorname{Lie}P\), which is one-dimensional or \(\mathfrak{so}(3)\). Thus it is the whole Lie algebra, and connectedness gives \(P\)-invariance of the metric at the origin. Transitivity then forces constant coefficients. In rank one, the connected isotropy fixes the harmonic coordinate and acts as automorphisms of the normal simply transitive quaternion subgroup. It preserves \(A\) and \(C\) in (L4.3); a circle forces the axial form and the shear splitting. These checks also explain why the test uses isotropy upstairs rather than the group of globally descending rotations.
