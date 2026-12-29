# AP. A polar obstruction without a full-rank assumption

**Verdict.** [LP](localdual_poles.md) and [LV](localdual_volume.md) pass in their stated scopes. A transverse leading-exponent argument removes the full-rank assumption of the initial version of LP altogether, as in the final theorem LP4. It treats a solitary linear polar sheet, the case missed if one only counts the residue-field degree in LP3. A direct check of the multiple-sheet argument and of the finite-support count follows below.

## 1. The improved theorem

Let \(M\) be a smooth closed connected Riemannian \(d\)-manifold with probability volume. Let real smooth embedding coordinates \(x_i\), together with the constant, span the two real components of each of \(s\ge1\) unit phases \(U_j\). Each \(U_j\) is a nonconstant Laplace eigenfunction. Assume that the tuple \(U\) satisfies no nonzero complex Laurent polynomial identity. No joint differential rank, Haar measure, analyticity or torus topology is assumed.

Write \(W_R\) for the complex span of words of length through \(R\) in multiplication by the \(x_i\) and the positive Laplacian \(L\), applied to the unit. Let \(h_s(R)\) be the size of the axial lattice ball in \(\mathbb Z^s\).

**Theorem AP.** The following are equivalent.

1. \(\liminf_{R\to\infty}\dim W_R/h_s(R)<3/2\).
2. The dimension is \(d=s\), \(U\) is a diffeomorphism to the angular torus carrying volume to Haar probability, and the embedding coordinates and angular cometric are trigonometric polynomials of \(\ell^1\)-degree through one.
3. \(\dim W_R=h_s(R)\) for every integer \(R\ge0\).
4. A complex scalar full local dual has joint root-ball liminf ratio strictly below \(3/2\).

In 4 the quantifier is existence. For any individual scalar dual meeting that strict bound the same smooth conclusions hold, without a claim of Fourier form for every basis vector. In dimension four, [LE5](localdual_extreme.md) therefore applies. The ratio \(3/2\) cannot be included, even for a complete embedding cutoff on a four-manifold. No operator step time, positivity of transition coefficients or identification of atomic sites with positions on \(M\) is used.

Under 2 the angular representation gives Haar-coordinate Fourier matrices. The phase multiplications produce every axial monomial through degree \(R\) and neither the other multiplications nor \(L\) increase that degree by more than one. This proves 3 and gives the axial scalar dual in 4, with finite site vectors in the full smooth domains. Clearly 3 implies 1, and 4 implies 1 since all the word vectors are supported in the root ball. It remains to prove \(1\Rightarrow2\).

## 2. Working on just one nonempty open set

Put \(A=\mathbb C[Z_1^{\pm1},\ldots,Z_s^{\pm1}]\), with fraction field \(K_0\). In local angle lifts write \(A_{ij}=\Gamma(\theta_i,\theta_j)\), independent of the chosen additive constants. The notation \(A\) without indices denotes the Laurent ring in this proof. The eigenphase equations give \(L\theta_i=0\) and \(A_{ii}=\lambda_i\), with \(\lambda_i>0\).

Every multiplier \(f\) among the \(x_i\) and \(A_{ij}\) has finite word cost. For the latter use \(-[[L,M_{U_i}],M_{U_j}]/2\) to multiply by \(-U_i U_j A_{ij}\), and then multiply by the inverse phases. If there is no relation \(D_f(U)f=P_f(U)\) with \(D_f\ne0\) in \(A\), then Laurent monomials through \(R\) and \(f\) times monomials through \(R-c_f\) constitute independent lists in \(W_R\) for fixed word cost \(c_f\). Their ratio tends to two, contradicting 1. Thus each of these functions is rational in \(U\) on a common nonempty open set
\[
                       O=\{D(U)\ne0\},
\]
where \(D\) is the product of the finitely many original denominators. The embedding coordinates themselves are axial there, by [AE4–5](audit_extreme.md) with \(c=1\). A genuine denominator or a real nonaxial term costs an asymptotic excess of at least \(1/2\). Reality of the formal Laurent representative follows by the injectivity argument below.

The key point at reduced rank is that **any** Laurent polynomial vanishing on \(U(O)\) vanishes formally. Its product with \(D\) vanishes under evaluation on all of \(M\), so Laurent independence and the domain property apply. The same holds for rational identities where defined on \(O\), by clearing denominators. We need not assume \(O\) dense or \(U(O)\) contains a Euclidean open set. In particular on \(O\) the chain rule gives
\[
  L(g(U))=\left(\sum_{ij}A_{ij}(Z) D_iD_j g(Z)\right)(U),
                   \qquad D_i=Z_i\partial_{Z_i},                 \tag{AP1}
\]
for every rational expression used below. The coefficients on the right are the rational representatives. The identity holds also when the \(d\theta_i\) are dependent. Iterated applications, exact Laurent shifts and the starting multiplier words below agree on \(O\) with their formal rational expressions, since these are local differential and multiplication operations. The only introduced denominators can be kept among powers of \(D\) and invertible phase monomials by clearing fixed transverse fractions in the starting multipliers. Thus linear independence of the formal word functions implies independence of the actual smooth words.

Suppose some \(A_{ij}\) is not Laurent. Choose a variable \(z=Z_s\) in which a genuine irreducible polar divisor has positive width, relabeling if needed. Set \(m=s-1\), \(u=(Z_1,\ldots,Z_m)\), \(K=\mathbb C(u)\). The corresponding denominator remains a nonunit off \(z=0\) over \(K[z]\) by Gauss's lemma after multiplication by a monomial unit. It cannot cancel in this localization since it is coprime to the numerator, and it cannot divide a nonzero transverse polynomial by width. If \(s=1\) no pole is possible because the diagonal is constant. Thus assume \(m\ge1\).


## 3. Reviewing the pole descent and the multiple-sheet bound

Fix an irreducible factor with root \(\xi\ne0\) in a finite algebraic extension \(E=K(\xi)\), of degree \(b\). Work in \(E((t))\) for \(t=z-\xi\). The transverse Euler derivatives \(\partial_i\) extend uniquely to \(E\) by separability, so commute, and at fixed \(t\) the original fields become
\[
            D_i=\partial_i-(\partial_i\xi)\partial_t\quad(i<s),
                    \qquad D_s=(t+\xi)\partial_t .
\]
The frame change is invertible over \(E[[t]]\). In particular the second-order coefficient matrix after change still has some pole. There is no cancellation by first-order terms. For the normal form \(\sum a_{j\alpha}\partial_t^j\partial^\alpha\) let
\[
       r=\max_{a_{j\alpha}\ne0}\big(j-\operatorname{ord}_t a_{j\alpha}\big)\ge1 .
\]
Then the leading coefficient at \(t^{-N-r}\) in \(L(t^{-N}g+O(t^{1-N}))\) is
\[
   T_N g=\sum_{j-\operatorname{ord}_t a_{j\alpha}=r}
                 a_{j\alpha}^{\rm lead}(-N)^{\underline j}
                         \partial^\alpha g,
\]
where the underline denotes falling factorial. The total degree in \(N\) and derivative order in each term is at most two. For each derivative monomial the distinct falling factorials are independent as functions of \(N\). Thus \(T_N\) is nonzero for all sufficiently large \(N\). Products of these operators remain nonzero by multiplication of principal symbols. A nonzero differential expression acts nontrivially even on \(K\), by evaluation on transverse monomials \(u^p\).

For \(b\ge2\), LP3 already gives the required \(1/2\) excess from this single factor. Here are checks on its quantitative inputs. For \(p_j=0,1,-1,2,-2,\ldots\), indexed from zero, the signed grid with \(\sum j_i\le 2D-m\) lies in \(|p|_1\le D\), since \(|p_j|=\lceil j/2\rceil\). Derivatives of \(u^p\) in local logarithmic variables give the ordinary polynomial evaluation matrix times an invertible diagonal. The multivariate Newton polynomials with roots the earlier \(p_j\)'s give a triangular system at this lower set, so all \((2D-m)\)-jets are obtained. At a generic complex transverse point the power basis \(1,\xi,\ldots,\xi^{b-1}\) separates the \(b\) local branches by an invertible Vandermonde matrix, also on jets. For a differential operator of order \(k'\le k\) with nonzero principal symbol there on all branches, the derivative of highest order in any nonzero output-jet functional multiplies the principal symbol without cancellation. Hence the map onto jets through \(2D-m-k'\) is surjective if this is nonnegative. This proves the lower rank in LP3 since \(h_m(t)\le\binom{2t+m}m\) for \(t\ge0\).

Choose a sufficiently high fixed power of one polar entry as starting multiplier \(f_0\), with pole order \(N\) beyond all exceptional indices. Let the initial configurations be \(f_0 z^j u^p\), \(0\le j<b\), \(|p|_1\le R-C-l\), followed by \(l\) applications of \(L\). At pole order \(N+lr\) the leading coefficients are the images of \(\xi^j u^p\) under a nonzero differential operator of order \(\le2l\), incorporating the fixed nonzero initial leading factor. Thus each \(l\) contributes at least \(b\,h_m(R-C'-2l)\) independent images by the jet bound, with the count zero for negative arguments. Earlier \(l\)'s have smaller pole order. Summation gives
\[
       \dim W_R\ \ge\ h_s(R)+\tfrac b4 h_s(R)-O(R^{s-1}),
\]
since the transverse dimension is \(s-1\) and the step is two. This contradicts 1 for \(b\ge2\).

For several irreducibles the simultaneous count of LP works by first clearing all other factors in each starting multiplier at fixed cost. At any other factor with corresponding step \(r'\), a regular starting function reaches at most pole order \(l r'\) in \(l\) steps. This is strictly smaller than the count at that factor, \(N'+lr'\), so the highest \(l\) in a dependence separates all factors at once. For the original full-rank argument the reality involution indeed precludes one isolated linear sheet in total. Its root would be a rational function \(b(u)\) with \(b^* b=1\), and a leading coefficient nonzero at generic real \(u\). Approaching the corresponding circle pole with that \(u\) fixed contradicts smoothness on the entire torus. The availability of the full real torus is the hypothesis bypassed next.


## 4. A linear sheet contributes the full half

Here \(b=1\), so the leading operators \(T_N=\sum_\alpha b_\alpha(N,u)\partial^\alpha\) have coefficients polynomial in \(N\) over \(K\). The proof below was also found independently in the follow-up to LP. We want to avoid paying an extra \(l\) in the transverse input degree after \(l\) applications.

Order \(\mathbb Z^m\) lexicographically. For a nonzero \(g\in K\) define \(\delta(g)\) to be the top exponent of its numerator minus that of its denominator, and \(\sigma(g)\) the corresponding quotient of leading coefficients. These are independent of presentation by multiplication of leading terms. A sum has top exponent at most the maximum, with cancellation of a maximal exponent precisely when its leading scalars sum to zero. The Euler derivative \(\partial_i\) has leading coefficient \(\delta(g)_i\sigma(g)\) at exponent \(\delta(g)\), by differentiating the quotient. If this coefficient vanishes the actual exponent drops, or the result is zero. Repeating gives
\[
           \partial^\alpha g\quad\text{at exponent }\delta(g)
                   \quad\longmapsto\quad \delta(g)^\alpha\sigma(g).
\]

Let \(\eta\) be the maximum of \(\delta\) over the finitely many nonzero coefficients of all powers of \(N\) in the \(b_\alpha\)'s. Collect the terms at that exponent into a scalar polynomial
\[
               q(N,X)=\sum_{\alpha,j} b^{\rm top}_{\alpha j} N^j X^\alpha ,
\]
where \(b^{\rm top}_{\alpha j}\) is zero if the exponent is lower than \(\eta\). The polynomial is nonzero, with total degree at most two. Thus at transverse exponent \(\eta+\delta(g)\), the coefficient in \(T_N g\) is \(q(N,\delta(g))\sigma(g)\), and no larger exponent occurs. For all sufficiently large \(N\) the polynomial \(q(N,\cdot)\) is nonzero.

As before choose a fixed polar multiplier \(f_0\) of sufficiently high order \(N\), with nonzero leading transverse factor \(g_0\). Let \(p_0=\delta(g_0)\). For initial \(f_0 u^p\), discard \(p\) with \(q(N,p+p_0)=0\). The proposed leading path after \(j\) steps has pole order \(N+jr\) and transverse exponent \(p+p_0+j\eta\). The obstruction along this path is the polynomial
\[
                    j\mapsto q(N+jr,p+p_0+j\eta).
\]
It has degree at most two and is nonzero at zero. Hence there are at most two bad nonnegative integers, regardless of the number of steps. At an ordinary step apply \(L\). At each bad step choose \(v\in\{0,1,2\}^m\) with
\[
                    q(N+jr,p+p_0+j\eta+v)\ne0
\]
and apply \(M_{u^{-v}} L M_{u^v}\). Such a \(v\) exists by tensor polynomial interpolation on three points per coordinate. The shift uses only transverse variables. It keeps the pole order of the input and cancels from the final transverse exponent. Lower pole terms cannot catch up in a single step by the definition of \(r\). Induction therefore realizes the proposed leading path exactly through all \(l\) steps, at total cost at most
\[
                            C+|p|_1+l+8m
\]
for fixed initial word cost \(C\).

Take \(l\ge0,\ |p|_1\le R-C-8m-l\) after the discard. At height \(l\) the leading coefficients have pairwise distinct transverse exponents, so are linearly independent. Distinct heights separate by pole order. The original Laurent ball is regular at this sheet. The discarded inputs at each \(l\) number \(O((1+R)^ {m-1})\) by the grid zero count for a nonzero polynomial. Thus
\[
 \begin{split}
       \dim W_R
         &\ge h_s(R)+\sum_{l\ge0}h_m(R-C-8m-l)-O(R^m)\\
         &\ge \tfrac32 h_s(R)-O(R^{s-1}).
 \end{split}
\]
This contradicts 1 and proves that no genuine denominator occurs, whether rationally split or not.

## 5. Reviewing the signed-facet argument

Each formal angular entry is now Laurent and agrees with the actual one on \(O\). The same applies to the prescribed coordinates. On the closure of \(O\), the embedding factors through the phases and its derivative still has rank \(d\). The vector of phase components along the gradient flow of any one such component satisfies a polynomial differential equation on the closure by the pairing identities. At a first finite exit the analytic continuation of this equation would give a finite-order zero of \(|D(U)|^2\), or a positive value there, since it was initially positive. The true smooth flow has the same jet, and hence returns to \(O\) immediately on the other side. This rules out exit. Flow continuity and the spanning gradients on the closure make it open, so connectedness gives global equality, as in LE4. The phases now embed \(M\), even though we have not yet equated \(d\) and \(s\).

For [LV](localdual_volume.md), let \(P\) contain the supports of the observables and angular entries, the origin and the axial neighbors. Put \(M_\epsilon=\max_{a\in P}\epsilon\cdot a\ge1\) and \(M_{\max}=\max_\epsilon M_\epsilon\). In each orthant with \(M_\epsilon>1\), the lexicographically last maximizer \(a\) occurs at cost one with a nonzero polynomial coefficient \(q_a(p)\): an ordinary multiplier, or the quadratic \(p^\top A_a p\) for the Laplacian. The latter is nonzero because \(A_a\) is symmetric and nonzero. Its actual entry can vanish at individual \(p\).

For each \(j=0,\ldots,M_\epsilon-2\) use starting exponents \(p\) in the given orthant with all coordinate magnitudes at least \(M_{\max}\), and \(|p|_1=R-l-j,\ l\ge1\). Reject \(q_a(p)=0\). The polynomial \(q_a(p+t a)\) then has at most two zeros along the leading path. At those steps the literal shift by \(U^a\), of cost \(|a|_1\le M_{\max}\), preserves the leading exponent at a total additive cost bounded independently of \(R\). This substitution also preserves the bound \(\eta\cdot a\le M_\eta\) in every other sign direction, since the whole replacement is an exact monomial multiplication. No intermediate shift enters the support of the final word before the next application. The top exponent \(p+la\) is unique for the order comparing \(\epsilon\)-height then lexicographic order, since a sum of maximal terms is the unique way to reach the maximal sum. Its height exceeds \(R+(l-1)(M_\epsilon-1)\), the bound for every shorter path. A different orthant at the same length loses at least \(2M_{\max}\) initially in the \(\epsilon\)-direction, hence has no such leading term. Within the chosen orthant distinct \(p\)'s give distinct top exponents, and \(p\) fixes \(j\) at fixed \(l\). This proves joint independence by the greatest \(l\) in any relation.

For each sign and \(j\) there are \(R^s/s!+O(R^{s-1})\) inputs since \(l\) is fixed by \(p\). The polynomial zero discard costs \(O(R^{s-1})\) over all \(l\) at fixed \(j,\epsilon\). A fixed additive shift of the radius changes only the remainder. Thus
\[
              \dim W_R\ge
                  \left(2^{-s}\sum_\epsilon M_\epsilon\right)h_s(R)
                                    -O(R^{s-1}).
\]
If any nonaxial frequency occurs, its opposite occurs by reality on the real image and formal Laurent independence. The average is at least \(3/2\) by the independent-sign convexity estimate of [AE5](audit_extreme.md). Therefore all angular entries are axial. [LE8](localdual_extreme.md), checked independently in [AE §7](audit_extreme.md), gives \(d=s\), hence the image is the whole torus. The eigenphase divergence argument gives Haar and the remaining smooth conclusions. This completes AP. The lower estimates have errors of order at most \(R^{s-1}\) including the denominator and nonaxial cases of AE4, since its lattice count uses fixed facet displacements. Thus the stronger quantitative dichotomy in LP4 holds as well. \(\square\)

## 6. Exact constants and scope

LV2 for one extra opposite pair has no overlap error. Any convex combination of both apices can be reduced to a combination of a single apex and the original cross-polytope because the opposite segment goes through the origin. If a point outside the original body violates a signed facet inequality, any apex used alone to reach it must violate that same inequality, so the two added parts are disjoint outside the body. The pyramid over the facet has volume \((M_\epsilon-1)/s!\). Summing gives the lower constant already proved. The upper bound follows by word support and unit-cube counting in a dilated polytope. For several opposite pairs the same lower bound need not exhaust the convex hull.

In LV §4 the single extra frequency is \(a=e_3+e_4\). Both \(a\cdot v(t)\) and \(a\cdot v'(t)\) vanish for the specified rotating unit vector in the plane spanned by \(e_2,(e_3-e_4)/\sqrt2\). Thus the columns of the cometric have zero divergence, and the determinant \(1-\rho^2\) gives Haar. The first positive angular energy is one and the Rayleigh estimate on its complement is \(2(1-\rho)>1\) at \(0<\rho<1/2\). The Fourier support of all transitions is contained in the stated one-pair stencil, with a nonzero quadratic coefficient of the added shift. The sign average is exactly \(3/2\), and the polytope bound applies uniformly to every center. This verifies sharpness for the root, the supremal ball count and the abstract word span even at a complete four-dimensional embedding cutoff.

This result concerns the unitary scalar model with all specified multiplication operators and the unbounded Laplacian of finite propagation. It does not impose stochasticity or a functional calculus giving heat operators finite propagation, and it does not use the positive-gap record in place of the full operator words.
