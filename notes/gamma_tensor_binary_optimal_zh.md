# 二倍差分的最优统一修正量

记 \(N>K\ge2,\ L_m=\operatorname{lcm}(1,\ldots,m)\)，\(D=L_{2N-1}, E=L_{2K-1}\)。给定 \(R\in D^{-1}\mathbb Z\)，可在下标 \([\lfloor N/2\rfloor,2N]\) 内加入整数系数 \(b_n\)，满足
\[
 \sum b_n=\sum b_n\log n=0,\quad \max_n|b_n|=O(N^2),
 \quad R+\sum b_n H_{n-1}=\operatorname{round}(ER)/E .
\]
因此最坏情形所需修正的绝对值恰为 \(\lfloor D/(2E)\rfloor/D\)。

## 证明

取 \(J=\lfloor N/2\rfloor\)，在 \(J\le j<N\) 处用[二倍差分](gamma_tensor_binary_zh.md) \(F(j)-F(j+1)=1/d_j\)，其中 \(d_j=2j(2j+1)\)。这些分母的最小公倍数是 \(D\)。因为从 \(2J\) 到 \(2N-1\) 的连续整数包含每个小于 \(2J\) 的正整数的倍数，而每对连续整数互素。

故 \(\delta=\operatorname{round}(ER)/E-R\) 是 \(1/d_j\) 的整数线性组合。为给系数加界，将任意一组系数 \(a_j\) 分别模 \(d_j\) 取最小绝对代表。残差为整数，绝对值至多 \(N\)。把它乘 \(d_J\) 加回第一个系数即可。也可将残差按每个位置加减一次 \(d_j\) 分摊，得到 \(O(N^2)\) 的界。每个下标最多来自四项，故展开后也为 \(O(N^2)\)。最坏误差由 \(D/E\) 个等距点到最近网格点的最大距离得到。

## 对无理性判据的影响

若初始整数向量的和为 \(S\)，对数为零，调和投影为 \(R\)，则修正后能达到最近的 \(E^{-1}\mathbb Z\) 点。设 \(|S\gamma-R|=o(1/E)\)，仍须证明 \(\operatorname{dist}(ER,\mathbb Z)\) 在合适子列趋于零且最终线性形式非零。对固定 \(S\)，若 \(\gamma\) 有理，则 \(E S\gamma\) 最终为整数，最近点正好给出零线性形式。
