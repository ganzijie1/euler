# 用小系数的消矩多项式构造三次量级的有理幂

给定任意固定实数 s，存在正代数数 Z 和整数 d，满足
\[
 |\log Z-s|\le e^{-N\log N},\qquad h(Z)=O_s(\log N),\qquad
 Z^d\in\mathbb Q,\quad d=O(N^3\log N).
\]
可使 \(d\mid 2D,\ D=\operatorname{lcm}(1,\ldots,2N+1)\)，且 \(Z^d\) 只含 \(O(N^9)\) 以内的素因子。证明直接在对数上舍入，并可在最后补回伯努利矩。

## 可调大小的步长

用[抽屉原理](gamma_dwork_logisticrecurrence_zh.md)取 \(r\le 10N^2\log(N+2)+1,\ c_j\in\{0,\pm1\},\ c_0=1\)，满足 \(\sum_{j=0}^r c_j j^k=0\) 对 \(0\le k\le N\) 成立。置
\[
 F(x)=\sum_{j=0}^r c_j\log(x+j),\qquad x>0 .
\]
则 \(F(2/N)-F(1/N)=\log2+O((1+\log r)/N)\)。另一方面，\(x\ge N^4\) 时 Taylor 展开给出 \(|F(x)|\le2(r+1)(r/x)^{N+1}<e^{-1.5N\log N}/2\)。

给定 \(e^{-N\log N}\le Y\le1/4\)，取最后一个使 \(|F(x)|=Y\) 的 x，故 \(1/N\le x\le N^4\)。在 \(1\le u\le2\) 上，\(|F(xu)|\le Y\)。绕 \(u=3/2\) 展开每个对数，非恒定部分来自
\(\log(1+x(u-3/2)/(3x/2+j))\)，自变量增量绝对值不超过 \(1/3\)。截到 \(l=\lceil 4N\log N\rceil\) 次得到多项式误差至多 \(2(r+1)3^{-l}\le Y/N^3\)。由 Markov 不等式，截断多项式导数至多 \(4l^2Y\)。因此在 \(x\le x'\le x(1+N^{-4})\) 上
\[
 |F(x')-F(x)|\le Y/N
\]
对充分大 N 成立。

取 \(Q=\lceil N^4/x\rceil\) 和 \(m=\lceil Qx\rceil\)，则 \(x'=m/Q\) 合格，且
\[
 F(x')=\log\prod_{j=0}^r(m+Qj)^{c_j}.
\]
这里 \(Q\le N^5+1,\ m\le2N^4+1\)，全部底数不超过 \(O(N^8)\)，该有理数的对数高度至多 \(O(N^2\log^2 N)\)。

## 贪心乘积

选 d 为 2、3、5 的最大可用幂和一个适当的 7 的幂的乘积，使 \(N^3\log N\le d\le 7N^3\log N\) 且 \(d\mid D\)。先用 \(\log(3/2)\) 的整数倍逼近 ds 至误差小于 \(1/4\)。每当余差绝对值 Y 大于 \(e^{-N\log N}\)，应用上节并按符号选择该有理数或倒数，余差至少缩小 N 倍。至多 N 步后得到正有理数 R，满足
\[
 |\log R-ds|\le e^{-N\log N},\qquad
 h(R)\ll_s d+N^3\log^2 N .
\]
取 \(Z=R^{1/d}\) 即得结论。若另需匹配伯努利矩，在大至足以覆盖这些底数的网格上使用[联合权重](gamma_dwork_logisticjoint_zh.md)的证明。其短向量张成要求 \(b\ge4(N+1)^2\)，舍入代价 \(O(b2^N)=o(D)\)。实对偶估计只需先在 \(4(N+2)^2\) 的子区间上控制期望，再沿倍增估计各素数。于是有 \(\sum |W_n|=O_s(D\log N)\)。

以上构造仍对任意 s 成立。离[接近线性的无理性判据](gamma_dwork_logistichermite_zh.md)有差距。
