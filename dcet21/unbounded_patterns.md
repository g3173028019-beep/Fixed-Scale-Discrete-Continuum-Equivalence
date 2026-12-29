# UP. A canonical finite-window test independent of multiplicity

## 1. The first two energy transitions

Use the real smooth reached space \(\mathcal H\), centered observed eigenletters \(f_1,\ldots,f_b\), \(M_p=M_{f_p}\), nonnegative Laplacian \(L\), and projections \(\Pi_\lambda\) as in [UB](unbounded.md). All statements use its two all-order high-rank regimes. Assume that the gradient algebra has differential rank \(d\) somewhere. Use just the following positive matrices on the individual reached \(H_\lambda\), with \(p,q\) ranging from 1 to \(b\):
\[
 \begin{split}
    Y_\lambda(\mu)&=\sum_p(\Pi_\mu M_p\Pi_\lambda)^*
                                       (\Pi_\mu M_p\Pi_\lambda),\\
    Y_\lambda(\mu,\nu)&=\sum_{p,q}
            (\Pi_\nu M_q\Pi_\mu M_p\Pi_\lambda)^*
            (\Pi_\nu M_q\Pi_\mu M_p\Pi_\lambda).
 \end{split}                                                      \tag{UP1}
\]
Let \(P_\lambda(\mu)\) be the orthogonal projection onto the range of \(Y_\lambda(\mu)\). Make the following assumption involving only the first transitions.
\[
    [P_\lambda(\omega),Y_\lambda(\mu)]
                =0
                       \qquad\text{for all }\lambda,\omega,\mu . \tag{UP2}
\]
In particular all the first-step support projections at one energy commute. The positive matrices themselves need not commute. Both (UP1) and (UP2) are intrinsic to the record. Changing the real orthonormal basis of observed letters does not change the sums.

At each \(\lambda\) split into the joint zero-one eigenspaces of all \(P_\lambda(\mu)\). Keep nonzero summands and denote them \(E_{\lambda,S}\), with \(S\) the set of \(\mu\)'s whose projection is one on this summand. This is a finite orthogonal splitting at each energy because that energy is finite dimensional, even when \(S\) itself is infinite. Define the two-transition count
\[
                         K=\sup_{\lambda,S}\Big(|S|+\#\{(\mu,\nu):Y_\lambda(\mu,\nu)|_{E_{\lambda,S}}\ne0\}\Big) .                  \tag{UP3}
\]
Its first term measures the simultaneous overlap of the ranges of the first-step positive matrices. The second counts the reachable sequences of two energy transitions from the entire joint summand. The supremum is over nonzero joint summands.

For the geometric version impose the following test on the **original letters**. At some point where the gradient algebra has full rank, every nonzero complex null vector \(v\in T_xM\otimes\mathbb C\) has at least one \(p\) for which infinitely many of the jets \(J_j(f_p)(x,v)\) in [UV](unbounded_symbol.md) are nonzero. For \(d=1\) this is vacuous. At a single point it is meaningful for a smooth metric since the jets are homogeneous polynomials in the velocity. The high-jet criterion can be tested using the finite variant in Section 4.

**Theorem UP.** Under (UP2) and this geometric hypothesis, **the complete answer uses only (UP3)**. In either all-order regime of UB,
\[
              n_*=\begin{cases}
                     d+1 & K<\infty,\\
                     \infty & K=\infty .
                    \end{cases}                                  \tag{UP4}
\]
The displayed condition does not bound multiplicities, and it never counts all nonzero entries of a whole energy block.

Without the geometric hypothesis, if \(\sup_{\lambda,S}\dim E_{\lambda,S}<\infty\), the same criterion \(K<\infty\) characterizes finiteness. In the finite case one then has the sharper bounds
\[
           \max(d+1,\lceil\delta\rceil)\le n_*
                       \le\lfloor\delta\rfloor+1\le 2d ,
\]
where \(\delta\) is the uniform projected-product exponent from [AM](../dcet2/audit_multiplicity.md) using the joint summands as blocks. The dimension is therefore exact for nonintegral \(\delta\) or for \(\delta=d\). Under either set of hypotheses, a finite list of rank \(r\) prescribed in advance is subject to the lower exclusions only when \(n<r\). The upper construction works on every compact positive interval with common commuting positive semidefinite steps.

## 2. Uniform overlap from the rows

Suppose a comparison is given. The reached evaluation rows \(h_x\) are uniformly spectrally finite and multiplication by any observed letter or application of any energy projection sends a row into the span of a uniformly bounded-radius neighborhood, by [C](../dcet2/lead_cost.md). Thus for \(v=\Pi_\lambda h_x\) the union of output energies of all \(M_p v\) has uniformly bounded cardinality. For such a \(v\), decompose \(v=\sum_S v_S\) orthogonally in the joint summands. We have
\[
   \sum_p\|\Pi_\mu M_p v\|^2=
               \langle v,Y_\lambda(\mu)v\rangle
                        =\sum_S\langle v_S,Y_\lambda(\mu)v_S\rangle .
\]
If \(v_S\ne0\) and \(\mu\in S\), the term for \(S\) is strictly positive because the matrix is positive definite on its range. Consequently every \(S\) active in the row has size at most the same uniform bound. The projected rows span each energy so every nonzero joint summand occurs. This proves the uniform boundedness of the first term of (UP3). Write \(K_1=\sup |S|\) for that term.

## 3. Rank and the second overlap bound

Assume \(K_1<\infty\). For any \(z\in E_{\lambda,S}\), all the vectors \(M_p z\) are supported at the energies in \(S\). A priori these output levels might contain arbitrarily many different joint summands. We first establish the rank bound independently of the second transitions.

**Under the geometric hypothesis.** Each vector in a basis of these joint summands has a uniformly bounded number of first-step output energies. This alone suffices for [V](lead_valence.md) with the following clarification. Before invoking V's symbol argument one needs finite spectral expansions of products and the reached sigma-field property. Both follow from the *one-step* bound on the basis, since each fixed energy is finite dimensional, and V, Section 2, uses individual finite expansions. In Section 3 of V the symbol argument applies directly to the original letters, giving their geodesic trigonometric restriction. To use the algebraic conclusions for the gradient algebra before verifying the full frame bound, we give a direct bound on the ranks at the specified point.

Each \(z\in E_{\lambda,S}\) satisfies the equations
\[
        (L-\lambda) z=0,\qquad
          \prod_{\mu\in S}\big(\operatorname{ad}_L-(\mu-\lambda)\big)
                                   (M_p) z=0 .
\]
In the second expression the factors act successively on the multiplication operator before evaluation on \(z\). For each \(j\ge K_1\) pad the polynomial to degree \(j\) by powers of its variable. At our chosen point the principal symbols are exactly the inverse quadratic form and the degree-\(j\) geodesic jets of the letters, up to nonzero factors. The common projective complex zero set is empty by the geometric assumption and compactness gives a finite list of jet orders valid simultaneously for all slots. Thus in a fixed degree \(N\) the homogeneous polynomial multiples of the symbols span all degree-\(N\) forms. By multiplication they do so in all higher degrees. Differentiating the equations at that point therefore determines all jets of order at least \(N\) from the lower jets, recursively. Indeed the unknown highest derivatives at each new order pair naturally with homogeneous polynomials in cotangent symbols, and the lower terms involve only already determined derivatives. This uses only smoothness at that point, and \(N\) is uniform because the symbols were fixed. Strong unique continuation for eigenfunctions gives a uniform dimension bound for \(E_{\lambda,S}\). This argument precedes and does not depend on any finite-valence consequence below.



**Recovering the joint summands in row spans.** In either version we now have \(\dim E_{\lambda,S}\le m\) uniformly. Assume first that a comparison exists. We have shown \(K_1<\infty\). Start with \(v=\Pi_\lambda h_x\), and let \(T\) be the finite set of its output energies. By Section 2 this set has size uniformly bounded independently of \(\lambda,x\). Each joint summand occurring in \(v\) has \(S\subset T\). Work on
\[
              B_{\lambda,T}=\bigoplus_{S\subset T} E_{\lambda,S},
                         \qquad \dim B_{\lambda,T}\le m\,2^{|T|}.
\]
This space is invariant under every \(Y_\lambda(\mu)\) by (UP2). On it the support projection \(P_\lambda(\mu)\) is a polynomial in \(Y_\lambda(\mu)\) of degree at most \(m2^{|T|}\) by spectral interpolation at zero and the distinct nonzero eigenvalues. The polynomial can depend on the row. The orthogonal projection of \(v\) to any one of the joint summands is therefore given by the product of the relevant \(P_\lambda(\mu)\)'s and \(I-P_\lambda(\mu)\)'s for \(\mu\in T\), computed with only bounded-length words in the first-step matrices. Those matrices themselves are sums of words of fixed length in multiplications and energy projections. Thus every such projected row lies in the span of the original rows on a uniformly bounded-radius ball around \(x\).

For each joint summand choose at most \(m\) projected rows spanning it. Starting with those rows, each of the at most two successive multiplications and energy projections uses only a bounded neighborhood enlargement. There are only uniformly many energy choices at each of the two steps, since each row has uniformly bounded spectral support. This proves \(K<\infty\), including the second term of (UP3). It also proves a necessary uniform growth count. The joint projection onto any one \(E_{\lambda,S}\) maps each original row into the row span on a uniformly bounded-radius ball. Each original row has components in at most a bounded number of joint summands, by first projecting onto each of its boundedly many energies, then using \(|T|\) above. Iterating from the chosen spanning rows proves \(D(k)\le C(1+k)^n\) for the projected orbit count on these summands in any proposed dimension \(n\). Applying [S4](../dcet2/lead_spectral.md) to the common unit gives the rooted summability test, because the unit is in one joint summand and its projections are recoverable at every center. This argument uses no uniform lower bound on nonzero matrix coefficients.

## 4. Sufficiency and the exact answer

Suppose \(K<\infty\). For a source \(E_{\lambda,S}\), each \(M_p\) reaches only the levels \(\mu\in S\). At such a level its output \(w=\Pi_\mu M_p v\) belongs to the sum of the joint summands \(E_{\mu,S'}\) with
\[
                  S'\subseteq N_{\lambda,S}(\mu)
                  =\{\nu:Y_\lambda(\mu,\nu)|_{E_{\lambda,S}}\ne0\}.
\]
Indeed if the \(S'\) component of \(w\) is nonzero, every \(\nu\in S'\) occurs after some letter by the first-step support test of Section 2, applied now to \(w\). Thus the graph of these joint summands has degree at most \(1+K2^K\). The weak frame hypothesis of V follows immediately by taking an orthonormal basis inside each summand. Every gradient-algebra multiplier is a finite word combination in \(L,M_p\), hence has uniformly bounded energy spread on this basis. In particular the reached heat kernel has positive minimum and the differential normal form of V holds.

For clarity, the orthogonal joint projections need not be short loop operators on the entire \(H_\lambda\). They have bounded-degree polynomial expressions **on the output of each prescribed input summand**. To compute the arrow \(\Pi_{E_{\mu,S'}} M_p|_{E_{\lambda,S}}\), first isolate the energy \(\mu\) by spectral interpolation on at most \(K\) energies. Now work on the invariant sum \(B_{\mu,T}\) with \(T=N_{\lambda,S}(\mu)\), of dimension at most \(m2^K\). As in Section 3 project onto \(S'\) by bounded-length products of polynomials of bounded degree in \(Y_\mu(\nu)\). Every energy projection occurring in this expression can be interpolated by a polynomial in \(L\) of bounded degree on its intermediate inputs, since the uniform degree of the joint-summand graph controls how many new energies arise from a bounded number of multiplications. This computes the arrow on its entire prescribed input summand by a uniformly bounded-length differential word combination. Restart on the new summand at the next arrow. By V, Section 4, the uniform count of true projected vector dimensions through \(k\) arrows is \(O((1+k)^{2d-1})\), with the fixed factor \(m\) for the initial vectors. The proof of [AM](../dcet2/audit_multiplicity.md) now applies to these joint summands and [S](../dcet2/lead_spectral.md) gives all the upper claims. C gives the lower bound \(d+1\).

In the geometric version, Section 3 also gives a uniform finite list of solved principal symbols. The normal form proof of [UV](unbounded_symbol.md) with \(a=0\) now applies on the regular coordinate ball of V. The differential count is only \(O((1+k)^d)\). The resulting exact value is \(d+1\). In this argument it suffices to assume, once \(K_1<\infty\), that some finite list of jet orders \(j\ge K_1\) of original letters together with the metric quadratic form has only the zero common complex root at one regular point. A finite-degree rank certificate is given in UV, Section 4. This completes UP. 

**Example.** On a flat torus with a complete angular cutoff generating all coordinate directions, the sine and cosine contributions in (UP1) cancel cross terms between the two shifts from the same frequency. Thus \(Y_\lambda(\mu)\) is diagonal in the complex character basis, and (UP2) follows also on the real spaces. The first output set has at most the number of observed frequency shifts. For a constant metric each coordinate shift gives \(\lambda(p\pm e_j)-\lambda(p)=A_{jj}\pm2(Ap)_j\), so at most \(|S|^d\) possibilities for the starting \(p\) can have the same \(S\). Each such character reaches only boundedly many energy pairs at depth two. Thus \(K<\infty\) even for highly degenerate levels. The complex null-direction test holds by the exponential jets, giving the sharp value \(d+1\). An orthonormal basis rotation of the observed eigenletters changes none of (UP1)–(UP3).

## 5. Depth and refinements

The condition (UP2) can be tested using the full collection of energy paths through any fixed depth \(l\ge1\) in place of first-step paths. Include the shorter paths as well, and sum over letter lists separately for each specified energy sequence. Require that all support projections commute with all the positive source matrices in this collection. Use the joint patterns of these projections. The necessary count for the first term is now the maximal number of active sequences through \(l\). In the second term count all active sequences of length at most \(l+1\) on the joint summand. The arguments of Sections 2–4 persist with these depth bounds. Indeed each contributing projected row encounters only boundedly many sequences of a fixed length, measured by successive bounded-radius expansions. Its active pattern contains all paths needed for the geometric first-letter equation. A first-step output has only joint components with active sequences contained in the longer sequences following that first step. Compression of each support projection to the bounded family of possible joint outputs uses precisely the same finite-dimensional polynomial count. This proves the deeper variant with the same dimension bounds.

The commutation condition is used to make the displayed \(B_{\lambda,T}\) invariant and to localize arbitrary sparse rows within it. This proof does not assert that such commuting support matrices occur for every smooth high-rank comparison.


## 6. A noncommuting version with bounded central detection

The commutation hypothesis (UP2) can be removed by enlarging the sets of first-step supports in a specific way. Denote by \(\mathcal B_\lambda\) the unital real star algebra generated by \(Y_\lambda(\mu)\) at a fixed energy. For each \(\mu\), let \(Z_\lambda(\mu)\) be the orthogonal projection onto
\[
      \mathcal B_\lambda\,\operatorname{ran} Y_\lambda(\mu),
\]
using the linear span on the right. It is a **central** projection of \(\mathcal B_\lambda\). Indeed the subspace reduces the algebra. It is the sum of the ranges of finitely many \(B Y_\lambda(\mu)\) with \(B\in\mathcal B_\lambda\). The sum of the corresponding positive matrices \(B Y_\lambda(\mu)^2 B^*\) has exactly this range, so its support projection is a polynomial in it. The projection thus belongs to the algebra and commutes with it.

Use the joint zero-one spaces of the central projections \(Z_\lambda(\mu)\) for the pattern \(E_{\lambda,S}\). Now \(S\) lists directions of possible detection through the whole algebra, which can be larger than the actual output of a single vector in that pattern. Impose the following uniform finite condition for some integer \(l\ge0\):
\[
    \mathcal B_\lambda\,\operatorname{ran}Y_\lambda(\mu)
       =\sum_{|w|\le l}\operatorname{ran}\big(Y_wY_\lambda(\mu)\big)
                   \qquad(\text{all }\lambda,\mu),                \tag{UP5}
\]
where \(Y_w\) is a product of the first-step matrices on that same initial energy. The identity is included. At \(l=0\) this is equivalent to (UP2). At general \(l\) it suffices to check equality of the right sides for \(l\) and \(l+1\), since stabilization implies invariance. The condition holds, for instance, whenever the dimensions of the irreducible real summands of \(\mathcal B_\lambda\) acting on \(H_\lambda\) have a common bound \(m_0\), even with arbitrarily many copies and inequivalent summands. To see this decompose orthogonally into irreducibles at the fixed energy. The range of \(Y_\lambda(\mu)\) splits with them. Inside each irreducible with nonzero range, the successive range sums strictly increase until they fill that summand. At most \(m_0-1\) steps suffice. This argument places no bound on the number of different \(\mu\)'s.

Define instead of (UP3) the two-transition count
\[
 \begin{split}
 K_Z=\sup_{\lambda,S}\bigg(&|S|+
       \#\{(\mu,\nu):\text{there are }p,q,\ |w|\le l\text{ with}\\
       &\hspace{20mm}
          \Pi_\nu M_q\Pi_\mu Y^{(\mu)}_w\Pi_\mu M_p|_{E_{\lambda,S}}
                                                        \ne0\}\bigg).
 \end{split}                                                      \tag{UP6}
\]
The notation \(Y^{(\mu)}_w\) refers to the algebra on the intermediate energy \(\mu\). In the second term of (UP6) an ordered pair is counted just once, independently of all possible words and letters.

**Theorem UP-C.** Under (UP5), all conclusions of UP hold with \(K_Z\) in place of \(K\) and the joint central summands in place of the former summands. This includes the exact answer (UP4) under the null-direction hypothesis, and the dimension estimates without that hypothesis when the joint central summands have bounded dimension.

**Proof.** For any \(v\in H_\lambda\),
\[
 Z_\lambda(\mu)v\ne0
       \ \Longleftrightarrow\
     \Pi_\mu M_p Y_w v\ne0
            \quad\text{for some }p,\ |w|\le l.
\]
This follows by taking orthogonal complements in (UP5), closing the word list under adjoint and using the kernel description of \(Y_\lambda(\mu)\). For a projected evaluation row \(v=\Pi_\lambda h_x\), each \(Y_w\) is a sum of bounded-length paths. At any one row only boundedly many specifications of intermediate energies can give nonzero terms by successive row interpolation. Hence the number of detected \(\mu\)'s is uniformly bounded. Every central pattern occurring in that row is contained in this finite detected set. Conversely the detected set of any vector is exactly the union of those patterns with nonzero component, by commutation of the projections \(Z_\lambda(\mu)\). Therefore the uniform bound on \(|S|\) follows in the necessary direction.

On a central summand the first multiplications still have outputs confined to \(S\). The null-direction argument of Section 3 therefore gives the same uniform rank bound when needed. With bounded ranks and bounded detected set \(T\), the invariant sum \(B_{\lambda,T}\) has uniformly bounded dimension. On it each \(Z_\lambda(\mu)\) is a polynomial combination of the matrices \(Y\) using uniformly bounded word length. Indeed every matrix of the algebra restricted to this invariant sum is a linear combination of words through the dimension squared, by stabilization of the spans of products. In particular this is true for the central projections. Hence the required joint summand of a projected row is still obtainable at bounded spatial cost. Selecting a bounded spanning list for each summand gives the second term of (UP6) by the same row bound, as well as the growth and endpoint lower estimates.

In the sufficient direction, the central patterns appearing in \(\Pi_\mu M_p v\) for \(v\in E_{\lambda,S}\) use only the \(\nu\)'s listed with \(\mu\) in (UP6), by the displayed detection equivalence. Thus the summand degree is uniformly bounded. The same stabilization proof on the possible output summands, whose total dimension is bounded, gives the uniformly bounded differential word cost of their projections. Apply Section 4 with these changes. This proves UP-C.
