# 统一舍入后权重的分母

对[集中矩网格](gamma_cm_dickmanpairfocus_zh.md)取 \(|q-\gamma|=o(W_n)\)，按[统一舍入](gamma_cm_dickmanpairround_zh.md)用充分大的常数 A，保留对数均值零。记 \(\widetilde M_k\) 为舍入后的矩，R 为满足条件的有理权重最小公共分母，则
\[
 \frac{84}{\pi^2}-\frac52-o(1)
 \ \le\ \frac{\log R}{n^2\log n}\
 \le\ 7+\frac{42}{\pi^2}+o(1).
\]

## 下界

写 \(B=n^{14}, A_0=B+1,\ b=A_0/B,\ d_k=A_0^k-B^k,\ L=\operatorname{lcm}_{k\le n}d_k\)。记舍入的矩分母为 Q。对应整数 Laurent 多项式 \(F(X)=R\sum w_j X^j\) 满足 \(F(1)=R,F'(1)=0\)。故 \(F(X)-R\) 被 \((X-1)^2\) 整除，代入 \(b^k\) 得
\[
 d_k^2\mid R h_k,\quad h_k=Q(\widetilde M_k-1)\in\mathbb Z.
\]
所有 \(h_k\) 非零。因为对数矩母函数在 \([0,n]\) 上二阶导数至少是 \(1/(N+n)\)，一阶初值为 \(o(W_n)\)，故 \(M_k-1\gg 1/N\)。于是 \(L^2\mid R\prod_{k=1}^n h_k\)，而 \(\log|h_k|\le\log Q+O(1)\)。

有 \(\log L=(42/\pi^2+o(1))n^2\log n\)。事实上由 \(\gcd(d_i,d_j)=d_{\gcd(i,j)}\)，每个素数幂的出现下标恰为首次出现下标的倍数。故
\[
 \log L=\sum_{k\le n}\sum_{l\mid k}\mu(k/l)\log d_l .
\]
用 \(\log d_l=l\log B+O(\log B)\) 和 \(\sum_{k\le n}\varphi(k)\sim3n^2/\pi^2\) 得所述估计。后一渐近由 \(\varphi(k)=\sum_{l\mid k}\mu(l)k/l\) 求和即可。代入即为下界。

## 有符号整数表示

令 \(P_s=\prod_{l=1}^s d_l,\ R_0=Q L P_n\)。构造整数 Laurent 多项式 F 使
\(F(1)=R_0,F'(1)=0,F(b^i)=R_0\widetilde M_i\)。
先取常数 \(R_0\)，对每个 i 使用一个因子
\[
 U_i(X)=(X-1)^2\prod_{1\le j\le n,\ j\ne i}(B^j X-A_0^j).
\]
在 \(b^i\) 的值为 \(\pm d_i P_iP_{n-i}\) 乘以只含 \(A_0,B\) 的整数次幂。逐素数幂数倍数可得 \(P_iP_{n-i}\mid P_n\)，且 \(d_i\mid L\)。所以
\(R_0(\widetilde M_i-1)/U_i(b^i)\in\mathbb Z[1/(A_0 B)]\)，分母整除 \((A_0B)^{O(n^2)}\)。由互素性，可写为整数 Laurent 多项式在 \(b^i\) 的值，绝对次数 \(O(n^2)\)。具体地用 Bézout 恒等式将 \(A_0^{-i}\) 写成 1 和 \(b^{-i}\) 的整数线性组合，对 \(B^{-i}\) 同理。分别乘回 \(U_i\) 后相加即得 F，其支撑在网格内。

## 全部系数为正

由[舍入稳定性](gamma_cm_dickmanpairround_zh.md)的证明，舍入后的矩泛函对非负于网格、按 \(E|P(X)+u\log X|=1\) 归一的函数仍至少为 \(1/2\)，且这些函数在网格上绝对值为 \(e^{O(n\log n)}\) 以内。故可先在所有节点各放 \(e^{-C n\log n}\) 的质量，剩余泛函仍非负，可由非负实系数表示。取这些质量之和得到实权重 \(w_j^*\)。

多项式 \(R_0\sum w_j^*X^j-F(X)\) 在 1 有二重零点，在所有 \(b^k\) 有零点，故是
\[
 (X-1)^2\prod_{k=1}^n (B^k X-A_0^k)
\]
乘以一个实 Laurent 多项式。将后者各系数舍入到最近整数，乘回再加 F。所得系数均为整数，支撑未扩大，各线性要求准确保留。每个系数误差至多为 \(2\prod(B^k+A_0^k)=e^{(7+o(1))n^2\log n}\)，而每个舍入前系数至少为 \(R_0e^{-C n\log n}\)。由 \(\log R_0=(7+42/\pi^2+o(1))n^2\log n\)，可见全部为正，证毕。

