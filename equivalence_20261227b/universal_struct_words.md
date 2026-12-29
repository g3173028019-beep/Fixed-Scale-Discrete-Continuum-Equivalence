# An exact Euclidean criterion using only graded word moments

27 December 2026. The [conditional-rank criterion](universal_struct.md) uses products of arbitrary conditional observables. The present version needs only scalar moments on a free word algebra. Its main rigidity assertion is that the Hilbert space reconstructed from these moments becomes the **entire** weighted site space. No atomicity, cyclicity of the commutative part, vertex set, averaging kernel, or site identification is put into the hypotheses.

Use the real band data and comparison of [Section 1 of the conditional-rank chapter](universal_struct.md). The stationary eigenvalue is simple and the remainder of the spectrum is bounded above by \(r<1\) as a consequence of the specified complete finite band. For smooth positive-step heat data this is automatic on the smooth side. The result below applies to abstract positive-gap data as well.

## 1. The test

Let \(\Gamma\) be a finitely generated abelian group. It is enough to use \(\Gamma=\mathbb Z^n\) in testing a given integer dimension \(n\ge1\). Take a finite alphabet \(I\) with involution \(h\mapsto\bar h\) and assigned degrees \(\partial h\in\Gamma\), \(\partial\bar h=-\partial h\). Assume the degrees generate \(\Gamma\), allowing unused symbols. For the dimension test the alphabet and degrees are existential. They amount to a finite list of additive relations, with no assignment to sites.

Take the real unital free star algebra on symbols
\[
        G_i^*=G_i\ (1\le i\le m),\qquad S_h^*=S_{\bar h}\ (h\in I),
                \qquad G_0=1,\qquad P=\sum_{h\in I} S_h .
\]
Extend the degrees additively, giving each \(G_i\) degree zero. Call a word balanced if its total degree is zero. A pure transition word contains only \(S\)-symbols. Write \(\mathscr D\) for the linear span of the balanced words. These are fixed syntactic notions before any representation.

Seek real numbers \(\varphi(W)\) indexed by all finite words, extended linearly, and a finite integer bound \(M\). Write \(\|a\|_\varphi^2=\varphi(a^*a)\), with no definiteness assumed. Require the following conditions.

1. The functional satisfies \(\varphi(1)=1\), \(\varphi(W^*)=\varphi(W)\), \(\|a\|_\varphi^2\ge0\), and
   \[
       \|G_i a\|_\varphi^2\le M^2\|a\|_\varphi^2,\qquad
       \|S_h a\|_\varphi^2\le\|a\|_\varphi^2,\qquad
       \|P a\|_\varphi^2\le\|a\|_\varphi^2                         \tag{W1}
   \]
   for all polynomials \(a\). Require \(\|P-1\|_\varphi=0\), \(\|PG_i-b_i G_i\|_\varphi=0\), and \(\varphi(G_iG_j)=\delta_{ij}\). Match every prescribed tensor by
   \[
           \varphi(G_{i_0}P^{k_1}G_{i_1}\cdots P^{k_l}G_{i_l})=c .
   \]
   Hidden products and colored moments are unknown.
2. Impose the complete cutoff on the entire word space:
   \[
       \varphi(a^*Pa)\le\beta\|a\|_\varphi^2+
                         \sum_{i=0}^m (b_i-\beta)\varphi(G_i a)^2,
                                                                    \tag{W2}
   \]
   together with the endpoint test
   \[
     \inf_{N\ge1}\left(
          \|p_N(P)W\|_\varphi^2
              -\sum_{i=0}^m p_N(b_i)^2\varphi(G_iW)^2\right)=0,
             \qquad p_N(t)=((1+t)/(1+\beta))^N                     \tag{W3}
   \]
   for every word \(W\). A prescribed complementary upper bound \(\gamma<\beta\) instead uses (W2) with \(\gamma\) and omits (W3). If operator positivity is part of the comparison, add \(\varphi(a^*Pa)\ge0\).
3. For each balanced word \(D\), and every polynomial \(a\), require
   \[
                 \|(D-D^*)a\|_\varphi^2=0 .
                                                                    \tag{W4}
   \]
   When \(D\) is a pure balanced transition word require also \(\varphi(a^* D a)\ge0\).
4. For every pure transition word \(W\), including those of nonzero degree, and every balanced polynomial \(d\in\mathscr D\), require
   \[
                           \varphi(d^*d W)\ge0 .                  \tag{W5}
   \]

The conditions are scalar equalities and inequalities on moments, all of degree at most two in those moments. Testing polynomials with rational coefficients suffices. As in [Theorem F](universal_struct.md), a common endpoint schedule converts these conditions to a hierarchy of finite linear feasibility problems. The needed moment bounds are \(|\varphi(W)|\le M^{\# G\text{ in }W}\) by (W1) and Cauchy–Schwarz.

**Theorem W.** A separated bounded-jump Euclidean comparison exists in dimension \(n\) if and only if (W1)–(W5), including the band and tensor conditions, hold for some finite alphabet graded by \(\mathbb Z^n\). Equivalently the least dimension is
\[
             \min_{\text{qualifying extensions}}
                   \max(1,\operatorname{rank}_{\mathbb Z}\Gamma),
                                                                    \tag{W6}
\]
where torsion in \(\Gamma\) is allowed and the empty minimum is infinity. Here rank is the free rank. At any fixed extension the proof recovers a connected countable support, a probability at each vertex and all its labeled transitions canonically up to relabeling. The extension itself need not be unique.

**Necessity.** From an injective integer placement with bounded jumps, label each allowed ordered pair by its displacement \(h\). Use the finitely many corresponding transitions \(S_h\), with \(\bar h=-h\), and the actual multiplication operators \(G_i\). Add unused letters if necessary. A positive subtransition is a contraction because \(|S_h u|\le P|u|\) pointwise, and reversibility gives its stated adjoint. A balanced word acts diagonally, since its endpoints have equal position. For a pure transition word the entries are nonnegative. Thus (W4) holds and \(d^*d\) is a nonnegative diagonal operator, giving (W5) in the vector state of the constant function. The remaining conditions follow from the comparison, with (W3) by spectral calculus.

## 2. A commutative algebra and its partial maps

Use the Hilbert completion of the word space in \(\|\cdot\|_\varphi\), modulo null vectors, with cyclic vector \(\Omega=[1]\). The symbols act by left multiplication, bounded with the specified adjoints by (W1). Write the same letters for the resulting operators. Condition (W2) gives the upper bound \(\beta\) off the span of \(G_i\Omega\), and (W3) rules out any additional vector exactly at \(\beta\) as in the [reconstruction lemma](universal_struct.md). In particular \(P\Omega=\Omega\) is simple, and
\[
         P\big|_{\Omega^\perp}\le r I,\qquad
           r=\max(\{\beta\}\cup\{b_i:i>0\})<1 .                   \tag{W7}
\]
This cyclic representation is irreducible in the following sense. Any bounded operator commuting with all the symbols maps \(\Omega\) into its simple eigenline, so it is a scalar on the dense cyclic span.

By (W4) every balanced word is self-adjoint as an operator. The product of any two is again a balanced word, hence they commute. Their closed real algebra identifies with \(C(X,\mathbb R)\) for a compact metrizable spectrum \(X\) by the joint spectral theorem. Write \(\mu\) for the probability defined on this algebra by \(\Omega\). At this stage the measure need not have full support and the closed subspace \(\mathcal H_0=\overline{\mathscr D\Omega}\simeq L^2(X,\mu)\) may be smaller than the full Hilbert space. In particular one must not assume that a path expectation in this subspace equals the corresponding expectation in the original representation.

For each pure word \(W\) put \(D_W=WW^*\in C(X)\). Whenever \(D_W(x)>0\), define \(T_W x\) by
\[
                      f(T_W x)=\frac{(W f W^*)(x)}{D_W(x)}
                                      \qquad(f\in C(X)).           \tag{W8}
\]
This is a character. Indeed \(W f W^*\) belongs to the balanced algebra, and
\[
       (W f W^*)(W g W^*)= D_W\,W(fg)W^*
\]
because \(W^*W\) commutes with \(f,g\). The formula defines a continuous map on its open domain. One has
\[
       D_{W V}(x)=D_W(x)D_V(T_W x),\qquad
                       T_{W V}x=T_V(T_W x)                      \tag{W9}
\]
when the respective domains apply. The map \(T_{W^*}\) inverts \(T_W\), since \(D_{W^*}(T_W x)=D_W(x)\) and a balanced word induces the identity wherever defined.

If \(W,V\) have the same degree and both start at \(x\), their endpoints agree. At \(y=T_W x\), the word \(W^*V\) is defined by (W9) and has degree zero. Hence \(T_V x=T_{W^*V} y=y\). Thus the possible endpoints after at most \(k\) letters, including the starting character, number at most \(C(1+k)^{\operatorname{rank}\Gamma}\). This is the word-span restriction used here. It follows from balanced commutativity and the finite generating list without identifying \(X\) with sites.

## 3. An atom before cyclicity is known

Let \(Q_0\) project onto \(\mathcal H_0\). On \(L^2(X,\mu)\) put \(p_h=Q_0 S_h\Omega\). Condition (W5) for single letters implies \(p_h\ge0\) almost everywhere by testing squares of uniformly dense continuous functions. Their sum is one. On continuous \(f\) the compression of \(S_h\) satisfies
\[
             Q_0 S_h(f\Omega)(x)=p_h(x) f(T_{S_h} x)             \tag{W10}
\]
almost everywhere, taking zero off the domain. To check this, \(Q_0\) commutes with the balanced algebra and
\[
            D_{S_h} S_h f=(S_h f S_h^*) S_h .
\]
Apply both sides to \(\Omega\), project and divide on the positive domain. The spectral projection of \(D_{S_h}\) at zero kills the range of \(S_h\), proving the assertion elsewhere. Choose measurable versions of the \(p_h\) and use a holding row on any exceptional null set.

Equation (W10) identifies \(Q_0 P|_{\mathcal H_0}\) with a reversible stochastic kernel for \(\mu\), by self-adjointness and preservation of the unit on the compression. Its adjoint identities on continuous functions suffice for equality of the two-point measures. Stationarity then permits all subsequent transitions to avoid the exceptional null set for almost every start, and (W9) gives the uniform polynomial bound on their support sizes. Its upper bound off constants is at most \(r<1\) by (W7). The Chebyshev partition proof of [Lemma R1](universal_struct.md) uses only measurable kernels and these bounds. It gives an atom \(o\) of \(\mu\). No assertion about preservation of the original words under this compression is needed.

## 4. Exact transport on a countable orbit

For \(x\in X\) let \(\mathcal H_x\) be the joint eigenspace on which all \(f\in C(X)\) act by \(f(x)\). These eigenspaces are orthogonal at distinct points. In particular \(\mathcal H_o\ne0\) since \(\mu(\{o\})>0\). Use the partial maps (W8) to form the orbit \(\mathcal O\) of \(o\), including all words of positive \(D_W(o)\). For \(y=T_W x\) the restriction
\[
         U_W(x)=D_W(x)^{-1/2} W\big|_{\mathcal H_y}:
                             \mathcal H_y\longrightarrow\mathcal H_x
                                                                    \tag{W11}
\]
is an orthogonal isomorphism. In fact \(W^*\) takes \(\mathcal H_x\) into \(\mathcal H_y\) by the identity \(D_W W f=(W f W^*)W\) and its adjoint. On the former space \(WW^*=D_W(x)I\), and on the latter \(W^*W=D_{W^*}(y)I=D_W(x)I\). If the domain is absent the corresponding adjoint kills that eigenspace. Thus the sum over \(\mathcal O\) is nonzero and reducing for every symbol. By irreducibility it is the whole Hilbert space. The orbit is countable and all its fibers are nonzero.

The normalized maps compose according to (W9), and reversal gives their inverses. For \(W,V\) of the same degree defined at \(x\), equality of endpoints was already proved. The balanced operator \(WV^*\) on \(\mathcal H_x\) equals
\[
                  \sqrt{D_W(x)D_V(x)}\,U_W(x)U_V(x)^* .
\]
It is a nonnegative scalar by the pure-word part of (W4). Orthogonality forces \(U_W(x)=U_V(x)\). The normalized transport therefore depends only on the starting character and the degree.

The loop degrees at \(o\) form a subgroup \(L\le\Gamma\). The normalized maps of these loops give an orthogonal representation \(\rho\) of \(L\) on \(\mathcal H_o\). Identify \(\mathcal H_x\) with \(\mathcal H_o\) by the transport of one chosen path from \(o\) to \(x\). Under this identification every edge transport is the representation of a loop degree, by concatenating the chosen initial path, the edge and the reversed chosen final path. Since \(L\) is abelian, the operator acting by the same \(\rho(l)\) on every identified fiber commutes with every edge and all diagonal symbols. Irreducibility forces it to be scalar, hence \(+I\) or \(-I\).

The sign is \(+I\). For any loop word \(W\) at \(o\), (W5) and uniform density extend \(\langle\Omega,d^2 W\Omega\rangle\ge0\) to every continuous real \(d\). Approximate the indicator of \(\{o\}\) by continuous functions in \([0,1]\) converging pointwise, and use strong convergence on the countable direct sum. This gives
\[
             0\le \langle \Omega_o,W\Omega_o\rangle
                    =\sqrt{D_W(o)}\,
                         \langle \Omega_o,\rho(\partial W)\Omega_o\rangle .
\]
Here \(\Omega_o\) is the nonzero projection of \(\Omega\) at \(o\). Thus every loop acts trivially. All edge transports in the chosen identifications are identities. The symbols now act by scalar matrices on the orbit tensor the identity on the common fiber. The commutant would contain every common fiber endomorphism. Irreducibility therefore forces **each fiber to have dimension one**.

## 5. The probabilities and bounds

In counting coordinates on \(\mathcal O\), each \(S_h\) has a nonnegative entry \(\sqrt{D_{S_h}(x)}\) at its unique target when defined, and is zero in the other rows. Their sum \(P\) is symmetric with connected support. Since \(\Omega\) is a real unit eigenvector of eigenvalue one, entrywise nonnegativity gives
\[
                 \langle|\Omega|,P|\Omega|\rangle\ge1.
\]
Contractivity forces equality, hence \(P|\Omega|=|\Omega|\) by the spectral theorem. Simplicity and connectedness allow the choice \(\Omega(x)>0\) everywhere. To see strictness, a zero would force zeros at every positive neighbor by the eigenvector equation. In particular the balanced algebra is now cyclic, since its continuous functions are dense in \(L^2(\mathcal O,\Omega^2)\).

Set \(w_x=\Omega(x)^2\) and \(P_{xy}^{\rm prob}=P_{xy}\Omega(y)/\Omega(x)\). This is a reversible stochastic matrix with probability masses \(w_x\). The \(G_i\) are bounded real diagonals. The change of coordinates is unitary, so the full representation, all tensors and the entire spectral cutoff agree. The only compression used in the proof was to force one atom.

As in the proof of [the additive return criterion](universal_struct.md), the orbit injects into \(\Gamma/L\) by displacement of a path from \(o\), modulo loops. The value is independent of path by reversal. Equality of cosets allows precomposition by a loop so that two paths have the same degree, hence the same endpoint by (W9). Edges have finitely many displacement classes. The structure theorem for finitely generated abelian groups and a finite residue block for the torsion coordinate give the required separated Euclidean placement. This proves Theorem W. \(\square\)

## 6. Uniqueness at a fixed extension

The balanced algebra recovers the atoms intrinsically as the joint eigencharacters in the word representation. Its labeled coefficients and the cyclic vector then recover the stationary probabilities and colored steps. In particular the preceding construction is independent of auxiliary choices of identifications up to a bijection of these atoms.

For an actual injective placement in \(\mathbb Z^n\) with the actual increment of every ordered edge as its color, the word representation obtained by restricting to its cyclic span is already the whole site space. To check this directly, suppose two sites \(x,y\) agree on all balanced diagonal words. Every path \(W\) from \(x\) then occurs from \(y\) by the test \(WW^*\). The squared counting weight of the path is the same. Taking ratios for consecutive prefixes proves equality of the counting weights of each corresponding edge. Equality of \(W G_i W^*\) gives the probe values at corresponding endpoints. Connectedness and reversal imply that translation by \(y-x\) maps the entire placed set bijectively to itself, preserving the symmetric counting transition. Its translation operator fixes the strictly positive normalized stationary eigenvector by simplicity. A nonzero translation has infinite orbits, inconsistent with the square summability of that vector. Thus \(x=y\). The balanced diagonal functions separate sites. Their compact joint spectrum therefore carries the stationary measure as distinct positive atoms, so their span on the stationary vector is dense.

Consequently two actual placements with the same graded moment extension and the same increment labels agree up to the site bijection and translation. There can be many different extensions of the uncolored data. For a minimum-rank free grading on data with infinite reached dimension, the loop subgroup must vanish. A nonzero subgroup of a free abelian group would reduce the free rank after quotienting. In rank one it would give a finite orbit, impossible in infinite reached dimension. Thus a minimal free grading already recovers literal integer increments up to translation.

The criterion involves free choices of finite additive labels and an extension of moments. It does not require a prescribed stochastic graph, a correspondence with continuum points, or a limit of time or spacing. Its main distinction from a test of ordinary word ranks alone is the exact compatibility of the commuting balanced words and the signed adjoints with the positive path inequalities.
