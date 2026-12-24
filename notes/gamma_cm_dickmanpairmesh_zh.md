# 显式有理网格上的可行性

用[前篇](gamma_cm_dickmanpairdensity_zh.md)的 \(q,\lambda,c,M_k\)，固定任意紧区间 \(I\subset(1/2,1)\)。取
\[
 b_n=1+n^{-14},\quad a_j=b_n^j,\quad |j|\le n^{15}.
\]
对 \(q\in I\cap\mathbb Q\) 考察有限有理线性系统
\[
 w_j\ge0,\qquad \sum_j w_j a_j^k=M_k\quad(-1\le k\le n),\qquad
 \sum_j j w_j=0 .
\]
这里 \(M_{-1}=1/\lambda\)。则 q 等于 \(\gamma\) 当且仅当系统对所有充分大 n 可行。更定量地，有只依赖 I 的 \(\epsilon>0\)，使 \(|q-\gamma|\le\epsilon n^{-4}\) 时，对充分大的 n 系统一定可行。可行时允许只用 \(n+3\) 个节点，权重二进制位数以 n 和 q 的输入位数的多项式为界。

## 加权采样

以 \(\mu\) 记[尺度分布](gamma_cm_dickmanpaircost_zh.md)，写 \(d\nu=d\mu/x\)。任给
\[
 F(x)=P(x)+u x\log x,\qquad\deg P\le n+1,\quad\int |F|d\nu=1.
\]
则 \(|u|=O(n^4)\)。事实上在 \([0,1]\) 上 \(\nu\) 的密度有统一正下界。取 \(d=n+2\)，用移位 Legendre 多项式 \(R_d\) 测试，\(\sup_{[0,1]}|R_d|\le1\)，且
\[
 \left|\int_0^1 R_d(x)x\log x\,dx\right|
 =\frac1{(d-1)d(d+1)(d+2)}.
\]
由 Rodrigues 公式对 \(x^v\) 积分得到 \(\prod_{j=0}^{d-1}(v-j)/\prod_{j=1}^{d+1}(v+j)\)，再在 \(v=1\) 求导即可。因而 \(\int|P|d\nu=O(n^4)\)。

若 F 在网格上非负，则 \(\int Fd\nu\ge1-o(1)\)。为见此，分割 \([0,n^2]\) 为单位区间 J，每点在同区间内都能找到距离 \(O(n^{-12})\) 的网格点，包括首段和末段。Markov 不等式给出
\[
 \sup_J |P'|\ll n^2\sup_J |P|\ll n^4\int_J |P(x)|dx,
\]
第二个不等式由最大值点附近长度 \(\gg n^{-2}\) 的区间取得。各 J 上 \(\nu(J)\) 至多为密度下确界的统一常数倍，因为密度正比于 \(x^{c-2}\Gamma(3-c,x)\)，首段单独估计即可。于是 P 的采样误差在 \(\nu\) 下的积分为 \(O(n^{-12}n^4 n^4)\)。函数 \(x\log x\) 的相应点态误差为 \(O(n^{-12}\log n)\)，乘上 u 仍可忽略。

尾部利用首段的 \(\sup |P|=O(n^6)\)，在 \([0,1]\) 上用 \(n+2\) 个等距点插值得到 \(x\ge n^2\) 时 \(|P(x)|\le O(n^6)(C x)^{n+1}\)，由指数衰减该段绝对积分为 \(o(1)\)。所以负部积分为 \(o(1)\)，证明所需估计。

## 对偶检验

将 \(\int Fd\nu\) 改为 \(\int Fd\nu-u(q-\gamma)\)，恰将 \(x\log x\) 的指定矩变成 0。若 \(|q-\gamma|\le\epsilon n^{-4}\)，对网格上非负的非零 F，修改后的值仍严格为正。由有限维锥分离可用网格上的非负质量表示。把这些质量乘以节点即得 w。反向由前篇原点高度判据可得，沿任意无穷子列可行已经足够。最后从有理系数系统取最小支撑解，用 Cramer 公式估计位数。
