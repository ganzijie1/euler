# 短向量余维的双边平方根估计

沿用[余维估计](gamma_cm_gregorycodim_zh.md)，取任意固定 \(\delta>0,\ d=N-\pi(N)\)。以 \(d\) 减去满足 \(L=S=0,\ H=P/t^2\) 为多项式且
\(\|H\|_\infty\le e^{-\delta\sqrt N\log N}\) 的消对数整数向量所张成空间维数，记为 \(r_N\)。则
\[
 (2\delta-o(1))\sqrt N\le r_N\le(4\delta+2\sqrt2+o(1))\sqrt N.
\]

## 下界

由[高阶 Markov 估计](gamma_cm_gregorysign_zh.md)，两端直到 \(\lfloor(\delta-\varepsilon)\sqrt N\rfloor\) 阶的 Taylor 系数都是绝对值小于 1 的整数，因而消失。事实上在 \(j\sim c\sqrt N\) 时，\(4^jN^{2j}/(2j)!\) 的对数为 \((c+o(1))\sqrt N\log N\)，该因子在所用范围单调递增。
各列 \(t^{N-a-1}(t-1)^{a-1}\) 在两端消失阶各不相同，因此从首尾各去掉 \((\delta-\varepsilon+o(1))\sqrt N\) 个下标。去掉的列使对数条件秩下降至多 \(o(\sqrt N)\)，因为保留下来的素数列仍给单位向量，首尾区间内的素数个数由 [Brun–Titchmarsh 不等式](https://encyclopediaofmath.org/wiki/Brun-Titchmarsh_theorem) 都是 \(O(\sqrt N/\log N)\)。令 \(\varepsilon\) 下降至零即可。

## 加权体积上界

固定 \(\varepsilon>0\)，取 \(m=\lceil(2\delta+\varepsilon)\sqrt N\rceil\)，保留 \(j_a=\min(a-1,N-a-1)\ge m\) 的列。在这些系数上要求消去对数、\(L=0\) 及 S 整。所得格秩 \(D\ge d-2m-2\)，对数余体积至多 \(N\log N+O(N)\)，由前篇同一论证得到。对每列取
\[
 h_a=(N-2)\mathcal H(j_a/(N-2))-\delta\sqrt N\log N-\log N,\qquad
 \mathcal H(x)=-x\log x-(1-x)\log(1-x).
\]
将全部 \(h_a\) 再减去 \(\log D\)，仍均为正。令 s 为保留列数，将各坐标乘 \(e^{-h_a}\)。只要变换后坐标绝对值均不超过 D，即有目标范数界，由积分估计自动有 \(S=0\)。

在格的实空间上取正交单位基，其变换后所有 D 阶子式中选绝对值最大者，指标集记为 I。变换后格投影到 I 上单射，完整余体积至多为该投影余体积乘 \(\sqrt{\binom sD}\)。在 I 的投影格上直接用单位立方体，拉回后其余各坐标由 Cramer 法则至多为 D。投影格的余体积对数至多
\[
 N\log N+O(N)-\sum_{i\in I}h_i .
\]

在投影空间中取半单位立方体，平移到格点数至少为其体积除以余体积的位置。取差得到单位立方体内至少
\[
 \exp\left(\sum_{i\in I}h_i-N\log N-O(N)\right)
\]
个不同格点。若它们张成 k 维空间，则再取 k 个给出单射的坐标，每个坐标取值数至多 \(3 e^{h_i}\)。因此 I 中最小的 \(D-k\) 个 h 的和至多 \(N\log N+O(N)\)。

全体列中最小的 \(\lfloor c\sqrt N\rfloor\) 个 h 之和为
\[
 (\varepsilon c/2+c^2/8+o(1))N\log N ,
\]
由 \(j_a=m+l\) 时每个 l 出现两次直接求和。故 \(D-k\le(2\sqrt2+o(1))\sqrt N\)。加回被删的列再令 \(\varepsilon\to0\)，得所求上界。
