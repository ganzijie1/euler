# 在相邻分母条件下改变极限并保留所有幂次项

沿用[相邻整数层](gamma_cm_adjacent_zh.md)的记号。对任意实数 \(u\) 和任意固定 \(\delta>0\)，存在既约分母与 \(r_n\) 相同的有理数 \(s_n\)，对充分大的 \(n\) 满足
\[
 C_n(s_{n+1}-s_n)\in\mathbb Z,\qquad
 s_n-r_n=u+O\left(\exp(-c_\delta n/(\log n)^{1+\delta})\right).
\]
且 \(s_n-r_n\) 的分母只用 \(n^2/2<p\le n^2\) 的素数。因而可以取 \(u=\theta-\gamma\) 使极限为任意有理数 \(\theta\)。

## 在共同的层号同时替换素数

取 \(X=2^k,\ t\in[1,2],\ h_k=\sqrt X/k^{1+\delta}\)。对几乎所有固定 \(t\)，充分大时区间
\(I_k=(Xt-h_k,Xt]\)
内至少有 \(h_k/(2\log(2X))\) 个素数。事实上，[Zaccagnini 的短区间均方估计，第一页主定理](https://bibliotekanauki.pl/articles/1390756.pdf#page=1)取 \(\varepsilon(x)=0\) 后，切比雪夫不等式给出的例外测度为 \(O((\log k/k)^2)\)，可求和。

再排除 \(2I_k\) 内含整数平方的情形。候选平方数为 \(O(\sqrt X)\) 个，各自排除的 \(t\) 长度至多 \(h_k/X\)，总计 \(O(k^{-1-\delta})\)，仍可求和。故可固定 \(t\) 使两项要求最终同时成立。由于 \(I_{k+1}\subset2I_k\)，令 \(m_k=\lceil\sqrt{2^kt}\rceil\)，每个 \(p\in I_k\) 均满足
\[
 \lceil\sqrt p\rceil=m_k,\qquad
 \lceil\sqrt{2p}\rceil=m_{k+1}.
\]
对第一式使用上一层的排除条件。于是这些素数在所有 \(m_k\le n<m_{k+1}\) 上都属于所需区间。进入时 \(p\) 整除 \(C_{m_k-1}\)，离开时 \(2p\) 整除 \(C_{m_{k+1}-1}\)。

## 在每段上取一个有理数

令 \(P_k\) 为 \(I_k\) 内素数之积。由上面计数，\(\log P_k\gg h_k\)。取最接近 \(uP_k\) 的两个相邻整数作为候选 \(z\)，若不够可取最接近的 \(\#\{p\in I_k\}+1\) 个连续整数。对每个 \(p\mid P_k\)，要求 \(z\not\equiv P_k/p\bmod p\)。候选个数小于最小素数，每个条件至多排除一个候选，故有解。定义
\[
 s_n=r_n+z/P_k,\qquad m_k\le n<m_{k+1}.
\]
因 \(pr_n\equiv-1\bmod p\)，禁用的恰是引发约分的剩余类。误差至多 \((h_k+2)/P_k\)。换段时两个分母都整除对应 \(C_n\)，段内增量与原来相同，证毕。

该对照只保留相邻差分的分母约束。在换段的下标仍改变了差分的实际数值。由 \(m_k\asymp2^{k/2}\)，到 \(N\) 为止只有 \(O(\log N)\) 个这样的下标。

