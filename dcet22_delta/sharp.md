# An exact dimension test using jump bounds alone

## 1. The question and the classification

Fix a nonconstant complete smooth heat band as in [DCET 2.2](../dcet22/README.md). The \(A_p\) are its centered letter multiplications on the reached space, with energy projections \(\Pi_\lambda\). Write \(e\) for the maximum differential rank of the gradient algebra. Let \(n\) be any proposed positive integer and \(a>0\) the fixed separation. A comparison through finite order \(N\) uses one band isometry, the correct restricted action and every stationary scalar word through \(N\) with all nonempty mixed compositions in each gap. Each individual model has bounded marks, positive masses and reversible stochastic steps. The following tests may even omit control of hidden spectral endpoints, as specified below.

Consider the following weak requirement \(J(n)\). For arbitrarily large integers \(N\), allow a different comparison in \(\mathbb R^n\), with any positive time list of rational rank greater than \(n\), or infinitely many distinct positive times. Only the jump divided by spacing must have a common bound. We impose **no common mark estimate**, no upper bound on any reference time, and no separation between different times. The labels and probability law need not converge. For necessity of the results below it suffices to require the band isometry and actions without any complementary spectral restriction.

**Theorem J.** Suppose the reached spectral multiplicities are uniformly bounded. Assume either full gradient rank somewhere or the transverse drift identity [TV1](../dcet22/post_transverse.md). Then the following are equivalent for each individual \(n\).

1. \(J(n)\) holds.
2. One comparison at spacing \(a\) in \(n\) coordinates realizes every order on some list of rank \(>n\) with exact complete cutoffs.
3. For every prescribed compact positive interval one comparison in \(n\) coordinates realizes every order for every time in the interval, with a common finite jump cap and exact complete cutoffs.
4. The whole-energy one-letter valence
\[
           B=\sup_\lambda\#\{\mu:\Pi_\mu A_p\Pi_\lambda\ne0
                                          \text{ for some }p\}
\]
is finite and \(n\ge e+1\).

In particular the least dimension from the uniform jump condition alone is \(e+1\) or infinity. The tests can be weak in the complementary spectrum, with no change of this least integer. This answers the need for the two auxiliary conditions in [DC](../dcet22/depth_compact.md) for this entire class. The positive conclusion applies to individually prescribed intervals. It does not assert convergence of the given microscopic systems to a common model.

## 2. Proof

We give the key finite-depth implication, including a verification of which spectral hypotheses are used. Put \(j=\lfloor N/2\rfloor\). Let \(W_l\) be the propagated smooth half spaces of [F](../dcet2/lead_frame.md), and \(U_N\) the Gram isometry on \(W_j\) deduced by pairing two halves. Its rows in symmetric counting coordinates are \(h_x\), with \(\langle 1,h_x\rangle=\sqrt{\pi_x}>0\). Even if one drops the complementary cutoffs, all identities used in this proof still hold. Indeed the Gram norms are obtained by joining two propagated halves after reversing the first string, so the middle gap contains at least two propagations. A nonempty composition prepended to the outermost propagation remains an allowed composition. A multiplication and a new propagation may be prepended to any shorter half. Reversibility therefore gives the two identities
\[
     P_\omega U_N=U_N K_\omega,\qquad
     P_\omega D_pU_N v=U_N K_\omega A_p v\quad(v\in W_{j-1})
\]
for every nonempty composition, using probability coordinates on the atomic side or their unitary counting-coordinate version. Here \(D_p\) multiplies by the transported observed letter and \(K_\omega\) is smooth heat at the sum of times. A single letter and its restricted action identify the given low isometry with the restriction of \(U_N\). No action on an extra eigenvector enters.

Let \(A\) be a common upper bound on the jump divided by \(a\), enlarged to at least one. Choose an integer \(l\) depending only on \(n,A\) with
\[
            \binom{l+n+1}{n+1}-1>(1+2Al)^n .
\]
At rank \(>n\) choose \(n+1\) independent times. Their sums of length one through \(l\) give at least the stated number of translates. For infinitely many times one may instead choose that many single steps. By packing, the radius-\(l\) support ball has at most \(K=\lfloor(1+2Al)^n\rfloor\) sites. Every heat translate of \(h_x\) by these sums lies in the span of its ball rows. The exponential Vandermonde rank, or Rolle's theorem, gives at most \(K\) distinct occupied energies. Every individual spectral projection of the row can be recovered in that same span. These conclusions require no numerical lower bound on the conditioning.

Write \(h_{x,k}=\Pi_{W_k}h_x\). Adjunction of the second identity, followed by the same scalar interpolation, gives
\[
        \Pi_{W_{k-1}} A_p\Pi_\lambda h_{x,k}\in
             \operatorname{span}\{h_{y,k-1}:y\in B_l(x)\}
                              \qquad(1\le k\le j).
\]
For a fixed \(\lambda\) the increasing union of the energy intersections reaches \(H_\lambda\) at a finite depth by finite dimensionality. Choose \(N\) so large that \(H_\lambda\subset W_{j-2}\). At most \(m=\sup_\mu\dim H_\mu\) projected rows at \(W_j\) span it. Their images under a particular letter meet at most \(m K^2\) energies by the displayed identity. Thus
\[
                              B\le b m K^2 ,                     \tag{J1}
\]
where \(b\) is the number of centered letters. The witness can change with \(\lambda\). This is a uniform count on the **given** spectral data.

Finally the common-unit and nested-partition argument [DF §§1,3](../dcet22/depth_lower.md) gives \(\sum_k \dim W_k/k^{n+1}<\infty\). Only the just established Gram identities, local projection and packing were used there. Each \(W_k\) contains all gradient expressions of cost at most \(k\) by the double commutator identity and heat reduction. In particular fixing \(e\) members with independent differentials, their monomials through degree \(k\) are linearly independent and lie in \(W_{c k}\) for a fixed \(c\). Hence the series diverges if \(n\le e\). We have proved \(1\Rightarrow4\) without a limiting atom, a reference time, a common magnitude bound or an estimate on the hidden spectrum.

By [QS](../dcet22/uv_shift.md) and [TV](../dcet22/post_transverse.md), statement 4 implies 3 in the minimum dimension, hence in any larger dimension by embedding the placement. Statement 3 implies 2 by selecting \(n+1\) independent times inside a nondegenerate interval. Statement 2 implies 1 by restriction. This proves J. \(\square\)
