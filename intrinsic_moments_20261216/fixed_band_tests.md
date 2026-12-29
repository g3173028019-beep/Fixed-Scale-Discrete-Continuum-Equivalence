# What fixed-band tests determine, and a second-order closure test

Controller working note, 5 November 2026. These are elementary finite-band deductions, not claims of new universal theorems. Their purpose is to connect a full coefficient recognition criterion to the original LARGE-SCALE question without silently assuming access to every smooth observable.

Fix one four-torus with angular coordinates theta_j of period 2pi and normalized Haar measure dmu. A separate microscopic spacing a>0 remains fixed. All mode bounds below are fixed integers. If physical radius R is supplied, the retained wavelength scale is of order R/L. No L->infinity, growing physical unit count, or a->0 is used.

## 1. Exact identifiability of a weight from quartic tests

Let L>=0 and

    V_L=span{exp(i n dot theta): n in Z^4, |n|_infinity<=L}.

For a real integrable coefficient w define Q_w(f)=integral w |f|^4 dmu for all f in V_L. Since these f are bounded, every test is finite.

**Lemma.** Q_w1(f)=Q_w2(f) for every f in V_L if and only if the Fourier coefficients of w1 and w2 agree at every k with |k|_infinity<=4L.

**Forward proof.** Put v=w1-w2 and f=sum_(n in cube) z_n exp(i n dot theta). The hypothesis says that the polynomial

    sum_(p,q,r,s) z_p z_q conjugate(z_r) conjugate(z_s)
         integral v exp(i(p+q-r-s) dot theta) dmu

vanishes for all complex z. Monomials in z and conjugate(z) are linearly independent as complex polynomials in their real and imaginary parts. The coefficient of z_p z_q conjugate(z_r) conjugate(z_s) is a nonzero permutation multiplicity (1,2,or4) times the displayed Fourier coefficient; coincident indices change the multiplicity but not the frequency. Hence every frequency p+q-r-s is determined. The fourfold sum/difference of the integer cube [-L,L]^4 is exactly [-4L,4L]^4, coordinate by coordinate.

**Reverse proof.** |f|^4 has no Fourier coefficient outside that 4L cube. Orthogonality therefore makes its integral against v vanish. This proves both directions.

This is a coefficient-identification theorem for one specified family of experiments. It does not say that a finite-dimensional Hilbert space is the complete microscopic system, or that every large-scale experiment has this form.

**Exact positive counterexample.** For fixed 0<|epsilon|<1 and any integer K>4L,

    w1=1,     w2=1+epsilon cos(K theta1)

are distinct smooth positive weights with identical quartic tests on V_L. Both remain at fixed nonzero scales. If desired, choose one finite R/a large enough that a<<R/K<R/L; even the invisible coefficient variation can lie above the microscopic scale.

If there is an independent prior condition that w has Fourier support inside the 4L cube, the tests determine w completely. Without that coefficient-class restriction they determine only the corresponding quotient by invisible Fourier modes. This is the precise additional hypothesis needed before a full pointwise weight criterion can be inferred from these tests.

## 2. Static band agreement does not establish autonomous dynamics

Let P_L be the orthogonal projection onto V_L, H0=1-Delta_ordinary, and

    H1=H0+epsilon cos(K theta1),   0<|epsilon|<1,   K>2L.

Here -Delta_ordinary is nonnegative. Both are smooth positive self-adjoint operators with domain H^2. The Fourier support calculation gives

    P_L H1 P_L=P_L H0 P_L.

Nevertheless their full evolution has different observable amplitudes. Start with the normalized constant function 1 and remove the common energy-one phase:

    A_j(t)=exp(i t) <1,exp(-i t H_j)1>.

A0(t)=1 exactly. For H1-1=-Delta_ordinary+epsilon cos(K theta1),

    <1,(H1-1)1>=0,
    <1,(H1-1)^2 1>=epsilon^2/2.

The latter follows because the derivative term has zero spatial average and
the average of cos^2 is 1/2. Therefore

    A1(t)=1-epsilon^2 t^2/4+O(t^3).

The error appears at second order despite exact equality of every compressed
generator matrix element. All parameters, including K and L, are fixed.

## 3. A finite-dimensional second-order test for exact compressed evolution

Let H be self-adjoint on a Hilbert space and P an orthogonal finite-rank
projection with range(P) contained in D(H^2). Set Q=I-P and A=PHP restricted
to range(P). Then the exact identity on range(P) is

    P H^2 P-A^2=(Q H P)^*(Q H P)>=0.

In particular, the following are equivalent:

1. P exp(-itH)P restricted to range(P) equals exp(-itA) for every real t.
2. The two sides have equal second derivatives at t=0.
3. Q H P=0.
4. range(P) is an invariant, hence reducing, subspace for H.

Proof: differentiating twice gives condition2 equivalent to vanishing of the
positive operator above, hence condition3. Under3, H acts on the finite
subspace by the Hermitian matrix A. Its eigenvectors are genuine eigenvectors
of H, so the spectral calculus proves1 and reducing invariance. Conversely4
immediately gives1. All differentiated vectors lie in D(H^2), so no formal
domain step is hidden.

This does not cover arbitrary nonorthogonal observation maps or nonlinear
quotients. It is a modest complete criterion for a particular fixed large-scale
linear state sector. The result is an elementary consequence of compression
and the spectral theorem, closely related to the earlier block-elimination
analysis. No originality claim is made.

## 4. The nonlinear analogue fails for the same concrete reason

Use the two positive weights in Section1 and continuum energies

    E_j(phi)=1/2 integral |grad phi|^2 dmu
             +1/4 integral w_j |phi|^4 dmu.

Their restrictions to V_L are exactly equal when K>4L. Hence their Galerkin
gradient vector fields on V_L are identical. That is not equality of the
projections of their unrestricted flows.

For the unrestricted real scalar equations

    phi_t=Delta_ordinary phi-w_j phi^3,   phi(0)=1,

the initial derivatives are phi_t(0)=-w_j and

    phi_tt(0)=-Delta_ordinary w_j+3 w_j^2.

Spatial averages therefore have equal first derivative -1, but second
derivatives 3 for w1 and 3(1+epsilon^2/2) for w2. Their mean fields differ by

    (3 epsilon^2/4) t^2+O(t^3).

Smooth coefficients and smooth initial data justify these short-time Taylor
coefficients; convex dissipative evolution also gives the familiar global
forward solution. The second derivative already suffices for the counterexample.
The mismatch is not a numerical error or a refinement effect. High modes are
created and return to the measured mean. An exact projected/Galerkin target
and an observed projection of a full target are different dynamical claims.

## 5. Relation to the recognition conditions

The full scalar coefficient theorem and its magnetic extension compare
operators relative to a complete prescribed multiplication algebra. They
remain valid. This note shows why their pointwise conditions cannot simply
be inferred from a smaller fixed-band observation set without extra structure.

The natural next questions are finite and testable: what coefficient class is
independently justified by microscopic rules; is the chosen large-scale sector
invariant under the actual dynamics; and, if it is not, what memory or additional
state data are required? These are not universal prerequisites for every form of
equivalence, but explicit questions in the present operator/field setting.

Verification: Fourier support and polynomial coefficients, positive compression
identity, and the two short-time derivatives were independently worked out here.
No numerical extrapolation, proof assistant, or claim of microscopic four-space
emergence is involved. The free lattice-to-torus calculus and standard elliptic/
subgradient inputs are referenced in the companion notes; these finite tests
are direct deductions rather than paraphrases of an uninspected theorem.
