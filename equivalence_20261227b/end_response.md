# Audit and stronger propagation estimates for the heat response family

**Finding.** I find no blocking defect in [RAP and RAR](focus_torus_algebra_response.md) or [IHR](focus_torus_algebra_irrational.md). Two stronger consequences hold. For a single family of reached rows, all but countably many heat times have full-order residual rank at **every finite propagation scale**, with no polynomial growth hypothesis. For any *specified* irrational time the single-response estimate in dimensions \(13,14,15\) on the four-torus improves to arbitrary finite propagation, a small multiple of \(R^4\), and a small multiple of \(R^2\), respectively. The latter estimate extends to rationals of large denominator. The two arguments can be combined to test all qualifying times with at most two spatial roots per scale. No continuity of the attempted microscopic matrices in the time variable is used.

These are unconditional statements about attempted additional responses on any one comparison. A fixed positive-gap record alone does not require that another time be exactly realizable with any finite propagation. Hence this does not raise the single-step spatial minimum by itself.

## 1. Audit of the supplied arguments

I use \(m=3d+1\), \(U(p)=e^{-Q(p)}\), \(X^w(p)=e^{2D(p,w)}\), \(T_v h(p)=h(p-v)\), and \(h_y=J^*(\mathbf1_y/\pi_y)\). The compact-error and bounded-degree hypotheses are those of [KF](../dimensions_20261227/kernel_freedom.md).

**RAP, the diagonal and shifted tests.** The pointwise normalization estimate follows by expanding \((1-|g_\nu|^2)a\) into \(a-\bar g_\nu b+\bar g_\nu(b-g_\nu a)\), and is valid at zeros. Thus a prescribed finite set of simultaneous nonvanishings follows from telescoping modulus-one representatives and the union bound. The contribution of finitely many forbidden sites tends to zero because each fixed row is square summable. The integer direction in the evaluation argument can be taken nonzero even for a singleton exponent set. Exponential dominance along a ray kills each polynomial coefficient in turn, still after excluding finitely many slices \(D(a,p)=c\). The translated lists preserve the full polynomial box by triangular binomial changes of basis. Strict rearrangement separates the blocks of distinct time exponents, and the leading coefficient is a product of their nonzero evaluation determinants, with the indicated within-block row factors.

I checked the extension against KF §§2–5. The ordinary-coordinate ring remains a domain under the shift automorphisms, and both common-multiple estimates survive since translating polynomials increases none of their separate degrees. The \(U\)-conjugation fixes the polynomial part and does not change the removed \(X_i\)-degree of other shifts. The removed shift translates the polynomial variable and leaves the largest central degree intact on the coefficient ring. Thus the \(jb\) increment in (KF5) is unchanged. In particular invertibility of the extreme recurrence terms, upper and lower estimates at normalized series levels and the contradiction from the fixed power \(U^{2C+1}\) use the original bounds. Bounded degree is needed to retain finitely many summands at that fixed power in the ultrapower, including the exclusion of all exceptional sites in the tested neighborhoods.

**RAP, translates and the extra hypothesis.** With the stated order of application, the two flanking words yield
\[
 U^M X^{(M+k)v}T_{-v}\,(U^k F)\,U^M T_v
      = e^{-(M+k)Q(v)}U^{2M+k}F(p+v).
\]
Both flanks lie in the positive cone for sufficiently large fixed \(M\). The signs of the change in central weight and the translate are consistent. The Jacobian argument for \(d\) independent translates is valid. If a nonzero real vector annihilates all integer gradients, clearing the denominator makes the directional derivative polynomial vanish identically. Translation invariance along its line follows as a rational identity, and integer returns to that line contradict decay at a regular nonzero lattice value. The shifted quadratic gradients span by positive definiteness. Clearing a common denominator in the finite rank tests preserves nontriviality by algebraic independence. In the covariance application \(J^*B_0=U C U J^*+J^*B_0(I-JJ^*)\), and a fixed finite-rank perturbation of the diagonal response costs at most that rank on any finite site family. No reduction assumption follows merely from positive-gap matching.

**RAR.** After the first erroneous use of \(A\), the exact remaining prefix acts on its residual. Each such term belongs to a translate of \(\mathcal E'\) by a monomial in the commuting \(G_i\). The bound \(K(L+H)\le R\) is achievable after choosing \(D\), also when \(\theta=0\). Grouping by the new total \(U\)-exponent is essential and correct. At fixed new triple, \(\beta\) recovers the old triple, so the polynomial-clearing argument retains independence. This gives the stated table and the claimed residual quantifiers.

**IHR.** The diagonal test uses distinct real frequencies and distinct real heat exponents within finite lists. Rational independence ensures the required injectivity on the formal integer coordinates. With \(U_0\) the only series variable, the other \(U_i\) contribute only their own \(X_i\)-variables to conjugation, leaving the secondary degree in \(X_0^{e_j}\) unaffected. The box and Ore arguments and both series-degree estimates of KF apply. For the ordered products the shift to the left of \(U_i^t\) is \(c_{ij\ell}t e_j\), hence its extra weight is \(c_{ij\ell}t^2 e_j\). Zero net shifts give addition of the extra lists. The descending order from the left yields the convergent geometric sum \(\sum_{\ell<J}2^\ell 2^{q(J-\ell)}=O(2^{qJ})\). The original right factors give independent products without changing those lists. The residual expansion and the order of choices of \(D_*,\epsilon,R\) therefore give (I1), including \(\theta=0\).

## 2. One family and all but finitely many times at a fixed test

For a scalar matrix \(B\) of graph propagation at most \(L\), put
\[
 \mathcal E(t,B;x,R)
   =\operatorname{span}\{U^t h_y-\sum_z B(y,z)h_z:y\in B_R(x)\},
 \qquad
 \mathcal V_j(x)=\operatorname{span}\{h_y:y\in B_j(x)\}.
\]
We work on unrestricted sequences. A matrix can be chosen independently for each time, radius and root. Use integer radii \(R,L\ge0\), with \(R\) sufficiently large. Let \(\mathcal F_R\) be a list of distinct positive monomials of length at most \(R\) from KF, so \(D_R=|\mathcal F_R|\ge c_d R^m\). Scalar normalizations of the monomials will never matter. Set
\[
                   W_x=\operatorname{span}\{A_g h_x:g\in\mathcal F_R\}
                            \subseteq \mathcal V_R(x).
\]

**Proposition ER1.** Given any \(R,L\) as above and any finite exclusion of sites, there is a root \(x\) outside the exclusion and a finite set \(Z\subset\mathbb R\) such that
\[
        \dim\mathcal E(t,B;x,R)\ge D_R
         \qquad (t\notin Z,\ \operatorname{prop} B\le L).       \tag{ER1}
\]
Only bounded degree and the original compact-error comparison are required.

**Proof.** Take a uniform finite bound \(M\) on \(|B_{R+L}(x)|\), available by degree. The \(M+1\) lists obtained by left multiplication of \(\mathcal F_R\) by \(U^{j(R+1)}\), \(1\le j\le M+1\), are disjoint in their time exponents. KF gives a single root where these lists are jointly independent. Their subspaces \(U^{j(R+1)}W_x\) form a direct sum. At least one intersects \(\mathcal V_{R+L}(x)\) trivially, since otherwise the latter would have dimension at least \(M+1\). At this time \(t_0\), a basis of \(\mathcal V_{R+L}(x)\) together with the \(D_R\) columns \(U^{t_0} A_g h_x\) has a nonzero square minor at finitely many frequency coordinates.

Use that same minor as a function of real \(t\). It is a finite sum \(\sum_j c_j e^{-\lambda_j t}\) with real \(\lambda_j\), nonzero at \(t_0\). Such a sum has only finitely many real zeros. Rotate by a constant phase to get a nonzero real part, combine equal exponents, divide by the first exponential and apply Rolle's theorem inductively. More explicitly, if the fixed basis has size \(M'\), expansion along the columns depending on \(t\) gives at most \(\binom{M'+D_R}{D_R}\) distinct exponential terms. Outside its finite zero set the image of \(U^t W_x\) in the quotient by \(\mathcal V_{R+L}(x)\) has dimension \(D_R\). But
\[
                  U^t W_x\subseteq
                   \mathcal V_{R+L}(x)+\mathcal E(t,B;x,R)
\]
for every allowed \(B\), proving (ER1). \(\square\)

Taking the union of these finite exceptional sets over \(R,L\) and an exhaustion of the sites by finite exclusions gives just a countable set. Thus for every other fixed positive real \(t\) and **every** finite propagation budget \(L=L(R)\), however large, there are roots escaping any fixed finite set with residual rank at least \(c_d R^m\). The root may depend on \(R,L\). There is also an exact compactness statement for a whole family. With bounds fixed on propagation and total residual rank, only finitely many distinct heat times are possible, since one may take \(D_R\) larger than the rank bound. In particular, a family interpolating infinitely many distinct times cannot have both bounds uniform even if it comprises only rational times. The argument uses no approximation in operator norm.

The finite exceptional set cannot simply be discarded at a specified irrational time. The next argument addresses precisely that issue.

## 3. Large left factors and fixed rational or irrational times

For a positive real \(t\), let \(q(t)\) be its denominator in lowest terms if rational and \(+\infty\) otherwise. Write \(u=n-m\) for the excess in a uniform graph-ball bound \(C(1+r)^n\). Here \(u\) need not be integral. The next estimate uses just **one** occurrence of the attempted response in each word, so its residual is always measured on the original \(R\)-ball.

**Theorem ER2.** There are \(c,C_*>0\) depending only on the ball bound and dimension such that for all large \(R\), all finite \(L\ge0\) and all \(t>0\) with
\[
                \min(q(t),R)^d \ \ge\ C_* (R+L)^u,            \tag{ER2}
\]
some root outside any prescribed finite exclusion has
\[
                 \dim \mathcal E(t,B;x,R)\ge c R^m
                           \quad(\operatorname{prop}B\le L).
\]
One root suffices simultaneously for any specified finite list of qualifying times. Two roots chosen before seeing \(t\) suffice for the entire family of qualifying times, in the sense that at least one of the two gives the bound for every \(B\) at that time.

**A finite extension of KF.** The independence assertion of KF holds for monomials \(U^b X^w T_v\) with integer \(b,v\) and \(w\in\Xi^d\), where \(\Xi\subset\mathbb R\) is generated by 1 and finitely many real numbers. Indeed \(\Xi\) is a finitely generated free abelian group. Choose an integer basis with \(1=q_0\gamma_1\) for a positive integer \(q_0\), using the gcd of the coordinates of 1 and integer row operations. Replace the \(X_i\) of KF by the variables \(X^{\gamma_j e_i}\) for all \(j\). The zero-shift test on finite boxes is unchanged, using a direction avoiding the finite hyperplanes for the distinct real weights. In the removed direction \(i\), use \(1/q_0\) times the largest exponent of the variable \(X^{\gamma_1 e_i}\) as secondary degree. This is additive on products and submaximal on sums, is preserved by the two coefficient automorphisms, and has increment exactly \(jb\) in (KF5). The normalized-degree inequalities work with real degree. Boxes of widths \(t^2\) in the added central variables still have the required common-multiple property, since \(q_0\) is fixed during a finite test. These checks are the same as in §1. In particular the root may depend on an arbitrarily large finite test but the cardinalities used below are uniform in the weights.

**Proof of ER2.** Put \(S=R+L\). For right factors take \(\mathcal F_R\) as above. Their labels \((b_r,v_r,w_r)\) obey \(0\le b_r\le R,\ \|v_r\|_\infty\le R,\ \|w_r\|_\infty\le R^2\) by the group law. For left factors \(A_l=U^{b_l}X^{w_l}T_{v_l}\) take a Cartesian product of the following lists.

* Take \(b_l\) in an interval \([C_d S,(C_d+2)S]\) at spacing \(R+1\).
* In each scalar component take \(w_l\) in \([0,S^2]\) at spacing \(2R^2+1\).
* In each scalar component choose a subset of \([0,S]\cap\mathbb Z\) of size at least \(c(S/R)\min(q(t),R)\) such that two different chosen values differing by at most \(2R\) never have difference in \(q(t)\mathbb Z\). For irrational \(t\) use all integers. For rational \(t\) take \(\min(q(t),R)\) consecutive integers in each block of length \(4R\), starting at the block's left endpoint and retaining only complete selected runs. There is at least one run because \(S\ge R\). Within a run all residues are different, and distinct runs are more than \(2R\) apart.

With a sufficiently large fixed \(C_d\), these are positive words of length at most \(C'_d S\) by [CE §2](compact_equality.md). The number of left factors satisfies
\[
         N\ge c_d (S/R)^{1+2d}
                       \big((S/R)\min(q(t),R)\big)^d
              =c_d(S/R)^m\min(q(t),R)^d.                       \tag{ER3}
\]
Consider all the products \(A_l U^t A_r\). After the common invertible left multiplication by \(U^{-t}\), each is a nonzero scalar times the monomial of triple
\[
       \left(b_l+b_r,\quad w_l+w_r+(b_r+t)v_l,\quad
                                      v_l+v_r\right),           \tag{ER4}
\]
in order \(b,w,v\). Equality of two triples first determines \(b_l,b_r\) by spacing. It then gives \(t(v_l-v_l')\in\mathbb Z^d\) from the central coordinate, and \(\|v_l-v_l'\|_\infty\le2R\) from the total displacement. The chosen runs force \(v_l=v_l'\), so \(v_r\) is also determined. Spacing now gives \(w_l,w_r\) separately. Thus the \(N D_R\) products are distinct. The finite extension just proved, with \(\Xi\) generated by 1 and \(t\), makes their values independent on one root. For finitely many times use the union of the finite lists of distinct triples, retaining a repeated triple just once.

On that root the right factors give vectors in \(\mathcal V_R(x)\). The attempted response sends their linear combinations to \(\mathcal V_{R+L}(x)\) up to \(\mathcal E(t,B;x,R)\). The exact left factors then give
\[
      N D_R\ \le\ C_1 S^n+N\dim\mathcal E(t,B;x,R).
\]
Indeed one simply takes the sum of the spaces \(A_l\mathcal E\), of total dimension at most \(N\dim\mathcal E\). By (ER3),
\[
       \dim\mathcal E(t,B;x,R)
            \ge D_R-C_2 R^m (R+L)^u/\min(q(t),R)^d.            \tag{ER5}
\]
This proves the asserted lower bound for \(C_*\) sufficiently large. For all times simultaneously first choose the root in ER1. Use a second root for the qualifying members of its finite exceptional set. This proves ER2. \(\square\)

For \(0<u<d\) and \(q(t)\ge R\) the propagation budget can therefore be \(\lfloor\epsilon R^{d/u}\rfloor\) for sufficiently small fixed \(\epsilon\). For \(u=0\) the budget is any finite number and only a bounded denominator threshold is needed. These estimates are on the \(R\)-ball of residual rows even when the output sites may be much farther away. On the four-torus they give

| Uniform exponent \(n\) | Propagation tested at any fixed irrational time | Residual rank on \(B_R(x)\) |
|---:|---:|---:|
| 13 | Any finite \(L=L(R)\) | \(\ge cR^{13}\) |
| 14 | \(\lfloor\epsilon R^4\rfloor\) | \(\ge cR^{13}\) |
| 15 | \(\lfloor\epsilon R^2\rfloor\) | \(\ge cR^{13}\) |
| 16 | \(\lfloor\epsilon R^{4/3}\rfloor\) | \(\ge cR^{13}\) |

In particular at \(n=m\) every exactly realizable additional heat time, even modulo an arbitrary fixed finite-rank correction, is rational of **uniformly bounded denominator**, independent of its individual propagation and finite rank. The realizable times all lie in a single discrete rational mesh by taking a common multiple of those finitely many denominators. At \(0<u<d\), a family at rational times of unbounded denominators \(q\), with total residual rank \(o(q^m)\), must have propagation at least \(c q^{d/u}\) for all sufficiently large \(q\), by setting \(R=q\). This requires no joint algebraic identity between the proposed matrices at different times.

## 4. A lower propagation bound at large times, including the actual integer powers

There is a second way to use (ER4) which does not require a denominator restriction. Keep \(0\le u<d\). For all large \(t\), put
\[
             R=\left\lfloor\epsilon t^{\,d/(d+u)}\right\rfloor
\]
with fixed sufficiently small \(\epsilon>0\). Then at some root, for every \(B\) of propagation at most \(R\),
\[
                       \dim\mathcal E(t,B;x,R)\ge c R^m .       \tag{ER6}
\]
To see this, use \(S=2R\) in §3 and fix a single left time \(b_l=C_d S\) and \(w_l=0\). In every component of \(v_l\in[0,S]^d\) use multiples of
\[
                         h=\left\lceil 3R^2/t\right\rceil .
\]
If two total times agree then \(b_r\) agrees. A nonzero displacement difference in a selected component now contributes at least \(t h\ge 3R^2\) to the central coordinate in (ER4), too much to cancel by the two right weights. Thus these products are independent by the same finite test. There are at least \(c\min(R,t/R)^d\) left factors. Since \(u<d\), eventually \(t/R<R\) and
\[
                    (t/R)^d/R^u=t^d/R^{d+u}
                             \ge \epsilon^{-(d+u)}.
\]
The last dimension subtraction in §3 again supplies (ER6).

At \(n=m\) this shows a *linear* lower bound on propagation for the actual integer heat powers \(P^j\) on the reached rows, even allowing total residual rank \(o(j^m)\). The elementary upper bound \(j\) for \(P^j\) has the same order there. In dimensions \(14,15\) on the four-torus the corresponding lower exponents are \(4/5,2/3\). This conclusion applies to integer waits already present in the original record. The matrices need not be powers of the microscopic step if they give that same reached operation.

## 5. Enlarging the IHR prefix family when several clocks are proposed

The original IHR hypothesis of \(a\) additional times rationally independent together with 1 gives one more useful estimate for \(ad\le u<a(2d+1)\). Put \(q=a(2d+1)\), \(s=ad\). In this range one may replace IHR's allowed propagation by
\[
                    L=\left\lfloor\epsilon
                              R^{(q-u)/(q-s)}\right\rfloor .     \tag{ER7}
\]
This exponent is strictly larger than \(1-u/q\), and equals one at \(u=s\).

Indeed take \(M=\max(1,L)\) and a power of two \(K\ge2\) with \(c_0 R/(2M)<K\le c_0 R/M\) for a fixed sufficiently small \(c_0>0\). Such a power exists for large \(R\) by choosing \(\epsilon\) small. In each of the binary blocks of IHR §3, multiply the lengths of the two opposite *original shift runs* by \(M\). Leave the lengths of the extra heat runs unchanged. Each generated extra central coordinate is now \(M\) times the old base-four integer. Add \(ad\) blocks, one per pair \(i,j\), at the right end of this extra word, of the form
\[
           (T_{e_j}U_0)^{r_{ij}}\ U_i\
                 (T_{-e_j}U_0)^{r_{ij}},
             \qquad 0\le r_{ij}<M .
\]
They supply the missing residues independently, add \(d\) to each extra time exponent and have zero displacement. There are \(K^q M^s\) distinct extra lists. The attempted propagation is \(O(MK)\le R\) by choice of \(c_0\). The prefix count **before extra letters** in the binary part stays \(O(K^q)\), because the enlarged original runs have no extra letters. Each new block contributes just one possible prefix per full word. Thus all required prefixes number \(O(K^q M^s)\). The proof of IHR gives
\[
             c R^m K^q M^s
               \le C R^n+C' K^q M^s\dim\mathcal E .
\]
Here \(\mathcal E\) is the common span of the \(a\) residual families on \(B_{2R}(x)\) as in (I1). Since \(K^q M^s\gtrsim R^q L^{-(q-s)}\), the coefficient of \(R^u\) in this lower bound is made as large as desired by choosing \(\epsilon\) sufficiently small in (ER7). This proves the improvement.

The one-occurrence argument in §3 is particularly useful below \(u=d\). It can test superlinear propagation while keeping the input residuals in the original \(R\)-ball. The repeated-response argument in §5 makes no such claim about superlinear budgets.
