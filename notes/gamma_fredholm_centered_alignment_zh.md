# 阶数对齐也是必要条件

在原节点 \(1,\ldots,n\) 和分母 \(B=D_n\) 上，考虑整数向量 \(a\)，令
\[
 P=\prod_{j=1}^n(\Gamma(1-j/B)/\Gamma(1+j/B))^{a_j},\qquad
 \sum|a_j|\le B^{1+o(1)},\quad
 |\log P-\gamma|\le\exp(-4n^2+o(n^2)).
\]
对固定 \(p\ge5\)，记 \(q=p^e\le 2n<pq,\ A=q/p,\ m_\pm=(q\pm A)/2\)。则沿任何满足上述条件的下标列，充分大时有如下限制。

* 若 \(n<m_+\)，则 \(X_p(P)\equiv1\bmod p\)。
* 若 \(n\ge(1+\epsilon)m_+\)（\(\epsilon>0\) 固定），则 \(X_p(P)\equiv0\bmod p\)。

## 先从实端恢复矩

令 \(z_j=a_j-B w_{n,j}\)。它对应的实对数也小于等于 \(\exp(-4n^2+o(n^2))\) 的量级。若不全为零，取最小的奇数 \(k\) 使 \(\sum z_j j^k\ne0\)。按[整数矩估计](gamma_fredholm_centered_minimum_zh.md)，该矩被 \(k!\) 整除。包括 \(k=1\) 时（此时系数为 \(2\gamma\)），首项绝对值至少为 \((k-1)!/B^k\)，尾项相对大小至多为 \(O(B^{-1+o(1)}n^2 e^n)=o(1)\)。故 \(k\ge2n-o(n)\)。

各 \(v^{(m)}\) 的第 \(m\) 个坐标为 1，右侧全为零，首个非零奇次矩在 \(2m-1\) 次。因此它们给出整格的一组基，且 \(z\) 的展开只含 \(m\ge n-o(n)\) 的方向。

## 局部限制

因 \(m_-\le(1-1/p)n\)，对固定 \(p\) 上述方向都超过 \(m_-\)。由[唯一高阶方向](gamma_fredholm_centered_isolated_zh.md)，只有 \(m=m_+\) 能改变模 \(p\) 的剩余类。两种所列情形下，前者在基中不存在该向量，后者该系数为零。故用[原网格的区间公式](gamma_fredholm_centered_window_zh.md)得到结论。

特别地，不存在保持这些条件且对全部充分大 \(n\) 在一个固定 \(p\) 处收敛的序列。若要在子序列上使 \(X_p\to2\)，必有 \(n\ge m_+\) 且 \(n/m_+\to1\)。因此[公共子序列](gamma_fredholm_centered_kronecker_zh.md)中对齐各 \(m_+\) 的做法具有必要性。

## 精确的同时实现条件

给定有限素数集 \(S\)，所有 \(p\ge5\)。存在同一条上述子序列使每个 \(X_p\to2\)，当且仅当对所有整数关系有
\[
 \sum_{p\in S}\frac{b_p}{\log p}=0
 \quad\Longrightarrow\quad
 \sum_{p\in S}\frac{b_p\log((p+1)/2)}{\log p}\in\mathbb Z.
\]
必要性由 \(\log n=\log((p+1)/2)+(e_p-1)\log p+o(1)\) 直接代入。反之，连续 Kronecker 定理说明目标点在直线流的闭包中。可取任意大的正时间同时逼近，再把时间略微增大，使各误差都从正侧趋于零。按前篇的单位方向与中国剩余定理选整数系数，逐步增加精度即可。该条件成立时，甚至可同时趋于任意指定的 \(p\) 进整数。Schanuel 的作用在于排除非平凡的整数关系。
