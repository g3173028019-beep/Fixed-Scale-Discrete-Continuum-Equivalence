# DCET · 离散—连续等价理论

**一个连续几何至少需要多少个离散坐标？**  
[English](README.md) · [定理导读](THEOREMS.md) · [九篇专题论文](PAPERS.md) · [证明卷索引](LIBRARY.md) · [DCET 2.2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/releases/tag/v2.2.0)

在光滑流形上选取一个有限谱带，记录热演化分隔开的多次观测。能否用离散点上的可逆 Markov 链，精确复现这些关联？基本间距保持为正，每一步的跳跃距离有统一上界。离散点的位置、稳态概率和观测函数的对应关系都要在构造中确定。

## 动力系统与分形函数 · 2027 年 1 月 1 日

**[10 页综合稿](dcet-dynamics-20270101/synthesis.pdf)** · [431 页证明集](dcet-dynamics-20270101/proofs.pdf) · [67 章索引](dcet-dynamics-20270101/README.md) · [下载本期合集](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/releases/tag/dynamics-2027-01-01)

一个实函数能透露多少动力学信息？本卷从曲线的几何、度量的选择和精确实现所需的空间维数三个角度研究这个问题。

- **熵与几何。** 对紧可度量空间上的连续自映射，优化度量所得的 HausLip 量要么等于拓扑熵，要么为无穷大。[连续区间映射与有限图映射](dcet-dynamics-20270101/interval.md)均取等号。[一般定理](dcet-dynamics-20270101/light.md)
- **从局部恢复整体。** 在二元热观测模型中，两幅分布函数图像只要有一段开弧在局部 C¹ 微分同胚下重合，便能恢复同一完整平稳概率律，至多交换两个符号。[局部反演](dcet-dynamics-20270101/arc.md)
- **四维还是五维？** 对标准平坦四环面的首个完整谱带，在规定的共同时间区间和谱条件下，有向实现最低需要四维，满足细致平衡则最低需要五维。[精确构造](dcet-dynamics-20270101/construction.md) · [逼近可逆性的代价](dcet-dynamics-20270101/construction2.md)

## 补充专著 · DCET 3.0 修订版

[**《固定间距下的离散—连续等价》英文版**](dcet3-revised/DCET-3.0-revised.pdf) 共 564 页、60 章。全书以同一个四维环面为例，解释为什么改变允许的观测就会改变实现所需的最低维数。Roth 与 Roth 提出的区间映射问题见[定理 59.7](dcet3-revised/DCET-3.0-revised.pdf#page=547)。

[阅读指南](dcet3-revised/README.md) · [数学索引](dcet3-revised/INDEX.md) · [参考文献](dcet3-revised/BIBLIOGRAPHY.md) · [PDF 和 LaTeX 源码](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/releases/tag/v3.0-revised-supplement)

**[D、N 增补卷集](SUPPLEMENTS.md)**　两卷共 324 章、3,181 页证明，另附两篇综合稿和 3.0 各章对应的原始证明入口。

## 分形、预测与离散维数 · 2026 年 12 月 31 日

**[5 页综合短稿](dcet-fractals-chaos/synthesis.pdf)** · [187 页证明集](dcet-fractals-chaos/proofs.pdf) · [51 章索引](dcet-fractals-chaos/README.md) · [下载本期合集](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/releases/tag/fractals-2026-12-31)

只记录 0 和 1，能辨认空间有几维吗？在标准平坦环面的一类余弦观测中，知道长度不超过 27 的各个符号串的精确概率，就足以辨认四个有效方向。另一族四维环面却可以在整个有限谱带的观测都相同的情况下，具有任意指定的非负测地流熵。

- [定理 23](dcet-fractals-chaos/binary.md) 将多个热演化时间的数据编码成一个二元过程。在允许自由选择有理秩足够高的时间组时，逐级有限检验给出指定维数下精确实现的充要条件。
- [定理 17](dcet-fractals-chaos/fiber-information.md) 定量刻画了弱余弦观测中，一个精确的预测概率能保留多少过去的信息。
- [定理 18](dcet-fractals-chaos/prescribed-entropy.md) 找到了上述环面例子中，首次探测到隐藏方向的谱带。

## DCET 2.2 · 2026 年 12 月 30 日

[22 页总报告](dcet22/report.pdf)　[17 页增补](dcet22_delta/proofs.pdf)　[439 页证明卷](dcet22/proofs.pdf)　[审读范围及未解问题](STATUS.md)

## 有限次实验能否确定一个全阶模型？

允许每次增加观测深度时更换离散模型，甚至更换时间列表。若所有模型的最大跳距与基本间距之比有共同上界，能否在相同维数下构造一个适用于全部观测阶数的模型？

增补稿的[定理 J](dcet22_delta/sharp.md)给出以下回答。连续端为闭连通光滑黎曼流形，取非平凡完整有限热谱带。要求可达谱重数一致有界，梯度代数在某一点满秩，或满足[横向漂移恒等式](dcet22/post_transverse.md)。每次有限深度检验使用的正时间列表，其有理秩大于候选维数 $n$，或包含无穷多个不同时间。

$$
J(n)\quad\Longleftrightarrow\quad B<\infty\ \text{ 且 }\ n\ge e+1.
$$

- $J(n)$ 表示任意大的有限观测深度都允许在 $n$ 维中实现，且跳距与间距之比有统一上界。
- $e$ 是观测函数经乘法和梯度内积生成的代数所能达到的最大微分秩。
- $B$ 是从任一输入能级出发，分别乘以各个观测基函数后，所有可达输出能级的总种数的上确界。

满足条件时，对每个指定的正时间紧区间，都能在原维数上构造一套适用于整个区间、全部阶数且截止谱完整的模型。观测值在单个模型内须有界，跨模型可以没有统一界。[内部审读](dcet22_delta/audit_j.md) · [直接取极限为何可能失败](dcet22_delta/compact.md)

## 多一个坐标能换来什么？

以完整可见的平坦四维环面为例。给定一个正热时间步，最多观测 $N$ 次，允许在每个深度重新选择模型。[最优跳距定理](dcet21/audit_patch.md)给出下列数量级。

| 离散坐标数 | 最小跳距与间距之比的数量级 |
|---|---|
| 3 | $N^{1/3}$ |
| 4 | $(1+\log N)^{1/4}$ |
| 5 | 统一有界 |

四维中的代价增长很慢，最终仍会超过任何固定上界。五维中可以用一套模型处理所有阶数。若换成[完整算符的酉对偶](dcet2/duality_dimension.md)，所要求保持的结构和最低维数也会改变。

## 阅读路线

| 问题 | 证明入口 |
|---|---|
| 第五次观测为何能排除一维？ | [平面构造](equivalence_20261227b/plane.pdf) · [泛型下界](equivalence_20261227b/lower.pdf) |
| 轻微改变度规能否排除所有有限维实现？ | [双轴几何](equivalence_20261227b/axes.pdf) · [万有覆盖可缩的流形](dcet21/lead_lifts.md) |
| 只能看到部分几何时，哪一维数起作用？ | [有效秩](dcet22/post_transverse.md) · [不可见纤维](dcet22/post_visible.md) |
| 当谱重数无界时还能得到什么？ | [谱分组判据](dcet22/lead_packets.md) · [树分解](dcet22_delta/packet.md) |

本项目使用 AI 辅助研究、推导、代码编写和交叉检查。全库 [1,326 章](chapters.tsv)包含不同版本的证明、内部审读、例子和未完成方向。章节数不代表独立定理数。成果尚未经外部同行评审，未作首创权认定。
