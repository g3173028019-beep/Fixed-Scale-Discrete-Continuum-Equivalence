# FSn. From arbitrary signed local systems to stochastic systems at fixed times

## 1. Intrinsic signed dimension

Fix a finite list \(t_1,\ldots,t_k>0\) of rational rank \(r\ge2\). Use the complete observed cutoff \(V\), reached pair space \(V\oplus H^+\) and five-observation data
\[
 T_i=e^{-t_i L}|_{H^+},\qquad
 Z_{pl}=\Pi_{H^+}(f_pf_l),\qquad
 A_p=\Pi_{H^+} M_{f_p}|_{H^+}
\]
of [D2](../dcet2/dimension_arrays.md). The entire family can be recovered from the Gram and middle-letter insertion identities at the given times. Use counting slots on \(\mathbb Z^n\) with an arbitrary but finite uniform number of slots per address.

Consider the following signed equations. Find a real isometry \(Q:H^+\to\ell^2(\text{slots})\), uniformly bounded symmetric within-address matrices \(\Delta_p\), bounded symmetric finite-propagation matrices \(S_i\), and exponentially localized columns \(d_{pl}=d_{lp}\), with
\[
        Q^*\Delta_p Q=A_p,\qquad
          S_i Q=Q T_i,\qquad S_i d_{pl}=Q T_i Z_{pl}.             \tag{FSn1}
\]
Neither a spectral row bound nor a size bound on the finite operator norms of the \(S_i\) is imposed. There is no commutation condition off \(\operatorname{ran}Q\). Let \(s(\mathcal T)\) be the least positive integer satisfying this test, allowing infinity. Let \(n_5(\mathcal T)\) denote the usual least separated placement dimension at this list, allowing either sign of the hidden spectrum. The unital stochastic transitions are required to be reversible.

**Theorem FSn.** Write \(h=\max(1,\lceil d/2\rceil)\) for smooth dimension \(d\). Suppose the large-mark law of [CL](../dcet21/cubic_law.md) holds at the given times, including its primary and secondary conditional moments. Then
\[
      s(\mathcal T)\le n_5(\mathcal T)
                 \le \max\{s(\mathcal T)+1,\ r+h-1\}.             \tag{FSn2}
\]
In particular this applies to a simple first cutoff with one centered mode and to the 17-mode product of [FMk](five_marks.md). The comparison uses the entire lattice at any positive spacing, with a common positive floor on positive entries including loops and nearest neighbors, and the full closed cutoffs. If positive semidefinite final steps are required, use \(s(\mathcal T/2)\) in the upper bound and impose the large-mark law there.

For signed witnesses having an arbitrarily small complementary action after suitable polynomial filtering we give a version with no extra coordinate in Section 6. We keep the exact quantifiers explicit, since (FSn2) alone leaves the cubic endpoint open.

**Necessity.** Every true comparison produces (FSn1) as in D2. The required \(Q\) is restriction of the reached isometry to the high space, the original steps give \(S_i\), and the high multiplication compression uses the actual diagonal bounded labels. Take \(d_{pl}\) to be the instantaneous product minus its unit and observed projections, in symmetric counting coordinates. The positive propagated Gram equations give the remaining identity. The upper gap off constants at any one step gives the exponential stationary tail by lazification. Grouping a separated placement into unit cells only costs a bounded number of slots. None of these arguments require uniform spectral sparsity when \(r\le n\).

## 2. Localizing the signed high columns

Assume \(s(\mathcal T)=n<\infty\), and fix a witness independently of any auxiliary cutoff. By adjunction of the first propagation equation in (FSn1), \(Q^*d_{pl}=Z_{pl}\), since \(T_i\) is injective. Thus
\[
              d_{pl}=Q Z_{pl}+e_{pl},\qquad S_i e_{pl}=0
                         \quad\text{for every }i .                \tag{FSn3}
\]
The errors \(e_{pl}\) need not be localized.

For every fixed finite spectral vector \(v\in H^+\), \(Qv\) has an exponential norm tail, with constants allowed to depend on \(v\). To prove this choose a single \(T_i\) and a nonzero multiplier \(b\) of it. Use the polynomial
\[
                     p_j(x)=\frac{x}{b}\big(1-(x-b)^2/4\big)^j .
\]
On the spectrum of \(T_i\) this approximates the projection to \(b\) exponentially in \(j\), since \(b\) is isolated. On the signed system we only need a bound of the form \(C^{1+j}\) for its norm, which holds by boundedness of \(S_i\). It has propagation \(O(1+j)\) and kills the errors in (FSn3). Applying it to \(d_{pl}\) and taking \(j\) a sufficiently small positive multiple of the radius proves exponential localization for every \(Q\Pi_b Z_{pl}\). These span the lifted energy space. The finite-dimensional argument uses the actual condition of those columns and requires no uniformity over energies.

Use the auxiliary cutoff \(R\) and masks of [CE5 §2](../dcet21/cubic_early.md) with the primary shell \(R\le1+\lambda<2R\), sine mask \(V_0\) and cosine mask \(U_0\) on \(H=\mathbf1_{[R,\infty)}(1+L)H^+\). Write \(Z_{pl,H}=\Pi_H Z_{pl}\). The vectors
\[
             a_{pl}=d_{pl}-Q(I-\Pi_H)Z_{pl}
                        =Q Z_{pl,H}+e_{pl}
\]
are exponentially localized at each fixed \(R\). They have a common norm bound independent of \(R\). Together with the high range \(QH\) they are contained in the designated small spectral subspace of [FPn](five_pencil.md) for
\[
                            N=\lceil e^{t_* R/2}\rceil,\qquad
                            t_*=\min_i t_i ,
\]
since the \(QH\) multipliers are at most \(e^{-t_*(R-1)}\) and the remaining vectors belong to the common kernel. Use FPn with this \(N\), obtaining an isometry \(W\) there and small global symmetric motions \(L_i\) satisfying
\[
 \begin{split}
  L_i W Q|_H &= W Q T_i|_H,\qquad
  L_i W a_{pl}=W Q T_i Z_{pl,H},\\
  \|L_i\|&\le C e^{-t_*R/4}.
 \end{split}
\]
The columns \(W a_{pl}\) have exponential norm tails in \(n+1\) coordinates at this fixed \(R\). The constants can be arbitrarily unfavorable as functions of \(R\).

## 3. Small Gram weight for the signed system

Take \(N_0=\max(n+1,r+h-1)\) spatial coordinates. Use the root mean step and low laws of CL in that dimension. The small tolerance on the norm of normalized cross columns at a secondary cell in CL §6 can be chosen independently of the requested norm bound for its multiplier tuple. In fact the core noise is chosen first and the Gram of the dual low tests has bound \(2\sigma^{-4}\) once \(R\) is sufficiently large, by (CL6). Only afterwards need we choose the fixed size of the rare roots for the particular multiplier bound. The same applies when using [FMk](five_marks.md).

Choose a fixed small \(\theta>0\) and set \(D=\theta V_0^{-1}\) on \(H\), with \(\|D\|\le1/2\). Use as first secondary summand
\[
                     Q_1=W Q D,\qquad d^1_{pl}=\theta W a_{pl}
                                    \quad(p,l\text{ observed}).
\]
Its slots at the zeroth new layer carry \(2\theta^{-2}\Delta_p\), and all other slots have zero multiplier. By the constant terminal coordinate of FPn this gives
\[
 \begin{split}
    Q_1^*Q_1&=D^2,\qquad
    Q_1^*\Delta_p^1 Q_1=V_0^{-1} A_H^p V_0^{-1},\\
    L_i d^1_{pl}&=Q_1 T_i V_0 Z_{pl,H},\qquad
    Q_1^*d^1_{pl}=D^2 V_0 Z_{pl,H}.
 \end{split}                                                     \tag{FSn4}
\]
For active unobserved low columns put zero in this first summand. All multiplier bounds here are fixed before \(R\), using \(\theta\) chosen independently of the positive-time density correction.

Fold the first coordinate by absolute value to avoid the root after division and a positive shift. Keep colliding slots separate. Group the \((n+1)\)-coordinate addresses in cubes of some finite side \(J_R\) so their allowed displacements become at most one and the prescribed columns obey
\[
      \sum_{x}\sum_{p,l}
                      \frac{\|(d^1_{pl})_x\|^2}{\pi_x}\le C\theta^2 .
                                                                    \tag{FSn5}
\]
Here \(x\) denotes grouped addresses, embedded with unused coordinates zero, and \(\pi_x\) are mean masses as in FE §2. Indeed the cost on each original position is at most \(C_1\exp(C_2 |y|/J_R)\), tending pointwise to a bounded value as \(J_R\to\infty\). For each fixed \(R\) the columns have exponential norm tails, so dominated convergence gives the estimate from their uniform total squared norm. Choose \(\theta\) at the outset so the right side of (FSn5) is smaller than a fixed fraction of the squared CL tolerance. This grouping may have enormous occupancy. [FSph](five_sphere.md) allows every finite occupancy without any loss depending on it in the operator norm test.

## 4. The remainder of the Gram budget

We specify the required simultaneous realization of the remaining diagonal Gram. It uses [FS](../equivalence_20261227b/four_sharp.md) through four with a larger finite seed list and the terminal prescription of [CW](../dcet21/cubic_weights.md) for unobserved low inputs. Here details of the enlarged seed list matter, since its size can grow with \(R\).

Put \(B=(I-D^2)^{1/2}\), a diagonal weight bounded above by one and below by \(1/2\). For the second summand use an isometry \(Q_{\rm aux}\) on \(H\) to be constructed, with \(Q_2=Q_{\rm aux} B\). At its terminal rows \(Q_{\rm aux}\) has the form \(O F\), with \(O\) isometric and \(I/2\le F\le I\) diagonal. In the first high shell use just the identity embedding in a single cell adjacent to the root, with scalar heats individually and \(O=F=I\). This shell realizes the entire correction
\[
    -B^{-1}V_0^{-1}U_0 D_{\rm pr}^p U_0 V_0^{-1}B^{-1},
\]
where \(D_{\rm pr}^p\) is the actual primary conditional multiplier in CL. It is uniformly bounded. All other slots use zero measurement. Thus the compressed sum of the two families is exactly the CL8 target. On these second-family coordinates use the pair columns
\[
    d_{pl}^2=Q_2 V_0 Z_{pl,H}\quad(p,l\text{ observed}),\qquad
    d_{pi}^2=J_{\rm term} O F^{-1}B^{-1} z_{pi}
                                  \quad(i\text{ active unobserved}),
\]
where \(z_{pi}\) is the prescribed cross vector in CE5 §2 and \(J_{\rm term}\) includes the terminal rows. These have the required compressed and propagated actions by (FSn4) and \(Q_{\rm aux}^*J_{\rm term}O F^{-1}=I\). The first-shell low unobserved columns vanish by the prescribed mask.

For clarity, on the other high shells work with \(r\) positive generators whose nonnegative integer sums contain the actual list, as in FS. Put \(E=2^j\ge2R\) for the shifted octave beginning at \(E\), taking dyadic \(R\). Let \(q_R\) count all required observed and active unobserved pairs and add one, so \(q_R\le C(1+R)^{d/2}\). For the terminal seed family on that shell include the restrictions of
\[
            F B V_0 Z_{pl,H},\qquad F^{-1}B^{-1} z_{pi}.
\]
Their norms are \(O_A(E^{-A})\) for every \(A\), uniformly over low labels, by the separated-energy estimate in CE5. They include a family spanning every retained eigendirection on projection to any single energy. For \(h\ge2\), use the \(E^{h-1}\) copy array of FS §9 or a single copy in its small-shell case. This paragraph and the next two concern only \(h\ge2\). Require matching of the Gram moments in the first generator through degree \(2K+1\) on every pair of seeds, with
\[
                  K=(h+5)E+10q_R .
\]
Then the number of linear constraints in FS1 is at most \(C_h q_R^2(E+q_R)\). Thus the maximum number of inputs in a copy is \(\le C_R E\), with \(C_R\) polynomial in \(q_R\), since the total number of inputs is \(O(E^h)\). The matched Jacobi corners extend through \(K\) rows, by spanning on each retained energy and the same Vandermonde argument as FS §4 when there are more than \(K\) distinct energies. Otherwise a single copy of width \(\le q_R K\) suffices. The case \(h=1\) uses Section 5 instead.

For the remaining \(r-1\) generator paths use a common length \(l_E=L_R E\), with the fixed-in-\(E\) polynomial integer \(L_R\) large enough for all copy rotations and the final diagonalizations of FS2. Use the profile \(p_0=1,\ p_j=\epsilon L_R^{-1/2}e^{-\gamma j/L_R}\) for positive \(j\). Its squared sum is \(1+O_\gamma(\epsilon^2)\) and the total drop in the recurrence of FS is at most
\[
                      C_\gamma \epsilon^{-2}L_R^2 E
                                e^{-\tau_* E/2+2\gamma E}
\]
up to a fixed factor for the shifted energy. Here \(\tau_*\) is the smallest generator. Choose \(\gamma>0\) small and then \(\epsilon\) small. Thus the normalized terminal factors \(F\) for the product of the paths lie between \(1/2\) and one. Their values can now be used in the seed list because the preceding length bounds were independent of them.

The rest is the orthogonal frame construction of FS §§5–7. We give the relevant estimates. The \(O(q_R)\) Jacobi bandwidth, together with the displayed \(K\), leaves the common initial corners valid during the \(O_h(E)\) stages of copy mixing. Start diagonalization after those stages at depth \((h+2)E\) or later, with enough room for its \(2N_c\) adjacent layers within \(l_E\). At each terminal all the seed columns are in the first \(q_R\) Jacobi rows and agree across copies after the common normalization. Since \(q_R\) can exceed \(E\), hold the copy rotation fixed until the maximum of row index minus one and the other depths reaches \(E+q_R\) instead of \(E\). Undo it during the next \((h-1)E\) increments and postpone the start of the diagonalization by the same \(q_R\) increment. Take \(L_R\) large enough for this. The order \(q_R\) corner margin gives common initial coefficients for all affected entries. In the placement F8 and its \(h>2\) version, use \(\min(t,E+q_R)\) on the corner copy and \(E+q_R+c_1\) on the other copies. The first position still grows strictly with the tag on the corner, and the noncorner intervals are disjoint over dyadic \(E\). 

All allowed displacements are polynomial in \(q_R\) before grouping. In each depth slice the leading observed seed contribution lies in the first \(q_R\) rows of the corner copy while the maximum depth is at most \(E\), and is bounded by \(C e^{-\gamma v/L_R}\) times its rapid seed norm at depth \(v\). The uniform profile error is \(O(e^{-c E})\). For larger depths the same profile bound holds without the prefix restriction. The entire spatial radius on such a shell is \(O_h(L_R E+q_R+j)\). Thus by taking a polynomial grouping side at least a sufficiently large multiple of \(L_R^2+q_R\) the inverse mass factor is absorbed on all the cells, leaving only polynomial losses times the rapid decay. The unobserved columns are supported in the first \(q_R\) rows on the terminal corner, so they need only the tag cost \(e^{O(j)}\). Every normalized column family in the second summand is therefore rapidly small in \(R\). The high operators have norms \(O(e^{-cR})\) uniformly and commute on this second family.



## 5. Linear energy count and completion

If \(h=1\), retain the single first high shell exactly as above and use the remaining entire high tail without subdividing. This tail has at most \(C E\) directions through energy \(E\). Take the \(r-1\) path families and single direct heat of [FMU §5](../equivalence_20261227b/five_mixed_upper.md). The only change is the growing finite list of seeds. We detail why its localization is still sufficient here.

Take path lengths \(l_j=C_R(j+1)\) with \(C_R\) a polynomial in \(R\) large enough for the number of desired vectors, and the profile \(p_v=\epsilon C_R^{-1/2}\exp(-\gamma v/C_R)\) at \(v\ge1\), \(p_0=1\). The terminal diagonal \(F\) is then fixed independently of any order for the seeds. The drop estimate of FMU costs at most \(C\epsilon^{-2} C_R^2(j+1)\exp[-c(R+j)+2\gamma(j+1)]\). By taking \(\gamma\) small before \(R\) and \(\epsilon\) small after \(\gamma\), all normalizations are between \(1/2\) and one, and all depth-profile errors are \(O(e^{-c'(R+j)})\).

Use as seeds \(F B V_0 Z_{pl,H}\) on this tail together with \(F^{-1}B^{-1}z_{pi}\) there for the active unobserved low couplings. Over the first heat \(D_1\) choose a free polynomial module basis of these seeds modulo the vectors of finite spectral support, as in FMU. Its rank \(a\) is at most the number of seeds. At this fixed \(R\), the polynomial degrees of the resulting representations and the indices of all finitely supported remainders can be arbitrarily large but finite. No uniform estimates on them are needed. If \(a=0\) the seed vectors have finite support and the unchanged eigenbasis suffices. Otherwise use the list of \(a\) polynomial-basis translates at each successive power of \(D_1\), followed by the corresponding successive basis vector \(e_j\). Its orthonormal frame \(O\) sends the entire seed list into one finite prefix, without a bound on this prefix. Every \(O e_j\) has support through \((a+1)j\). The moving order of FMU §5.2 isolates \(e_j\) after \(a j\) steps with direct-heat bandwidth at most \(a+1\). This bound depends only on the number of seeds rather than the size of their representations, so \(C_R\) was fixed early enough. The changing finite prefix has no effect on the norm estimates.

The ordinary recurrence error for observed pairs decays exponentially in \(R+j\). The leading term at maximum depth \(v\) stays within \(v\) additional rows of the finite prefix and has decay \(O(e^{-\gamma v/C_R})\). Thus those pair columns are exponentially localized at every fixed \(R\), with constants allowed to depend on \(R\). The prescribed unobserved low-high cross columns use only the finite terminal prefixes. Their norms are rapidly small by (CE5.4) and the two uniform inverse bounds. Group the \(r\) coordinates into cells with arbitrarily large side at this fixed \(R\), as in (FSn5). The resulting normalized coefficients have rapidly small total norm since their original norms are rapidly small and there are only polynomially many columns. This uses \(r=r+h-1\) coordinates here.

In both cases the two secondary isometries together have identity Gram by \(D^2+B^2=I\). All secondary blocks have exponentially small norms at the listed times. The \(R\)-dependent grouping may be taken large enough for each family to have only cell-neighbor displacements. Use disjoint slots and place no secondary slot at the primary root, by folding and shifting one coordinate before superposition. The actual common number per cell is finite at every chosen \(R\). Only a fixed number of first-shell coordinates are needed at each chosen \(R\), with polynomial bounds there by Weyl counting. In (FSn4) the correction to primary compression does not alter the low-high coefficients. In particular \(Q_1^*d^1_{pl}+Q_2^*d^2_{pl}=V_0 Z_{pl,H}\), and their propagated values are exact in each summand. On active unobserved low columns the compression is \(Q_2^* d^2_{pi}=z_{pi}\). Inactive lows have no secondary requirement.

Apply [FSph](five_sphere.md) for the prescribed \(k\) times, using as many conditional outcomes as needed for this one fixed \(R\). This produces all the claimed reversible steps, since the high coefficients and the low labels with their conditional kernels meet precisely its hypotheses. If the active pair spectrum is finite, the ordinary finite positive cubature gives the result on a finite set, with a full lattice available by tensoring a fast biased walk. Thus (FSn2) holds. For positive semidefinite output use the test at half-times and square the completed steps. \(\square\)

## 6. An exact criterion when the auxiliary norms can be reduced on the same geometry

Let \(s_{\rm sm}(\mathcal T)\) be defined by the following variant of (FSn1). Require, along a sequence of high cutoffs \(R\to\infty\), systems on \(H=\mathbf1_{[R,\infty)}(1+L)H^+\) with
\[
 \begin{split}
    &S_i Q=Q T_i,\qquad Q^* \Delta_p Q=A_H^p,\qquad
                 S_i d_{pl}=Q T_i Z_{pl,H},\\
    &\sup_i\|S_i\|\le e^{-cR},\qquad
      \sup_{p,x}\|\Delta_p(x)\|\le C,\qquad
                          \sup_{p,l}\|d_{pl}\|\le C .
 \end{split}
\]
The slots, jumps and exponential localization rates of \(d\) can depend arbitrarily on \(R\) within the proposed dimension. The constants \(c,C\) are fixed. An auxiliary cutoff used as a sequence term need not be dyadic. Subsequent octaves in the proof may begin at \(2R\) by rounding their copy counts to fixed neighboring powers of two. The \(K=(h+5)E+10q_R\) corner margin should then be increased by a fixed factor to cover these rounded values. The same estimates follow.

**Corollary FSn1.** Under the same large-mark hypothesis,
\[
         s(\mathcal T)\le n_5(\mathcal T)
                   \le\max\{s_{\rm sm}(\mathcal T),r+h-1\},
       \qquad s_{\rm sm}(\mathcal T)\le s(\mathcal T)+1 .
\]
Indeed replace \(WQ\) by the available \(Q\) throughout Section 3, and \(W a_{pl}\) by the available \(d_{pl}\). Retain the same low mask \(D\). The lifted multipliers use just \(\theta^{-2}\) on the original slots. Everything else, including the independent construction of the second family, is unchanged. The reverse estimate \(s_{\rm sm}\le s+1\) is exactly Section 2 using twice the signed terminal measurement. This is a sufficient test for exact realization at any proposed dimension at least \(r+h-1\). It does not assert that a favorable \(s_{\rm sm}\) is necessary for all stochastic comparisons.

For \(d\le4\) and time rank two, the second family always fits in three coordinates. At the 17-mode cutoff, [FW](five_windows.md) applies even to the signed test for \(n<3\), in the sense explained below, while [FMk](five_marks.md) verifies the large-mark law. Thus finding a suitable small-norm signed compression in three coordinates would decide the cubic upper question there.

## 7. Applying the lower rank test to signed systems

For the 17-mode product one has \(s(\mathcal T)\ge3\) at rank two. To see this, append the finite observed band as its own block at the origin, with its exact restricted heat action. Include the bounded local high multiplier matrices of (FSn1). The off-diagonal block from observed functions to the high sector is realized by the columns \(d_{pl}\), since \(Q^*d=Z\); the unit contributes zero after projection to the high sector. This last operation has an exponentially localized tail. For any positive word in the signed steps applied to those pair columns, its norm outside radius \(A D\) is \(O(e^{-c A D+C D})\) when its length is \(O(D)\). This uses (FSn1), finite propagation, exponential localization and boundedness of the finitely many operators, without entry signs. The same estimate applies to the finite observed-sector contributions. Multiplying by the coefficient cost of the \(k\asymp D\) independent inputs of RK along \(D=q^2\) therefore still gives an exponentially small tail for sufficiently large fixed \(A\).

The middle multiplier in the lower argument can now be the bounded operator with the indicated high-high and low-high blocks, the adjoint high-low blocks and the genuine observed-observed compression. Its action on the lifted inputs has an exponentially small tail as well. Truncation and the output windows of [RMx](../dcet21/ranktwo_final.md) give the same independent \(k\binom{d+2}{2}\) translates inside a row span of radius \(O(d)\), \(d\asymp D\). This excludes \(n\le2\). The identical adaptation proves the exact cubic-incidence necessity in RMx for \(n=3\) on the signed witnesses, allowing general bounded symmetric local multipliers in place of the actual label functions. Only the norm growth of a fixed product of \(O(d)\) signed steps changes, by \(e^{O(d)}\), which also fits the exponential margins of FW. No conclusion of impossibility in three coordinates is implied by this argument.
