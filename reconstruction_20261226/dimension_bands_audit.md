# TG audit and higher-harmonic continuation

26 December 2026. The earlier [TG](torus_growth.md) and its dependencies have been left unchanged.

## Assessment of TG

The extension to the three cutoffs \(s=1,2,3\) is valid. Every retained coordinate frequency is \(0,\pm1\), so the one-frequency identities in [C7](dimension_count_full.md) tensor on the entire continuum \(L^2\) space. The only possible overlap of the unseen spectrum with the desired threshold is controlled by
\[
       \max(\theta^{256},\eta\theta^{254},\eta^4)<\eta^3 .
\]
The first term is the unobserved mean channel, the second comes from the two first-frequency coefficient spaces, and the last from all higher channels. Independence of the four factors gives this same bound on any tensor sector containing an unseen factor. The shell multiplicities 9, 33 and 65 include the unit. The missed coincidence information on the atomic side is compatible with geometric uniqueness on the smooth side because only the latter can replace positive propagations by the identity using heat injectivity.

I independently read the parameter comparison, support and multiplier formulas and ran the TG function from [new_checks.py](new_checks.py). The exact inequalities, conditional signed arrows, pair normalizations and shell counts passed. The reported bound on the relative kernel correction was \(1.40354\cdot10^{-16}\). The proof of compactness obstruction with comparable masses in Section 3 of TG also checks out. For clarity there, “support degree” counts the number of destinations of the stochastic matrix, while 1404 is the elementary graph degree in TG.

One minor wording correction is useful in [C5, Section 1](dimension_count_tree.md). The intersection \(S_1\cap S_2\) contains types 1 **and** 2. The marked interaction between the two channels occurs only at type 1. At type 2 the corresponding conditional multiplication entry is zero. Thus the displayed averages and the subsequent proof are correct. The statement about the intersection being exactly type \(n\) applies for \(n\ge2\). [TB, Section 2](dimension_bands.md) makes this distinction explicit.

## New results

1. [TB](dimension_bands.md) gives a relatively short proof for any harmonic order \(L\) at a chosen dimensionless time of size \(O(1+\log(L+1))\). Consecutive blocks have width \(L\), and a bounded finite cubic law realizes every multiplication entry simultaneously, including repeated indices.
2. [TA and TW](dimension_bands_anytime.md) handle arbitrary independently specified \(L\), radius and **positive time**. They use overlapping profiles on the cluster tree and conditional laws with values close to ordinary phases. A single graph and one transition work at all cutoffs \(s\le (L+1)^2-1\). One can also use one graph with commuting transitions for any compact interval of positive times. There is no continuous-time semigroup assertion on the hidden space.
3. [TF](dimension_bands_flat.md) covers all closed connected flat manifolds, with a separate construction for a general convolution density and a finite permutation lift for arbitrary flat holonomy.
4. [TN](dimension_bands_sphere.md) uses a condition on the integer labels of eigenfunctions under multiplication. It covers every round sphere and real projective space, and finite products of those examples and circles at arbitrary fixed finite cutoffs and positive steps.
5. [TS and TD](dimension_bands_stability.md) give uniform control of arbitrarily long words with a bounded number of repeated instants, and a lower bound on the number of actual destinations required for a small operator-norm multiplication defect.

The strongest common statement is existence for the given finite-band observation protocol on a countable bounded-degree graph of finite propagation. The graph can be quite large even locally. The construction is calibrated to the chosen continuum and does not identify all microscopic multipliers or recover pointwise multiplication at coincident instants. Fixed-time comparisons never require sending the elementary graph length to zero.

## Verification

Run `python -B dimension_bands_checks.py` in this directory. The script passed the TB parameter and conditional-index tests for \(L=1,2,3,11,64\), the TA inequalities and the successive squared-frequency shell counts \(9,33,65,89,137,233,297,321\) for \(L=2\), signed exponent tests at five types, and numerical boundary and cubic tests. The real cubic test uses a finite auxiliary example. The spherical extension check differentiates the harmonic polynomials directly through degree six and checks the branching dimension count up to degree 19 in several dimensions. The flat quotient example checks an integral order-three matrix on a four-torus, preserving a skew cometric, with a translation of one third along a fixed axis and the asserted permutation lift. These checks address the indicated finite formulas. They do not replace the analytic arguments for the full infinite transition, arbitrary waits or all cutoff orders.
