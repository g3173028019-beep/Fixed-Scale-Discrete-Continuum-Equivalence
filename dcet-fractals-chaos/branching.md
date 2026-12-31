# What exact words force at every site

Let \(M\) be a closed connected smooth Riemannian manifold with probability volume. Write \(K=e^{-tL}\) for the heat step at one listed \(t>0\), \(L\ge0\). Use the [complete-band protocol](../dcet22/README.md) at all orders, with real orthonormal eigenletters \(1,f_1,\ldots,f_b\), transported marks \(1,g_1,\ldots,g_b\), and reversible transition \(P\) on sites of positive stationary masses \(\pi_x\). All positive powers are allowed in a gap. The results use one listed step even when many are available. Logs are natural.

## Every site has a full set of possible observations

**Theorem 1.** For each site \(x\), the vectors \(G(y)=(g_1(y),\ldots,g_b(y))\) with \(P(x,y)>0\) affinely span \(\mathbb R^b\). In particular every site has at least \(b+1\) distinct successor marks. Starting at any site, the number of distinct words of the next \(k\) marks is at least \((b+1)^k\).

Let \(W\) be the closed span of the propagated continuum words. The [Gram rule F1](../dcet2/lead_frame.md) gives a unital isometry \(U:W\to L^2(\pi)\) and
\[
  PU=UK,\qquad P M_{\widehat a} U=UK M_a,\qquad
  a=c_0+\sum_i c_i f_i,\quad \widehat a=c_0+\sum_i c_i g_i.
\]
Indeed joining two words across a positive middle gap gives their Gram matrix. The closed space reduces \(K\), and \(KM_a W\subset W\) gives \(M_a W\subset W\) by injectivity on \(W^\perp\).

Evaluation in the discrete space is bounded. Set \(w_x=U^*(\mathbf1_x/\pi_x)\). Taking the row of the second identity gives the equality in \(W\)
\[
                \sum_y P(x,y)\widehat a(y) w_y=a\,K w_x .
\]
The smooth function \(K w_x\) has integral one, so it is nonzero on some open set. If all successor marks satisfy \(\widehat a=0\), then \(a=0\) on that set. Polynomials in the differential operator \(L\) isolate each of the finitely many energy components of \(a\) there. Elliptic unique continuation makes each component zero everywhere. Thus all coefficients vanish. For the word count select \(b+1\) distinguishable successors at each node and decode at the first split. This is an application of [unique continuation for elliptic equations](https://laurentca.pages.math.cnrs.fr/pageweb/papiers/UCPApplications.pdf).

This local conclusion uses the product identities at arbitrary depth. For comparison the deterministic flip of a two-cycle has no strictly decaying positive eigenmode, while a reversible chain with a decaying mode can have completely deterministic rows. On the path of five sites, take the simple random walk, including mandatory returns at the endpoints. The mode \(\cos(\pi j/4)\), \(0\le j\le4\), has eigenvalue \(1/\sqrt2\). The endpoint rows violate Theorem 1.

## Recurrent symbolic dynamics at nearly the full branching rate

**Theorem 2.** Assume fixed separation \(a>0\) and jump cap \(Aa\) in \(\mathbb R^n\). Let \(\mathcal H\) be the compact support of the stationary vector-mark process in the one-sided product topology. For every \(x\) and \(k\) it contains a subsystem of \(\sigma^{2k}\), based at \(x\), conjugate to the full shift on \(M_k^2\) symbols, where
\[
                  M_k\ \ge\ \frac{(b+1)^k}{(1+2Ak)^n}.
\]
In particular \(h_{\rm top}(\sigma|\mathcal H)\ge\log(b+1)\). The same bound holds taking the supremum only over compact invariant subsystems built from finitely many sites.

Pick one path for each word in Theorem 1. The \(k\)-step endpoints lie in a ball containing at most \((1+2Ak)^n\) sites by packing disjoint radius-\(a/2\) balls. Choose an endpoint \(z\) common to at least \(M_k\) words, taking the largest class. With both endpoints fixed their interiors distinguish them. Travel from \(x\) to \(z\) by one choice and return by the reverse of any choice. Detailed balance allows every return. Both indices are decoded from the interior marks of the two halves. Concatenation gives a continuous bijection from a compact full shift to its image, and every finite prefix has positive stationary probability. Include the \(2k\) phases to obtain a compact invariant set for \(\sigma\). The separated words on its finite alphabet give entropy at least \(\log M_k/k\). Letting the block length grow proves the claim with \(a\) fixed.

For first disagreement distance \(q^j\), \(0<q<1\), each such coded Cantor set has dimension \(\log M_k/(k|\log q|)\) when \(M_k>1\). The first possible disagreements within a block differ by at most \(2k-1\) positions, so the coding is bi-Lipschitz for block scale \(q^{2k}\). The cylinder and uniform-mass proof in the [first note](research-note.md) applies. On the square four-torus the first complete band has eight centered letters. This gives \(\log 9\) nats per step and a supremal dimension at least \(\log 9/|\log q|\). The word length can grow at any fixed spacing.

## A common threshold with a continuum lower bound

**Theorem 3.** Let \(f\) be any normalized real centered eigenletter, \(g=Uf\), \(\rho=e^{-t\lambda}\), and \(C_t=\langle f^2,K f^2\rangle\). In every realization the binary process \(Y_j=\mathbf1_{\{g(X_j)>0\}}\) satisfies
\[
                 h(Y)\ \ge\ \frac{(1-\rho^2)\rho^2}{2C_t}>0 .
\]
Only four letters, their allowed gaps, and the given band action are needed.

Indeed \(Pg=\rho g\) and \(Pg^2=UK f^2\). Also \(\langle g^2,Pg^2\rangle=C_t\), by inserting an additional outer letter at each end with a one-step gap, using reversibility, and canceling \(\rho^2\) on both sides. Equivalently this follows from the observed four-letter word with all three gaps equal to \(t\). Conditional Jensen gives \(\rho^2 g^2\le Pg^2\). Thus
\[
  \mathbb E g^4\le C_t/\rho^2,\qquad
  \mathbb E |g|\ge1/\sqrt{\mathbb E g^4}\ge\rho/\sqrt{C_t},
\]
where interpolation uses \(\mathbb E g^2=1\). Put \(v=\mathbf1_{\{g>0\}}\). The Markov property and conditioning further on the last hidden site give
\[
  h(Y)\ge \mathbb E H_{\rm bin}(Pv)
      \ge 2\langle v,(I-P^2)v\rangle
      \ge 2(1-\rho^2)\langle v,g\rangle^2 .
\]
Here \(H_{\rm bin}(p)\ge2p(1-p)\), and the last bound uses self-adjoint contractivity. Since \(\langle v,g\rangle=\mathbb E|g|/2\), the claim follows. For \(f=\sqrt2\cos x_1\) on a square torus of period \(2\pi\), \(C_t=1+\rho^4/2\).

The sign law can depend on the comparison. The lower bound and threshold are common. With the complete cutoff, the eigenvalue one is simple, so the stationary chain and its sign factor are ergodic. In the first-disagreement metric the sign law is exact dimensional with dimension \(h(Y)/|\log q|\), by the cylinder form of the [Shannon–McMillan–Breiman theorem](https://www.stat.berkeley.edu/users/aldous/205B/chewi_notes.pdf). This is a positive lower bound for typical histories alongside the stronger topological conclusion about the support.
