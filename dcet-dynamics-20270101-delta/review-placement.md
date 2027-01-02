# How much of a prediction can leave the past space?

I checked the single-time [two-variable obstruction](placement.md). The proof works. It also leads to a distinct, quantitative restriction from geometry. For the first band of the square \(d\)-torus, \(n<d\), the part of a predicted one-step update outside the past space must have rank at least
\[
                   c\,m^{(d-1)(d-n)/d}                             \tag{RP1}
\]
on frequencies of degree at most \(m\). Thus the cost is at least order \(\sqrt m\) for a two-torus on a line and at least order \(m^{9/4},m^{3/2},m^{3/4}\) for the four-torus in dimensions one, two, three respectively. There is no tail or spectral cutoff hypothesis. The bound applies to actual hidden conditional-expectation spaces and is independent of the choice of word representatives.

## 1. Scope of the check

* In the free-module lemma, the set of allowed indices for a translated coefficient outside the finite square is upward closed and any two have a common upper bound. For a negative translation in one coordinate, the other coordinate arranges an admissible output at the first possible value of the first coordinate. This proves vanishing there by a single recurrence, including translations negative in both coordinates. The maximal independent list in the general module needs no freeness assumption on the full module. Its nonzero clearing polynomial can kill all torsion generators.
* In (P4)–(P5) the multiplication across the missing gap occurs only after pairing with \(P^*V\). The two terms involving \(e\) and the marked projections of \(u\) are exactly the finite-rank hypotheses needed. The test against \(b_h\) in (P6) uses finitely many monomials with independent continuum values. Boundedness of the marks and the finite signed total mass on the hidden side justify polynomial determination.
* The finite-readout estimate counts the images of one joint defect space under each projected multiplier, then multiplies by the dimension of the diagonal algebra. Splitting letters changes the space being measured. For (P7), the inclusion \(V_0\subset(\ker P)^\perp\) follows from the definition of \(V_0\), and the projection commutator estimate uses injectivity only on this complement. The compact-kernel trace proof and the determinant certificate use different inputs. The latter does not promote conditional linear identities to multiplicative ones.

## 2. The leakage space

Complexify the spaces \(V,V_0,E\) from [Theorem P](placement.md). Let the heat multiplier at the fixed positive time be \(q_p=\exp(-s|p|^2)\) for \(p\in\mathbb Z^d\), with \(s>0\). Write \(z^p\) for the corresponding character. Use the blank and the \(d\) letters \(a_i=z_i^{-1}\), formed by linear combinations of the two measured quadratures. Set
\[
 T_a=K M_a,\qquad B_a=P D_a,\qquad v(f)=\Pi_V W(f).
\]
Here \(W(f)\) is any strict future column representing a trigonometric polynomial \(f\). All such \(f\) have representatives by character shifts. Pairing with past words proves that \(v\) is well defined, linear and injective, since the continuum past also spans all trigonometric polynomials. Moreover \(B_a^*=D_{\bar a}P^*\) preserves \(V\). Thus \(V^\perp\) is invariant under \(B_a\), and
\[
       v(T_a f)=\Pi_V B_a v(f),\qquad
       L_a(f)=B_a v(f)-v(T_a f)=(I-\Pi_V)B_a v(f).                \tag{RP2}
\]
The first equality uses the strict future word \(B_a W(f)\) for \(T_a f\).

Let \(\mathcal T_m=\operatorname{span}\{z^p:\|p\|_1\le m\}\). Denote by \(\ell_m\) the joint rank of the maps \(L_a\) on \(\mathcal T_m\), meaning the dimension of the span of their images for our \(d+1\) letters.

**Theorem RP.** Assume \(1\le n<d\), and \(|B_j(x)|\le C(1+j)^n\) for the undirected balls of the hidden step. Then \(\ell_m\) satisfies (RP1) at all sufficiently large \(m\). The constants can be chosen in terms of the packing bound and dimensions. The same assertion holds independently for the reversed chain.

The proof below works as written also for rectangular product heat multipliers \(\exp(-\sum s_i p_i^2)\) with \(s_i>0\), using \(s_i\) in the \(i\)-th difference. More general quadratic forms need not permit the same boundary cancellation.

## 3. A positive-step difference at the boundary of an orthant

Define the following continuum lists of exactly two steps,
\[
       C_0=K^2,\qquad
       C_i= K^2 M_{a_i}-e^{-s} K M_{a_i}K,\quad 1\le i\le d.
\]
For every \(p\in\mathbb N_0^d\) we have
\[
  C_0 z^p=q_p^2 z^p,\qquad
  C_i z^p=q_{p-e_i}(q_{p-e_i}-e^{-s}q_p)\,z^{p-e_i}.             \tag{RP3}
\]
The coefficient is zero precisely when \(p_i=0\), since \(q_{p-e_i}/q_p=e^{2sp_i-s}\). The inward shift on input characters therefore becomes a clean outward shift on their dual sequences. No inverse heat operator or limiting microscopic gap is used.

For a finite set \(F\) let \(r(F,j)\) be the dimension of the span of the sequences
\[
        \psi_x(p)=v(z^p)(x),\qquad
        x\in F,\quad p\in\Delta_j
          :=\{p\in\mathbb N_0^d:\textstyle\sum_i p_i\le j\}.
\]
The coordinates exist at every site of positive mass. Order the indices by total degree, breaking ties lexicographically. For \(j+2\le m\) we claim
\[
    r(B_2(F),j+1)
       \ \ge\ r(F,j)+r(F,j)^{1-1/d}-C_d\ell_m .                  \tag{RP4}
\]

First choose a basis of linear combinations of the \(\psi_x\), with distinct first nonzero indices on \(\Delta_j\), collecting these indices in \(J\). Use the same combinations on the full sequences. Replace their inputs \(z^p\) by \(C_i z^p\) for each \(i=0,\ldots,d\), evaluating on \(\Delta_{j+1}\). The first nonzero indices include all of \(J\) and \(J+e_i\) by (RP3), the translation-invariant ordering, and the fact that every newly added index comes after the old simplex. Distinct leading indices yield independent sequences.

The union has size at least \(|J|+|J|^{1-1/d}\). Along each nonempty line parallel to axis \(i\), shifting the last point gives a new point. Some axis has at least \(|J|^{1-1/d}\) such lines, by the projection inequality \(|J|^{d-1}\le\prod_i|\operatorname{pr}_{\hat i}J|\). For completeness, use a uniform point of \(J\) and the entropy chain rule in coordinate order. Deleting coordinate \(i\) only increases the conditional entropies of the remaining coordinates relative to their full predecessors. Summing gives at least \((d-1)\log |J|\), while each projected entropy is at most the logarithm of its support size. The empty case is immediate.

On the other hand, for any two of the chosen letters,
\[
 B_bB_a v(f)-v(T_bT_a f)
       =B_b L_a(f)+L_b(T_a f).
\]
For \(f\) supported in \(\Delta_{j+1}\) the inputs on the right belong to \(\mathcal T_m\). Each of the \(d+1\) lists \(C_i\) thus has a discrepancy of rank at most \(4\ell_m\) as a map from this input space to hidden columns. Its row span over **all** sites has the same upper bound. The actual two-step hidden entries from \(F\) are combinations of sequences from \(B_2(F)\) by propagation. Taking the joint row span gives the upper bound \(r(B_2(F),j+1)+4(d+1)\ell_m\), proving (RP4).

## 4. Starting at many sites only once

Put \(j_0=\lfloor m/2\rfloor\), \(N=\lfloor m/3\rfloor\) and
\[
       R=\left\lceil(2C_d\ell_m+1)^{d/(d-1)}\right\rceil .
\]
If \(R>|\Delta_{j_0}|\), the desired lower bound already follows. Otherwise injectivity of \(v\) gives \(R\) sites \(F\) with \(r(F,j_0)=R\). Indeed the full evaluation matrix on this finite column set has full column rank. No bound on the distances between the selected sites is required.

Write \(r_l=r(B_{2l}(F),j_0+l)\). The choice of \(R\) and (RP4) give \(r_{l+1}\ge r_l+\tfrac12 r_l^{1-1/d}\) for \(l<N\) and all sufficiently large \(m\). Hence \(r_N\ge c_d N^d\). For example the increment in the \(d\)-th root is bounded below uniformly by the mean-value theorem applied to \((1+t)^{1/d}\) for \(0\le t\le1/2\). Packing now gives
\[
            c_d N^d\le |B_{2N}(F)|\le C R(1+2N)^n.
\]
Thus \(R\gtrsim m^{d-n}\), proving (RP1). The same arguments apply after reversing every word and passing to the stationary adjoint.

## 5. Which hidden directions pay the cost?

Use the notation \(u(f)=\Pi_{V_0}W(f)\), \(e(f)=v(f)-u(f)\) of Theorem P. Write \(a_m=\dim e(\mathcal T_m)\) and
\[
 \begin{split}
 b_m&=\dim\operatorname{span}\{P\Pi_E D_a u(f):a,\ f\in\mathcal T_m\},\\
 c_m&=\dim\operatorname{span}\{(I-\Pi_V)P u(f): f\in\mathcal T_m\}.
 \end{split}
\]
In the first line \(a\) ranges over the \(d+1\) fixed letters. Then
\[
          (d+1)a_m+b_m+c_{m+1}\ \ge\ \ell_m .                     \tag{RP5}
\]
Indeed \(D_a u(f)\in V\) and the pairing in (P5) gives \(\Pi_{V_0}D_a v(f)=u(af)\). Thus
\[
 D_a v(f)=u(af)+\Pi_E D_a u(f)+(I-\Pi_{V_0})D_a e(f).
\]
Apply \((I-\Pi_V)P\) and use \(PE\perp V\) by \(E\perp P^*V\).

In particular no \(n<d\) model can have both \(e\) of finite rank and \((I-\Pi_V)P|_V\) of finite rank. This follows directly from \(D_a u(f)\in V\) and (RP2). If (P7) holds for the Laurent polynomial system, so \(E\subset\ker P\) and \(e=0\), then **the blank step alone** must leak at the rate (RP1) on the prepared subspace, since \(a_m=b_m=0\). In this last setting neither the geometric size of \(E\) nor that of the full kernel can replace the leakage requirement. A reducing \(V\) and \(\ker P\subset\ker P^*\) are impossible in every dimension below \(d\): the first forces \(E\subset\ker P\), and the second kills its pairing with all strict future columns, which belong to \(\operatorname{ran}P\).

The leakage in (RP2) is expressed through linear spans. A priori its rank can be large even when its norm is small. The argument does not bound that rank above for every directed placement.

## 6. A local isoperimetric restriction under (P7)

Assume the two conditions (P7) for the Laurent polynomial system. They imply an isometry \(U:L^2(\mathbb T^d)\to \ell^2(\pi)\) with \(Uf=u(f)=v(f)\) on the polynomials and
\[
             U M_a=S D_a S U,\qquad S=I-\Pi_{\ker P}.
\]
Indeed \(D_a u(f)\in V\) and its component in \(V_0\) equals \(u(af)\), while the remaining component is killed by \(S\). This works for both conjugate letters. Moving compressed multipliers across inner products and using (P4) against the unit gives the isometry. This part uses only (P7) and access to the character polynomials, so it applies to oblique flat tori as well.

For a finite set of sites \(F\), let \(\mathcal D_F\) be its coordinate span. Use graph neighborhoods \(F^+=B_1(F)\), \(F^{++}=B_2(F)\) and write
\[
           k(F)=\dim U^*\mathcal D_F,\qquad
           r(F)=\dim U^*P^*\mathcal D_F .
\]
Then
\[
   r(F)+r(F)^{1-1/d}\ \le\ k(F^+)
                  \ \le\ r(F)+|F^{++}\setminus F| .               \tag{RP6}
\]

For the lower bound put \(H_F=U^*P^*\mathcal D_F\). Every positive coordinate shift of \(H_F\) lies in \(U^*\mathcal D_{F^+}\) because \(S P^*=P^*\) and \(U^*=U^*S\). The span of an \(r\)-dimensional subspace of \(L^2(\mathbb T^d)\) together with its positive shifts has dimension at least \(r+r^{1-1/d}\). To prove this, the module generated by its basis over \(\mathbb C[z_1,\ldots,z_d]\) is torsion-free. A nonzero polynomial vanishes only on a Haar null set by iterating the one-variable fact. A maximal module-independent sublist of the generators and one common clearing polynomial therefore embed this module into a finite free module, by the argument of [the polynomial lemma](placement.md). Choose distinct leading monomials for a vector-space basis in the free module, counting the component label as well. Multiplication shifts the leading exponents. The projection count of §3 applies within each component, and summing the resulting powers bounds the power of the total from below.

For the upper bound let \(J\) project onto \(\mathcal D_{F^+}\). Inside this finite-dimensional space the perpendicular complement of \(\operatorname{ran}(J P^*)\) lies in \(\ker P\), hence is killed by \(U^*\). Thus \(U^*\mathcal D_{F^+}=U^* J P^*\mathcal D_{F^{++}}\). The rows from \(F\) already have support in \(F^+\) and supply \(H_F\). The remaining rows cost at most \(|F^{++}\setminus F|\), proving (RP6).

For an ambient Euclidean ball of radius \(R\), the last cardinality is \(O((1+R)^{n-1})\) at fixed spacing and jump cap by shell packing. We obtain
\[
           k(F)=O\big((1+R)^{d(n-1)/(d-1)}\big).                  \tag{RP7}
\]
For \(n=1\) this is impossible since the dimensions of the projected coordinate spans must exhaust an infinite-dimensional space. For \(d=4\) in two and three dimensions the local ranks are at most of orders \(R^{4/3}\) and \(R^{8/3}\).

One can also compare with actual volume on a sparse placement. Take \(F=B_R(o)\) in the graph in any infinite component. There are arbitrarily large even \(R\) with \(|B_{R+2}(o)\setminus B_R(o)|\le C|B_R(o)|/R\), since the opposite inequality eventually with \(C>2n+2\) would contradict polynomial packing by multiplication. On that sequence (RP6) gives
\[
      \frac{k(F)}{|F|}
        =O\big(R^{(n-d)/(d-1)}+R^{-1}\big).
\]
By selecting sites in \(F\) with disjoint one-step neighborhoods, \(\dim P^*\mathcal D_F\ge |F|/V(2)\). Hence when \(n<d\) a positive fraction of \(|F|\) independent combinations of local transition rows must annihilate **every** prepared function \(Uf\). These are genuine local cancellations even though the defect projection itself can be nonlocal. Outside the line case this conclusion allows the local prepared rank to tend to infinity, and does not give an unconditional dimension bound.
