# Evidence and open questions · 审读与待证问题

[Home](README.md) · [中文](README.zh-CN.md) · [Theorems](THEOREMS.md) · [Library](LIBRARY.md)

**Research manuscripts, 1 January 2027.** AI systems assisted with mathematical exploration, drafting, coding, review and editorial preparation. The companion volumes include mathematical reviews performed in separate passes within the project. No external peer review, formal proof-assistant certification or claim of priority is implied. References to independent checks in the manuscripts refer to these internal readings. The articles and volumes overlap.

## Results with separate internal checks

| Statement | Check and scope |
|---|---|
| [Jump-only criterion J](dcet22_delta/sharp.md) | [JA](dcet22_delta/audit_j.md) checks the proof for bounded reached multiplicities plus the stated rank or drift assumption. |
| [Sparse filling and tree criterion JJ, JT](dcet22_delta/packet.md) | [Tree check](dcet22_delta/check_jt.md) covers the overlap and frame qualifications. The implication preserves finiteness and can change the dimension. |
| [Spectral shifts QS](dcet22/uv_shift.md) and [visible dimension TV](dcet22/post_transverse.md) | [QS review](dcet22/hom_review_qs.md) · [TV review](dcet22/review_tv.md). The common bound on reached multiplicity is essential to these arguments. |
| [MP](dcet22/lead_packets.md), [PX](dcet22/post_paths.md), [VP](dcet22/post_visible.md) | [MP review](dcet22/hom_review_mp.md) · [PX review](dcet22/review_px.md) · [VP review](dcet22/review_vp.md). Retain the stated transition rank, path, frame and drift conditions. |
| [Normal homogeneous spaces through effective dimension nine](dcet22/hom_low.md) | [H9 review](dcet22/depth_review_hom.md). No extrapolation to the remaining case in dimension ten. |
| [Aspherical classification](dcet2/review_frequency.md) and [full-rank extension](dcet21/lead_lifts.md) | [AR](dcet2/audit_aspherical.md) · [HS](dcet21/hom_audit_as.md). The result concerns the stated all-order high-rank regimes. |
| [Whole-operator cost](dcet2/duality_dimension.md) and [scalar threshold](dcet21/localdual_poles.md) | [UDR](dcet2/review_duality.md) · [AP](dcet21/audit_poles.md). The operator notion of locality differs from stochastic heat propagation. |

## Further review needed

The following extensions warrant separate checks before reliance. The list is selective. A review of a main result does not automatically cover a later extension in the same chapter.

- **2.2 and addendum.** The spectral-packet extension QT, finite comparison results DC and DZ in full generality, H10 and DPE, LW4, the later periodic sphere analysis, RGn, broader signed-flow constructions, operator capacity examples, and the unreviewed extensions of JA. See the [2.2 volume index](dcet22/README.md) and [addendum index](dcet22_delta/README.md).
- **2.1.** The sharper orbitwise bounds AN1–AN2, AGC, ASJ2, RMx, NF and the general homogeneous lower bound AO. See the [2.1 index](dcet21/README.md).
- **2.0 and earlier.** The immersion extension IA was a later addition. The final two chapters of the December 27 volume are incomplete. Some earlier conjectures and bounds were sharpened in the later volumes.

## Dynamics and fractal functions

[Results, hypotheses and open cases](dcet-dynamics-20270101/CHECKPOINT.md) · [Chapter index](dcet-dynamics-20270101/README.md) · [Preceding edition](dcet-fractals-chaos/README.md)

## Fractals and prediction

[Chapter guide](dcet-fractals-chaos/README.md) · [Scope of the results and open questions](dcet-fractals-chaos/CHECKPOINT.md)

## Questions still open

1. Which local relations suffice for exact classification when reached multiplicities grow without the hypotheses in JJ?
2. Can the worst-case five-observation minimum on a smooth four-manifold at rational time rank two be four, or is three universal?
3. Is the minimum for the square four-torus at one step with compact multiplication errors 13, 14 or 15?

**中文说明**　本研究采用 AI 辅助推导、写作、计算和内部交叉审读。表格列出经单独审读的主要结果及限制。内部复核不代替外部同行评审，有限计算也不能验证无限量词。未审读的加强命题单列于上，包括十维齐性空间候选、部分动力学上界与算符容量构造。谱重数无界时的一般精确维数、四维双时间秩的五阶最坏值、紧乘法误差下四维环面的最低维数仍然开放。
