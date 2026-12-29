# NA. Positive realizations on nilpotent carriers

## 1. Which supports are covered

Consider the all-order protocol on a finite flat quotient band of positive visible rank \(d\), as in [NQ](nil_quotient.md). Covering tori themselves are included. A support class means a quasi-isometry class of bounded-degree graphs. If that class contains an infinite connected locally finite vertex-transitive graph \(Y\) of polynomial growth, use its model by a torsion-free finitely generated nilpotent lattice \(G\) from [PT](../dcet2/placement_transitive.md). Write \(Q\) for its polynomial growth degree and \(h\) for its Hirsch length. The rank of the center is denoted by \(z\). The prescribed time data can be one positive step, a finite list or any subset of a fixed compact interval of strictly positive times.

**Theorem NA.** The existence of the complete comparison in this class requires \(Q\ge d+1\). It is sufficient that one of the following hold.

* \(G\) contains a subgroup \(\mathbb Z^{d+1}\).
* \(d\ge2\) and \(G\) contains a subgroup isomorphic to \(\mathbb H_3(\mathbb Z)\times\mathbb Z^{d-2}\).
* \(G\) is nonabelian and \(z\ge d-1\).
* \(d\ge2\) and \(h\ge d+1+(d-2)(d-1)/2\).

The first two sufficient conditions apply to arbitrary finitely generated target groups. No undistortion of the indicated subgroup is required. The support can be a finite blow-up of a fixed graph power of \(Y\), itself transitive. The constructed comparison has a common positive floor on all positive entries, commuting positive semidefinite reversible steps and full cutoffs.

**Consequences.** At visible ranks one and two this is a complete classification of the infinite transitive polynomial-growth classes. Exactly \(Q\ge d+1\) works. This includes every complete band of visible rank two on a higher-dimensional flat quotient. At rank three, Hirsch length at least five suffices. At rank four, Hirsch length at least eight suffices, as does a center of rank at least three in the nonabelian case. At \(d=4\) a nonabelian target with \(Q=h+1\) has a simple criterion for this construction, given in Section 4. The nine-function first flat four-torus band still has a critical open transitive case at \(Q=5\).

The necessity is the growth restriction \(Q\ge d+1\) because bounded-degree supports of exact torus words cannot have uniform ball bound \(O(R^d)\), by [Q](../dimensions_20261227/duality_max_quotients.md), already for a single step. The exact placement dimension of any support constructed in a transitive class is \(Q\) in the virtually abelian case and \(Q+1\) in the nonabelian case by PT. Reversibility and positive recurrence are requirements on the transition probabilities. Vertex transitivity applies to the union support.

## 2. Subgroup construction

Recall the cell condition of [PT2](../dcet2/placement_transitive.md). There are maps \(F_u:Y\to Y\), \(u\in\mathbb N_0^d\), with
\[
   F_0(x)=x,\qquad
   d_Y(F_u(x),F_v(x))\le C \quad(\|u-v\|_\infty\le1),\qquad
   \#\{u:y\in F_u(Y)\}\le C .                                    \tag{NA1}
\]
The Euclidean case on \(\mathbb Z^{d+1}\) follows from [GM](../dimensions_20261227/growth_max.md), using the slot projection of [GU §2](../dimensions_20261227/growth_max_uniform.md) to make the head the identity. On \(\mathbb H_3(\mathbb Z)\times\mathbb Z^{d-2}\) use PT2 with \(Q=d+2\). For any subgroup \(H\le G\) supporting (NA1), choose left coset representatives and set
\[
                        F_u^G(a x)=a F_u^H(x),\qquad x\in H .
\]
Distinct cosets stay disjoint. Bounded jumps transfer because a homomorphism from a finitely generated subgroup equipped with its own word metric into \(G\) is Lipschitz. This proves the first two sufficiency criteria. If \(G,Y\) are quasi-isometric with coarse inverses \(q:G\to Y\), \(r:Y\to G\), put \(F_u^Y=qF_u^G r\) for \(u\ne0\) and \(F_0^Y=\operatorname{id}\). Bounded jumps follow also on the head edges since \(qr\) is at bounded distance from the identity. The type multiplicity bound follows from bounded fibers of \(q\) by bounded geometry. Thus (NA1) is invariant under quasi-isometry.

For clarity, these maps give positive incidence tests without any common-point hypothesis in the ultimate comparison. Use the root motion \(B\) of [PR1](../dcet2/placement_realizations.md) in symmetric counting coordinates with stationary probability \(\mu\). It has a gap and a positive probability floor including loops. Put \(\sigma_u^2=(F_u)_*\mu\). A uniformly local probability coupling between adjacent labels is given by the two pushforward variables of the same \(\mu\)-sample. Dividing each coupling entry by the product of the corresponding square-root margins gives a nonnegative matrix satisfying (NI1), of norm at most one by conditional Jensen. On the required jumps a fixed power of \(B\) has a positive entrywise floor by reversibility and the probability floor. Thus (NI2) follows with a constant independent of the type. Apply NI and NQ. This proves the stated support and positivity properties.



## 3. Obtaining a useful subgroup

Let \(G\) be finitely generated, nilpotent and torsion-free. Its center \(Z\) is free abelian of finite rank \(z\), with \(z\ge1\) unless \(G\) is trivial. If \(G\) is nonabelian, choose \(x\notin Z\) with \([x,G]\subset Z\). Indeed any noncentral member of the penultimate nonzero term of the lower central series with a nontrivial commutator works. Choose \(y\) with \(a=[x,y]\ne1\). Then \(a\) has infinite order and \(\langle x,y\rangle\) is an integral Heisenberg subgroup. The normal form \(x^i y^j a^k\) is unique since a relation would have commutators with \(x,y\) giving \(a^{\pm j}=a^{\pm i}=1\), and finally \(a^k=1\). Moreover this subgroup meets \(Z\) precisely in \(\langle a\rangle\). If \(z\ge d-1\) and \(d\ge2\), choose \(d-2\) further central elements independent of \(a\). They yield the required direct product. For \(d=1\), use \(\langle x,a\rangle\cong\mathbb Z^2\).

For the Hirsch-length bound, if \(G\) is abelian then \(G\cong\mathbb Z^h\). Otherwise suppose \(z<d-1\). The centralizer \(G'=C_G(x)\) is the kernel of the homomorphism \(g\mapsto[x,g]\) into \(Z\), since all these commutators are central. The rank drop in passing from \(G\) to \(G'\) is at most \(z\). Indeed the quotient is free abelian of rank at most \(z\), and Hirsch length is additive here by refining an abelian subnormal series of \(G'\) and adjoining the quotient series. Nilpotent subgroups are finitely generated by intersecting with the lower central series, whose factors are finitely generated abelian. The center of \(G'\) contains \(Z\) and \(x\) independently, since a nonzero power of \(x\) in \(Z\) would commute with \(y\), which would make the corresponding power of \(a\) trivial. Thus each centralizer step increases the center rank by at least one. Stop when the group becomes abelian or the center rank reaches \(d-1\). The total rank loss is bounded by
\[
                    \sum_{i=z}^{d-2} i\le(d-2)(d-1)/2 .
\]
A sharper version of the last hypothesis of NA therefore only needs \(h\ge d+1+\sum_{i=z}^{d-2}i\), using the empty sum as zero. The terminal group contains one of the indicated subgroups by the first part. These arguments apply to any occurrence of a suitable intermediate subgroup, regardless of the ambient center rank.

For clarity about small visible ranks, \(Q\ge2\) excludes the trivial or cyclic lattice. The remaining abelian cases contain \(\mathbb Z^2\), and every nonabelian case contains the Heisenberg subgroup above. For \(d=2\), \(Q\ge3\) suffices by the identical dichotomy with \(\mathbb Z^3\) or \(\mathbb H_3(\mathbb Z)\). If one also asks for a finite separated Euclidean placement, a transitive graph of superpolynomial growth is impossible by packing, so the transitive support classification at these two ranks exhausts the finite-dimensional possibilities. \(\square\)

## 4. One central commutator direction

For a nonabelian torsion-free nilpotent lattice with \(Q=h+1\), the weighted rank formula forces step two and a cyclic commutator. The rational horizontal quotient \(V=(G/[G,G])\otimes\mathbb Q\) has dimension \(h-1\), and the alternating commutator form with values in \([G,G]\otimes\mathbb Q\cong\mathbb Q\) has rank \(2k\ge2\). Let \(d\ge2\).

**Proposition NA2.** At \(d\le h-k\), the cell construction works. For \(d>h-k\), neither of the two subgroups used in Section 2 can occur.

Indeed take a rational symplectic basis on a complement of the radical and a basis of the radical. Use one symplectic pair and a single vector from each remaining pair, together with the radical basis. Lift suitable integer multiples to \(G\). Distinct horizontal classes are independent and all commutators vanish except that of the first pair. This supplies \(\mathbb H_3(\mathbb Z)\times\mathbb Z^{h-k-2}\), after using the first commutator as the central generator. Conversely an abelian subgroup projects to an isotropic space, of dimension at most \(\dim V-k\), and contributes at most one more dimension from the cyclic commutator subgroup. Its rank is at most \(h-k\). Each candidate subgroup for visible rank \(d\) contains an abelian subgroup of rank at least \(d\), proving the last assertion. \(\square\)

In particular, if \(d=4\) and \(Q=h+1\), then \(h\ge6\) always suffices since \(k\le\lfloor(h-1)/2\rfloor\). At \(h=5\), \(k=1\) also suffices. The subgroup argument leaves \(k=2\) at \(h=5\) and \(k=1\) at \(h=4\) untreated. The case \(Q\le4\) is excluded by the general torus lower bound. A failure of this subgroup test alone is not an impossibility result for arbitrary signed incidence transports.

## 5. Other smooth sources carried by these same graphs

Let \(M\) instead be a smooth source of the kind in [D](../dimensions_20261227/duality_max.md), with real orthonormal smooth eigenbasis \(\phi_i\), complete finite band, positive heat minimum on a compact positive interval and
\(\sum_i e^{-t_0\lambda_i/2}\|\phi_i\|_\infty^2<\infty\).
Assume a labeling \(\nu(i)\in\mathbb N_0^d\) of uniformly bounded point multiplicity with bounded label variation across nonzero triples having one observed letter. Any support passing NI with **uniform** bound \(|R_{v,u}|\le C B^D\) works for this source. Indeed Section 3 of [NI](nil_incidence.md) applies with \(\nu\) as in [NQ Section 5](nil_quotient.md). In this case the bound (NI5) is independent of label size. Take the core \(h_i=\|\nu(i)\|_\infty\le H\) containing all observed labels. By summability choose \(H\) large enough to absorb the high tail and the complementary norm. Every fixed low energy consists of finitely many indices and lies in the core for sufficiently large \(H\), so no estimate relating energy to label is needed. Complete the conditional moment proof as in [S](../dcet2/lead_spectral.md). Here the outcome count can be padded uniformly by splitting masses. No uniform probability floor on such arbitrary cubatures is asserted. This proves the conclusion in particular for the supports constructed by (NA1).

If only (NI2) is available, the same conclusion holds with the additional bound
\[
                   \|\nu(i)\|_\infty\le C(1+\sqrt{\lambda_i}).
\]
Indeed choose \(T\) in (NI7) large enough that the cost in (NI5) is absorbed by at most one half of the heat exponent. The remaining tail is summable by the assumed hypothesis. In particular the bounded-label spherical, real projective and complex projective examples of D apply. Their labels are bounded by a constant times the sum of the harmonic degrees plus one, and the energies dominate the sum of their squares with fixed radii. For a finite product use the product labeling when it has the required dimension. These are sufficient conditions for transferring the support. The general necessity for arbitrary smooth sources is separate from the exact rank statement for flat bands.
