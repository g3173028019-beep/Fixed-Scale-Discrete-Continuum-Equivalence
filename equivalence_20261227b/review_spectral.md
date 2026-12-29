# Review of the sharp spectral bound and its extension to a negative spectral floor

**Verdict.** I found no blocking flaw in [PS, PS3 and PS5](lead_spectral.md). The Rayleigh lower bound is a strict inequality at each individual nonzero eigenfunction. Its best constant is approached by finite chains even with a complete scalar cutoff. In PS5 the necessity of the \(S_{5/2}\) threshold uses positive semidefiniteness. Below I give the sharp replacement for general reversible steps with a fixed spectral lower bound, including the corresponding finite-interpolation infimum when \(w_2=b_2\).

## 1. Independent check of the scalar and pair-law arguments

Let \(c=1-1/p\), \(p>1\), and use \(F,A,B,C,u\) from [PS](lead_spectral.md). For \(x\ge0\) the difference
\[
           \sinh(cx)\sinh u-\sinh(cu)\sinh x
\]
has, after pairing the terms of distinct indices \(i<j\), the summand
\[
  \frac{(c^{2i+1}-c^{2j+1})(xu)^{2i+1}
                 (u^{2(j-i)}-x^{2(j-i)})}{(2i+1)!(2j+1)!}.
\]
Multiplying by \(c/\sinh u\) and dividing by \(x(u^2-x^2)\) gives the stated series with the factor \(cu/\sinh u\). Each divided difference is a positive polynomial in \(x^2,u^2\) with nonnegative coefficients. This also verifies the removable endpoint values of the quotient. On \([0,u]\) the increasing quotient shifts the normalized integral of the positive density \(y(u^2-y^2)\) to the right. On \((u,\infty)\) the weight is negative, so the same quotient, now bounded below by its earlier weighted average, gives the same **upper** bound on the integral. Normalization by \(u^4/4\) gives \(2t^2-t^4\) with \(t=x/u\). The cosine comparison follows by convexity in \(t^2\) on \([0,1]\) and the derivative bound \(\pi/2<2\) beyond 1. Also \(0<B<c^2\) by strict increase of \(\sinh s/s\). Thus \(A>0\) and \(C>0\) as required. These calculations establish the pointwise majorant including the sign of its oscillatory term.

Write \(a=|g(X)|,d'=|g(Y)|\), \(m=\mathbb E|g|^{2p}\). The measure \(\nu\) of PS has mass \(\mathbb E (ad')^p/m\). For the pair logarithm \(x=p\log(a/d')\) the exact endpoint corrections are
\[
\begin{split}
  1-\int\cosh x\,d\nu
      &=m^{-1}\mathbb E\big[a^{2p}{\bf1}_{d'=0}\big],\\
  \int\cosh(cx)\,d\nu-b
      &=m^{-1}\int |g|^{2p-1}\big(P|g|-b|g|\big)\,d\pi .
\end{split}
\]
Both are nonnegative. The second formula follows by reversibility and the fact that both mixed monomials vanish whenever one endpoint is zero. Its pairing is finite by Hölder and Markov contraction even if \(|g|^{2p-1}\) is only in \(L^{2p/(2p-1)}\). The oscillatory integral at frequency \(s\) is the real part of the quadratic form of \(|g|^{p+isp}\) divided by \(m\), with the function set to zero at zero. Complexification of a real self-adjoint positive semidefinite step gives the needed nonnegativity.

There is **no equality case** in (PS1) for \(0<b<1\). Equality would force both displayed deficits to be zero since \(B>0\). The first and reversibility would force \(P|g|=0\) on \(\{g=0\}\). The second would force \(P|g|=b|g|\) elsewhere. Stationary integration contradicts \(g\ne0\). Thus the claim of an optimal constant is an infimum statement. The strict comparison \(S_p(b)>D_p(b)\) follows independently from the strict concavity in [F5c](five_lower.md), applied to the distinct arguments \(1,\cosh u\) with weights \(1/2,1/2\).

## 2. The original finite examples and the moment implication

In the sign-even and sign-odd sectors of the half step \(Q\), the original examples have root diagonal entries \(a_0,a_0/r\), respectively. Away from the root the sectors coincide. The terminal equation is
\[
        1-a_e+a_e/r=a_0/r+a_0\rho r=\sqrt b,
\]
and both root sign probabilities are positive. Detailed balance uses \(\rho^L a_0/a_e\) only at the terminal site. Put \(\eta=2a_0\sqrt\rho\). In symmetric counting coordinates both tridiagonal matrices have nonnegative diagonals and off-diagonals at most \(a_0\sqrt\rho\). The lowest eigenvalue of each is strictly greater than \(-\eta\), by comparison on absolute values with the length-\((L+1)\) path of constant edge weight \(a_0\sqrt\rho\), which has norm \(\eta\cos(\pi/(L+2))\). On deleting the root, the positive trial vector \(\rho^{-k/2}\) in function coordinates gives row ratios at most \(\eta\), strictly smaller at the terminal site since \(\rho r<\sqrt\rho\). The compressed path is irreducible, so its largest eigenvalue is strictly smaller than \(\eta\). This includes \(L=1\), where the sole row also lacks its inward edge. Interlacing leaves only the stated eigenvalues \(1,\sqrt b\) above \(\eta\).

After squaring, these original examples have complete scalar cutoff \([b,1]\), and each complementary spectral top is strictly below \(S_p(b)\). The test \(H=|g|^p\) has \(\|H\|_2^2\) of order \(L\) and bounded mean. Subtracting its mean does not change its Rayleigh limit, and the centered vector is orthogonal to \(g\) by the sign symmetry. Hence the complementary tops tend to \(S_p(b)\). The squared norm of \(g\) stays between two positive constants as \(L\) grows since \(\rho r^2<1\). For the normalized probe, moments of any fixed order below \(2p\) stay bounded whereas the absolute moment of order \(2p\) grows linearly. Thus strict per-model bounds below the threshold cannot replace a **uniform** strict upper bound when inferring moment control.

For PS3 the spectral splitting is valid even with several prescribed eigenvalues. The fourth-word estimate yields \(b_i^6\|g_i\|_4^4\le C_4^{g_i}(1,2,1)\). The right side of the displayed PS3 inequality at \(p=3\) therefore uses only controlled moments. For \(p>3\) sufficiently close to 3 it uses orders below six, now controlled by the first application. This gives the claimed compactness input \(L^{6+\epsilon}\). The same two steps give the stated \(2<p\le3\) version. A bound on a fifth absolute moment alone does not supply this stronger compactness input.

## 3. Check of the fifth-array threshold PS5

At \(h=0\), the solution \(x_*\) in PS5 has \(\operatorname{sech}^2 x_*=S_{5/2}(b)\). Decreasing \(x\) slightly increases both the segment eigenvalue expression and the mean-channel norm bound. The strict initial slack in the latter allows the choice \(\eta<\sqrt\theta\) while \(R_0>\sqrt b\). Those inequalities persist for small positive holding \(h\). The remaining small choices of the core, bond and local label parameters are made before the schedules are given. In the root-vanishing compression this controls the principal channels at both spectral ends before squaring. The other retained low channels have norms at most \(\sqrt{b_2}\). The high Jacobi block can indeed be moved within a fixed small operator-norm margin. The triangular inversions in [F5e](review_escape.md) need only pointwise invertibility for each finite horizon, since moving the junction farther out makes their required input errors arbitrarily small. This verifies the uniform bound in (PS3).

On the necessary side, subtracting \(1+b^i(\int f^3)^2\) is legitimate because the cubic and unit norm are prescribed exactly. Positive spectral support in \([0,\theta]\) gives the ratio bound for the residual fourth moments. Even if the hidden spectrum were allowed to be negative, the ratios of odd moments to the preceding even moments would still suffice. For the additional \(S_{5/2}\) obstruction, positivity of the step as an operator is used. The fixed reduced entry \(X_2\) gives \(b^4\|g\|_4^4\le X_2\). The \(p=5/2\) estimate under \(\theta<S_{5/2}(b)\) then gives bounded fifth absolute moments uniformly. For instance
\[
       |\langle P^i g^2,gP^j g^2\rangle|
           \le\|P^i g^2\|_{5/2}\|g\|_5\|P^j g^2\|_{5/2}
           \le\|g\|_5^5 .
\]
Free interpolation at \(M=2\) already contradicts this bound. Thus the infimum stated in PS5 follows. This proof gives no assertion at equality and no universal necessity of this moment threshold for fitting only a specified smooth fifth array.

## 4. Sharp constant at each spectral floor

**Theorem SPF.** Let \(-1\le\ell\le0\), and suppose a reversible stochastic step satisfies \(P\ge\ell I\) on \(L^2\). For \(p>1\) and a nonzero real \(Pg=bg\), \(0<b<1\), \(g\in L^{2p}\), the optimal lower bound for the Rayleigh quotient in (PS1) is
\[
  K_p^\ell(b)=
   \begin{cases}
    D_p(b), & \ell\le-D_p(b),\\
    \ell+(1-\ell)S_p\big((b-\ell)/(1-\ell)\big),
                                           & -D_p(b)\le\ell\le0 .
   \end{cases}                                                   \tag{SP1}
\]
Finite reversible chains with complete scalar cutoff approach this bound. For those chains the complementary spectral tops are strictly below \(K_p^\ell(b)\) and tend to it. After normalization of the probe the absolute moments below \(2p\) stay bounded while the \(2p\)-th moments tend to infinity.

**Lower bound.** The unconditional bound \(D_p(b)\) is [F5c, equation (11)](five_lower.md). The shifted step
\[
                         P_+=\frac{P-\ell I}{1-\ell}
\]
is stochastic, reversible and positive semidefinite since \(\ell\le0\). Its multiplier is \((b-\ell)/(1-\ell)\). Applying PS and undoing the shift gives the second bound. The construction below proves the specified choice is sharp and in particular dominates the other bound in each interval.

**A direct finite chain.** Set \(\ell_0=\max(\ell,-D_p(b))\) and choose \(u>0\) by
\[
       \frac{1+\cosh(cu)}{1+\cosh u}=\frac{b-\ell_0}{1-\ell_0}.
\]
Define
\[
   h=\frac{1+\ell_0\cosh u}{1+\cosh u},\qquad
   \rho=e^{-2u},\quad r=e^{u/p},\quad
   a=\frac{1-h}{1+\rho},\qquad a_e=a(1-\rho r).
\]
Here \(a\) is the inward probability. To check \(h\ge0\), let \(v>0\) solve \(\cosh(cv)/\cosh v=b\), so \(\operatorname{sech}v=D_p(b)\). At \(\ell_0=-D_p(b)\) the displayed equation gives \(u=v\), \(h=0\). As \(\ell_0\) increases, its right side decreases, hence \(u\ge v\). Direct substitution gives
\[
 \begin{split}
   b &= h+(1-h)\cosh(cu)/\cosh u=h+a/r+a\rho r,\\
   \ell_0 &= h-2a\sqrt\rho,\qquad
   K_p^\ell(b)=h+2a\sqrt\rho .
 \end{split}                                                     \tag{SP2}
\]
Since \(\cosh(cu)/\cosh u\le b<1\), the first identity gives \(0\le h<1\). The other identities give agreement of the formulas at the breakpoint, continuity in \(\ell\), and \(K_p^\ell(b)<b\).

Use the same sign levels as in PS but define \(P\) directly, with no squaring. On \(1\le k<L\), hold with \(h\) and move inward and outward with \(a,a\rho\) keeping the sign. At \(L\) move inward with \(a_e\), otherwise hold. At 0 move outward with \(a\rho\), hold with the same sign with probability \(h+a(1+1/r)/2\), and reverse sign there with probability \(a(1-1/r)/2\). Reversible weights for each sign are \(\rho^k\) below \(L\) and \(\rho^L a/a_e\) at \(L\), followed by common normalization. At the root the signed row gives the first equation in (SP2). At \(L\) one uses \(1-a_e+a_e/r=h+a/r+a\rho r\). Thus \(g(\sigma,k)=\sigma r^k\) is a \(b\)-eigenvector.

In each sign sector the symmetric counting-coordinate diagonal is at least \(h\), including the terminal diagonal \(1-a_e=h+a\rho(1+r)\). The off-diagonals are at most \(a\sqrt\rho\). The finite path comparison of Section 2 gives bottom strictly above \(h-2a\sqrt\rho=\ell_0\). On deleting the root the positive row test gives upper bound \(h+2a\sqrt\rho\), strictly at the terminal row by \(\rho r<\sqrt\rho\). Irreducibility and interlacing give the strict complementary upper bound. On interior levels \(P|g|^p=(h+2a\sqrt\rho)|g|^p\), and the squared norm of this power has constant unnormalized contribution per interior level. The endpoints contribute bounded terms, so the quotient tends to \(K_p^\ell(b)\). As in Section 2 the mean is bounded and subtracting it proves the corresponding limit of the complementary tops. The moment claims follow from \(\rho r^{2p}=1\) and \(\rho r^s<1\) for \(s<2p\). This proves SPF. \(\square\)

As a numerical check of the endpoint algebra and both sector bounds, I diagonalized the counting-coordinate blocks for \(b=0.15,0.55,0.95\), \(p=1.25,2.5,3,4\), \(\ell=-1,-D_p(b),-D_p(b)/2,0\) and \(L=1,2,12,32\). All 384 sector tests passed at tolerance \(10^{-13}\). The largest leading eigenvalue error was below \(1.4\cdot10^{-15}\). This checks only the finite matrices. The optimality and infinite-family estimates follow from the proof.

## 5. Free fifth-array interpolation with a prescribed floor

**Corollary SPF5.** Under the assumptions and notation of PS5 impose \(P\ge\ell I\), for fixed \(\ell\in[-1,0]\), in place of positive semidefiniteness. Then (PS3) and (PS4) hold with \(K_{5/2}^\ell(b)\) in place of \(S_{5/2}(b)\). Thus when \(w_2=b_2\) the infimum of allowed complementary tops for free interpolation is
\[
                       \max\{b_2,K_{5/2}^\ell(b)\}.
\]
All the common geometry, probability and moment requirements of PS5 persist.

**Proof.** Necessity follows from SPF at \(p=5/2\) by the spectral splitting as in Section 3. For the fourth data use
\[
           \int t^{2j+1}\,d\mu(t)\le\theta\int t^{2j}\,d\mu(t),
\]
where \(\mu\) is the positive spectral measure of the complementary part of \(g^2\), supported in \([\ell,\theta]\). Its moments through the prescribed horizon agree with the residual smooth moments. The smooth ratios tend to \(w_2\).

For sufficiency \(\ell=0\) is PS5. Let \(\ell<0\) and fix \(\max(b_2,K_{5/2}^\ell(b))<\theta<b\). In (SP2) take \(p=5/2\) and first replace \(\ell_0\) by a number \(\ell'\) slightly larger than \(\max(\ell,-D_{5/2}(b))\), still negative. By continuity the upper expression remains strictly below \(\theta\) and \(h>0\). Hold this \(h\) fixed and decrease \(u\) slightly, recalculating \(\rho,r,a,a_e\). Then
\[
   h-2a\sqrt\rho>\ell,\quad
   \eta=h+2a\sqrt\rho<\theta,\quad
   R=h+a/r+a\rho r>b,\quad
   r=\rho^{-1/5}.
\]
Indeed the last nontrivial expression increases strictly under this decrease, and the preceding inequalities have slack.

Use the growing segment of [F5d](five_lower_escape.md) directly for \(P\), **without squaring**. Thus the reference [CF](../dimensions_20261227/curvature_four.md) is taken at \(\tau\), the designated multiplier is \(b\), the segment inward probability is \(a\) above, and the first-label scale is \(b/R<1\). The support, entrywise positivity, eigenvector checks, stationary weights and high-block coordinates of F5d are unchanged with these substitutions. The main new checks are at the lower spectral end and in the Jacobi tuning.

First, before restoring the last hold in the segment, take the exterior bond probability \(\delta>0\) so small that \(1-a_e-\delta\ge h\). The same counting-coordinate comparison gives the lower bound \(h-2a\sqrt\rho\) for this compression. The restored and scaled first-label compression has lower bound \((b/R)(h-2a\sqrt\rho)\), also strictly above \(\ell\). Both upper bounds are at most \(\eta\) by the Schur test of F5d. Core and exterior mean compressions are nonnegative as operators, as is the core first-label compression including its positive diagonal correction. Choose the core parameter \(s\) and \(\delta\) small enough that the two bonds, of combined norm at most \(s+\sqrt\delta\), preserve the strict lower margin above \(\ell\) and the strict upper margin below \(\theta\) on the root-vanishing subspaces. The other low channels are positive semidefinite of norm at most \(b_2\). Choose the high truncation after \(s\), with its positive semidefinite residual block of norm below \(\theta\). Its small perturbations preserve both margins since \(\ell<0\). Take the local diagonal channels below \(\theta\), retaining the positivity margins of F5d. These choices give one fixed geometry and probability floor before any schedules are supplied.

Second, the cubic rotation of [F5e](review_escape.md) is unchanged. The high contribution in (FE2) now uses \(((J')^i)_{00}\), so perturb diagonals as well as bonds. In increasing order of moments vary \(J_{00}\), the first bond, \(J_{11}\), the second bond, and so on. Moment \(2j+1\) first sees diagonal \(J_{jj}\) on the straight path to \(j\), a single hold and the straight return. Its derivative in that variable equals \(\prod_{k=1}^{j}d_k^2>0\) for the positive reference bonds \(d_k\). The even derivative in bond \(j\) is the one in F5e. These triangular systems are invertible at every finite horizon. Perturbing each variable by at most \(\epsilon\) costs at most \(3\epsilon\) in operator norm. The diagonal quotient perturbations are also uniformly small, using the same fixed positive lower bound on symmetric mean entries as for the bonds. The reference fourth entries still converge uniformly for each fixed horizon, since one step now propagates only one cell. The required perturbations can therefore be kept within the common margins exactly as in F5e.

Finally the local fifth formula uses \(u_k^i,v_k^i\) in place of \(u_k^{2i},v_k^{2i}\). Those vectors still give a Vandermonde basis on any finite square. Reserving cells beyond \(4M\) is more than sufficient for isolation from the near terms. The independent block corrections at \(\rho r^5=1\) give exact fifth interpolation while leaving all corrected lower moments fixed. This proves the corollary. \(\square\)

This floor-dependent statement concerns free prescription of the fifth array. It leaves the equality endpoint and the general problem of matching only one smooth fifth array distinct.
