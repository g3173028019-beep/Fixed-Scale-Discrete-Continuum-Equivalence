# Independent audit of XP

**Verdict.** [Theorem XP](extended_profile.md) passes for the [RX](focus_rank_metric_example.md) comparison class. I found no defect in the variable masses, the simultaneous positive completion, the use of FMU or the endpoint classification. The argument uses strict positivity on each allowed edge. It gives no uniform lower bound on all positive entries.

## 1. The mean motion and the entry test

Write \(D_*=26\), \(w=1-6t\) and \(h_z=H((-z_1)_+)\). Each nonroot cell has exactly one parent one sup-radius closer to zero, with mass ratio \(\pi_z/\pi_{\rm parent}\le\rho\). Counting at most \(D_*^k\) cells at radius \(k\) gives \(1-t^2\le\pi_0\le1\). The mass of the children of any cell is at most \(t^2\) times its own mass. The directed parent part of the mean motion therefore has norm at most \(wt\), and the child part is its adjoint. The remaining symmetric off-diagonal entries are at most \(t/D_*\), with both row and column sums at most \(t\). Holding away from zero is between \(6t-wt^2-t\) and \(6t\), and at zero is at least \(1-wt^2\). Thus \(B\ge tI\) and its Rayleigh quotient on functions vanishing at zero is at most \(9t\). For \(f\perp1\) apply the latter to \(f-f(0)1\) and use \(B1=1\) and \(9t<1\) to get the same upper bound on \(1^\perp\).

Each off-diagonal edge has symmetric entry \(w\) or \(t/D_*\) times \(\sqrt{\min(\pi_z,\pi_{z'})/\max(\pi_z,\pi_{z'})}\). The sup-radius difference is at most one, proving (XP4) with a constant independent of all ramps. In the [FE §8](five_max.md) entry quotient the term needing control is
\[
 \frac{|C_z^{\mathsf T}\mathcal S_{a,zz'} C_{z'}|}{\widehat B_{zz'}}.
\]
The high operator is block diagonal across the root, the positive side and the separate strips. On root and positive-side edges the denominator has its ordinary fixed lower bound. On an edge of strip \(j\) carrying a high entry, \(|h_z-h_{z'}|\le b_jL_j/T_j\le\tau_*L_j/16\). The quotient there is at most
\[
                 C\,\operatorname{poly}(R)e^{-7\tau_*L_j/16}.
\]
On every remaining edge the numerator is zero, irrespective of the mass ratio. This proves uniform smallness since \(L_j\ge R\). The low heat-density estimate is already relative to the mean transition. Detailed balance and strict positivity on allowed outcome pairs follow at the same cutoff for both generators.

## 2. Uniformity of the array construction

Use the number of active low indices times the probe count, increased by one, as \(q=O(R)\), independently of \(\pi_0\). Inactive low columns keep their primary smooth entries and have zero residual. The active count gives \(\lambda_i\gtrsim R+i\) on the main high list. These are precisely the length and prefix bounds needed for [FMU §§2–4](five_mixed_upper.md) with exponent one. The target perturbation is uniformly \(O(\epsilon^2)\) by (FE6) and \(\|D\|\le\epsilon\). The main grouping stays in \(z_1>0\), where (XP3) changes the ordinary weight only by the bounded root normalization. The same grouping proves (XP6) and (FE14). The root covariance margin uses only \(1-t^2\le\pi_0\le1\). Hence choosing the actual prescribed vectors after fixing the strips creates no circular dependence.

In each square frame the \(m_j\) initial constraints suffice because \(D_j\) is scalar on that group. The adjacent elimination finishes by layer \(m_j+2N_j<l_j\). With \(\omega=e^{-\tau_*L_j/3}\), the omitted terms of the product of triangular inverses are bounded by \(\sum_{n\ge K_j}(n+1)\omega^n\le4(K_j+1)\omega^{K_j}\) for \(\omega\le1/2\). The claimed remainder follows by increasing \(L_j\). The polynomial part cannot move beyond row \(m_j+v\). By (XP9) all its rows precede the ramp, while later rows have the extra decay in (XP8). Consequently every slot after division by \(\sqrt{\pi_z}\) costs at most \(C e^{-3L_j^{3/4}/4}\|z'\|_2\) on a prescribed input \(z'\), by (XP7). The later rows even gain \(e^{-2L_j}\). At most two such slots occur per cell.

This proves the polynomial conditional-label bound used in §1. The combined Gram is \(C_1^2+D^2=I\), and the first component alone gives the required compression after its two \(C_1\) factors. The common cell covariance correction in (FE16) preserves orthonormality. The two path generators commute after the shared frame change, and the remaining channels use the same mean motion or diagonal heat values. Products thus preserve positive semidefiniteness, the strict complementary bound, the common killed discrepancy and all mixed fifth words.

## 3. Extended endpoints

The added lines in (XP2) are eventually negative at each fixed interior point. They can therefore supply an arbitrary allowed upward endpoint jump without affecting attainment in the interior. At a finite threshold the squared estimates for group \(j\), summed over its columns, are eventually at most \(C_{\rm mod}N_j e^{-3L_j^{3/4}/2}\). This is summable by (XP7). The main component retains exponential slack \(cx/2\) at \(x>0\), and \(x=0\) uses isometry.

At depth zero the last row lies beyond the ramp. Some terminal entry there has magnitude at least \(c_0 D_j/\sqrt{N_j}\). Conditional orthogonality and Hölder give exactly the stated lower bound. On a subsequence with \(\ell_j(x)>s+\varepsilon'\) its logarithm after smoothing is at least
\[
       \varepsilon'L_j-sL_j^{2/3}-L_j^{3/4}
                             -\tfrac12\log N_j-O(1)\longrightarrow+\infty .
\]
This uses no uniform slope bound on the lines and also treats an infinite endpoint. The attainment conclusion applies at each finite threshold separately, as stated.
