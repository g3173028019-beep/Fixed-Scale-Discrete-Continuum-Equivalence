# Stable local synthesis from every center of sufficient mass

Use the immersed-band setting of [OC](general_operator_cut.md), with \(d\) the dimension of the closed connected smooth source. Write \(P\) for the reversible atomic step, \(\pi_x>0\) for the masses and \(g_i\) for the bounded observed representatives. The isometry \(U\) of the smooth reached space \(\mathcal H\) into \(L^2(\pi)\) satisfies
\[
     PU=UK,\qquad P M_{g_i}U=U K A_i,\qquad
                       h_x=U^*(\mathbf1_x/\pi_x).
\]
The constant \(1\) belongs to \(\mathcal H\) and \(\langle1,h_x\rangle=1\). Use \(A_0=I,\ g_0=1\). Let \(\mathcal P_{x,R}\) denote restriction to the radius-\(R\) graph ball, extended by zero, and \(D_R=\mathbf1_{[0,aR^2]}(L)|_{\mathcal H}\) with \(a>0\) chosen below.

**Theorem OS.** There are positive constants \(a,\delta,C,c\) such that for every sufficiently large integer \(R\) and every site \(x\) with
\[
                         \log(1/\pi_x)\le c R^{1+2/d},           \tag{S1}
\]
one has, for all \(u\in\mathcal H\),
\[
          \|D_R u\|\le e^{-\delta R^3}\|u\|+
             \pi_x^{-1/2}e^{C R^3}
                           \|\mathcal P_{x,R}Uu\|_{L^2(\pi)} .     \tag{S2}
\]
Consequently there is a linear operator \(J_{x,R}:D_R\mathcal H\to L^2(\pi)\) supported on this ball, with possibly adjusted constants, satisfying
\[
   D_R U^*J_{x,R}=I,\qquad
   \|U^*J_{x,R}-I\|\le e^{-\delta R^3},\qquad
   \|J_{x,R}\|\le \pi_x^{-1/2}e^{C R^3}.                        \tag{S3}
\]
The identity in the error bound denotes inclusion. Under a positive common floor on nonzero transition entries, (S1) holds simultaneously for every center of \(B_D(o)\) once \(R\ge C_o(1+D)^{d/(d+2)}\), with \(C_o\) sufficiently large. The length scale needed for this assertion is sublinear in \(D\), including in dimension four where the exponent is \(2/3\).

## 1. Descent of Rayleigh quotients with a norm estimate

Use (C5) of OC. We claim that for any unit \(v\) of Rayleigh quotient \(\lambda\) sufficiently large, some \(i\in\{0,\ldots,b\}\) satisfies
\[
     \|K A_i v\|\ge e^{-C\lambda},\qquad
        \frac{\langle L K A_i v,K A_i v\rangle}{\|K A_i v\|^2}
                                      \le\lambda-c_1\sqrt\lambda .\tag{S4}
\]
Let \(\epsilon,\eta,c_0\) be as in (C5) and choose a fixed small \(0<e_0<\min(\epsilon,\eta)\). If \(v\) has squared mass at least \(e_0/\sqrt\lambda\) below \(\lambda-e_0\sqrt\lambda\), take \(i=0\). Otherwise the negative first deviation of its spectral measure from \(\lambda\) is at most \(2e_0\sqrt\lambda\), by nonnegativity of the spectrum. Its positive first deviation is the same. Thus the squared mass outside \([\lambda-\epsilon\sqrt\lambda,\lambda+\epsilon\sqrt\lambda]\) is at most \(4e_0/\epsilon\). For sufficiently small \(e_0\), the normalized projection differs from \(v\) by so little that (C5) and the uniform norms of the multipliers give at least \(c_0/2\) combined squared mass for the actual \(A_i v\) below \(\lambda-\eta\sqrt\lambda\). Take one such \(i\) with at least \(c_0/(2b)\) there.

Either way \(w=A_i v\) has bounded norm and squared mass at least \(c_2/\sqrt\lambda\) below \(t=\lambda-e_0\sqrt\lambda\). Hence \(\|K w\|\ge c_2^{1/2}\lambda^{-1/4} e^{-\tau t}\). With \(t'=t+e_0\sqrt\lambda/4\),
\[
   \frac{\langle L K w,K w\rangle}{\|K w\|^2}
       \le t'+
          \frac{\|w\|^2\sup_{\nu\ge t'}(\nu-t') e^{-2\tau\nu}}
                  {c_2\lambda^{-1/2}e^{-2\tau t}}
       \le t'+C'\sqrt\lambda\,e^{-2\tau(t'-t)} .
\]
This proves (S4). Iterating after normalization reaches a fixed low Rayleigh bound \(\lambda_0\) in at most \(C_3(1+\sqrt\lambda)\) steps, since each high step lowers the square root by a fixed amount. The norm retained by the unnormalized product is at least \(e^{-C_4(1+\lambda)^{3/2}}\).

The unit vectors with Rayleigh quotient at most \(\lambda_0\) form a compact set by the form-domain embedding. Words in \(A_iK\) from the unit span densely in \(\mathcal H\), as explained in OC. By compactness a fixed finite list of such words has maximum absolute pairing at least \(\delta_0>0\) with each of the low vectors. Equivalently, some member \(B\) of a fixed finite list of products of \(K A_i\) gives \(|\langle1,Bv_{\rm low}\rangle|\ge\delta_0\) for each normalized descended vector.

## 2. Local replacement of the constant

Choose \(\kappa>0\) so small that the number of positive energies through \(\kappa t^{2/d}\) is at most \(t\) for all sufficiently large integers \(t\), by Weyl counting. With one factor for each distinct such energy put
\[
             p_t(z)=z^t\prod_{0<\lambda_j\le\kappa t^{2/d}}
                         \frac{z-e^{-\tau\lambda_j}}{1-e^{-\tau\lambda_j}} .
\]
Its degree is at most \(2t\), and its coefficient absolute sum is bounded independently of \(t\), since the infinite product of the upper factors \((1+e^{-\tau\lambda_j})/(1-e^{-\tau\lambda_j})\) converges by finite heat trace. The polynomial fixes one and kills the other low multipliers. Thus
\[
                 \|p_t(K)h_x-1\|\le
                    C\pi_x^{-1/2}e^{-\tau\kappa t^{1+2/d}} .    \tag{S5}
\]
Take \(t=\lfloor R/16\rfloor\) and choose \(c\) in (S1) sufficiently small. The right side is then eventually below \(\delta_0/(2\max_B\|B\|)\). Consequently the pairing in Section 1 can use \(p_t(K)h_x\) instead of \(1\), with lower bound \(\delta_0/2\) on the final normalized vector. Importantly this replacement is made **after** descent, so it only needs a fixed absolute accuracy.

Take \(a>0\) so small that the descent from energy \(3aR^2\), the fixed low word, and \(2t\) heat factors have total length at most \(R-\lfloor R/4\rfloor\). For any unit \(v\) of Rayleigh quotient at most \(3aR^2\), apply the preceding argument. Moving the operators to the atomic side uses the vector \(p_t(P)\mathbf1_x/\pi_x\), then the adjoints of the transferred words. The resulting atomic test is supported in \(B_{R-\lfloor R/4\rfloor}(x)\), with norm bounded by \(C\pi_x^{-1/2}\max(1,\max_i\|g_i\|_\infty)^R\). Its pairing with \(Uv\) has modulus at least \((\delta_0/2)e^{-C_5R^3}\). Cauchy–Schwarz gives
\[
             \|\mathcal P_{x,R-\lfloor R/4\rfloor}Uv\|
                            \ge \pi_x^{1/2} e^{-C_6 R^3}.        \tag{S6}
\]

## 3. Arbitrary inputs and a linear right inverse

Take \(\|u\|=1\), \(m=\lfloor R/4\rfloor\) and \(d_0=\|D_R u\|\). If \(d_0\le e^{-\delta R^3}\) there is nothing to prove. Otherwise \(w=K^m u\) has norm at least \(e^{-m\tau aR^2} d_0\) and Rayleigh quotient at most
\[
        2aR^2+
          \frac{\sup_{\nu\ge2aR^2}(\nu-2aR^2)e^{-2m\tau\nu}}
                                     {e^{-2m\tau a R^2}d_0^2}
       \le2aR^2+\frac{\exp(-2m\tau aR^2+2\delta R^3)}{2 e m\tau}.
\]
For \(\delta<\tau a/8\) this is at most \(3aR^2\) eventually. Apply (S6) to the normalization of \(w\). Since \(Uw=P^m Uu\) and the last \(m\) steps are contractions of propagation \(m\), the result is (S2).

For any unit vector \(v\in D_R\mathcal H\), (S2) implies that \(v\) is a sum of an element of the closed ball of radius \(e^{-\delta R^3}\) and \(U^*\) of an atomic vector supported on \(B_R(x)\) of norm at most \(\pi_x^{-1/2}e^{C R^3}\). This is the supporting-functional inequality of that convex set, which is weakly compact as the sum of two weakly compact sets. Take one such preimage for each element of an orthonormal basis of \(D_R\mathcal H\) and extend linearly. Both bounds lose at most a factor \(O(R^{d/2})\) by Weyl counting. The low compression is within exponentially small norm of the identity and can be inverted there with norm at most two, proving (S3) after adjusting constants.

Finally if every positive transition probability is at least \(\epsilon_0>0\), stationarity along any path from \(o\) gives \(\pi_x\ge\pi_o\epsilon_0^D\) for \(x\in B_D(o)\). This proves the last assertion. No lower bound on transition entries is needed in (S1)–(S6).
