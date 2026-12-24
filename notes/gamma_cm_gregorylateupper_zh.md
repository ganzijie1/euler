# 合并末段各行的小范数零方向

给定充分大的固定常数 A，令
\[
 D=\left\lceil A\, N(\log\log N)^2/\log N\right\rceil,\qquad r=N-1-D .
\]
则对充分大的 N，至少有 \(D/8\) 个线性无关的整系数多项式
\(E=X(1-X)^r G,\ \deg G\le D\)，满足
\[
 \sum c_a\log a=0,\quad L=S=0,\quad
 \|G\|_1\le e^{D/8},\quad \|P\|_{[0,1]}\le e^{-D/4}.
\]
与[末段下界](gamma_cm_gregorylatebarrier_zh.md)比较，在这一问题中上下两种 D 的尺度只相差 \(O((\log\log N)^2)\)。

## 压缩大素数条件

只使用 \(D/4\le j\le3D/4\) 的 \(g_j\)，先令各系数在 \([0,e^{D/10}]\) 内取整数。用 \(Y=(\log N)^2\)。对每个 \(q>N/Y\) 的素数，逐项记录所有 \(q\mid a\) 的 \(c_a\)。需记录的个数至多
\[
 \sum_{1\le k\le Y}\pi(N/k)\ll N\log\log N/\log N .
\]
每个这样的条件可以只用 \(O(D\log(N/D))\) 的对数代价记录。由[辅助多项式](gamma_cm_gregorylatebarrier_zh.md)，记录 \(R(a)\) 等价于记录 \(c_a\)。在任一整数点，\(R(a)\) 必被
\[
 B=\prod_{q\le D}q^{\sum_{l\ge1}\max(0,\lfloor D/q^l\rfloor-1)}
\]
整除，乘积遍历素数。因为每个降阶乘组合中两段合计长 D。同篇计数给 \(\log B\ge D\log D-O(D)\)。又 \(|R(a)|\le N^D e^{D/8}\)，故只需记录整数 \(R(a)/B\)，得到所述代价。

对 \(q\le N/Y\)，直接记录 \(\sum_a c_a v_q(a)\)。每个的对数代价 \(O(N)\)，合计 \(O(N^2/\log^3 N)\)。最后记录 S 模 1，由[通用分母上界](gamma_cm_gregorysmall_zh.md)，对数代价 \(O(N\log N)\)。全部记录值种数的对数至多
\[
 O\left(D\,\frac{N(\log\log N)^2}{\log N}
       +\frac{N^2}{\log^3N}+N\log N\right)<D^2/50
\]
只须先取 A 充分大。

## 取差

所有组合数对数为 \((1/20+o(1))D^2\)，取同一记录值最多的一类，固定其中一个并作差，得到至少 \(\exp(D^2/40)\) 个不同向量。若秩小于 \(D/8\)，取相同数量的单射坐标，至多可能有 \(\exp((1/80+o(1))D^2)\) 种取值，矛盾。

这些差向量消去对数且 S 为整数。由
\(P=t^{D+1}G(1-1/t)\)，每列范数至多
\(\exp(-D\mathcal H(1/4))\)，故有目标范数上界。因 \(L=0\)，由[积分估计](gamma_cm_gregorysmall_zh.md)知 \(S=0\)。所以这些合并后的小向量都不能改变截断和，且每个非零向量都必须变号。
