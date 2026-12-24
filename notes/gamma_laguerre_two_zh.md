# 两个拉盖尔坐标的齐次误差

沿用[指数估计](gamma_laguerre_exponential_zh.md)的记号。设 \(x=(u,v)\) 是非零整数行，\(\log\|x\|_\infty\le(h+o(1))N\)，其中 \(h\ge0\) 固定。则
\[
 \frac{|u Q(-1)+v(\theta Q)(-1)|}{F}\ge e^{-(h+o(1))N}.
\]
这个指数由二维抽屉原理可达。两个坐标除以 \(F\) 后均为 \(e^{o(N)}\) 以内，因为
\(q_{N-i}/F=\binom Ni/i!\le N^i/(i!)^2\)，其和不超过 \(e^{2\sqrt N}\)。在边长 \(\lfloor e^{hN}\rfloor\) 的整数方盒上把线性形式值排序，取相邻差即可。

## 证明

固定 \(\lambda>h\)，取 \(k=\lfloor\lambda N/\log N\rfloor,\ s=\lfloor\epsilon k\rfloor,\ a=N-k-2,\ L=N+k-s\)，其中 \(0<\epsilon<1/2\)。对 \(Y=(1,Q,\theta Q)^{\mathsf T}\) 取 \(p=(A,B,C)\)，用 \(A\) 消去次数 \(0\) 至 \(a\)，其余两列用 \(i!z^i\) 为基，次数至多 \(k\)。在 \(a<n<L\) 处有 \(2k-s+1\) 个方程，未知数有 \(2k+2\) 个。沿用短区间清分母的方法，取非零整数解，阶乘基系数大小至多 \(e^{o(N)}\)。于是
\[
 \|A\|_\infty\le Fe^{(-\lambda+o(1))N},\quad
 \max(\|B\|_\infty,\|C\|_\infty)\le e^{(\lambda+o(1))N},
 \quad DpY\in L!\mathbb Z[z]
\]
其中 \(D=e^{o(N)}\) 为正整数。这里可以越过 \(N\)，因为微分方程中没有 \(Z\) 项。

若 \(A=0\)，则 \(BQ+C\theta Q\) 的次数 \(0,\ldots,N\) 的系数全为零。按[四行证明](gamma_laguerre_single_zh.md)中的有理函数消元，分子次数至多 \(2k+1\)，得 \(B=C=0\)，矛盾。若 \(BQ+C\theta Q=0\)，同理不可能。设二阶方程的解 \(U\) 满足
\(cA+BU+C\theta U=0\)，其中 \(c\) 是常数。仍由四行证明中的 Wronskian 论证，\(U\) 为 \(Q\) 的常数倍。又 \(BQ+C\theta Q\) 与 \(A\) 不成比例，否则由低次消失可知 \(pY=0\)。下面排除这一情形。

从最高次往下看，令 \(w=1/z,\ V(w)=w^N Q(1/w)/F=\sum_{j=0}^N\binom Nj w^j/j!\)。若 \(pY=0\)，则
\[
 b(w)V(w)+c_1(w)wV'(w)=O(w^{2k+2}),
 \quad b(w)=w^k(B(1/w)+NC(1/w)),\quad c_1(w)=-w^k C(1/w).
\]
由拉盖尔多项式的正交性，\(V\) 有 \(N\) 个相异负根 \(-t_j\)。于是 \(wV'/V=\sum_j w/(w+t_j)\)。取 \(k+1\) 至 \(2k+1\) 阶系数，得到
\[
 \sum_j t_j^{-\ell}c_1(-t_j)=0,\qquad k+1\le\ell\le2k+1 .
\]
线性组合得 \(\sum_j t_j^{-2k-1}c_1(-t_j)^2=0\)。故 \(c_1=0\)，进而 \(b=0\)，矛盾。因此三个投影解线性独立。

以 \(\partial=z^2 d/dz\) 递推，前三行行列式非零，次数至多 \(a+2k+3\)，且被 \(z^L\) 整除。故递推至 \(s+5\) 阶在 \(-1\) 处张成三维，各列高度在上述估计基础上至多增加 \(e^{(2\epsilon\lambda+o(1))N}\)。由于 \(p_jY=\partial^j(pY)\)，各行内积仍保有 \(L!\) 整除性。

设 \(b_0=-uQ(-1)-v(\theta Q)(-1)\)。用 \((b_0,u,v)\) 补上两行得到非零行列式，替换第一列后知其绝对值至少为 \(L!/D\)。展开得
\[
 e^{((1-\epsilon)\lambda-o(1))N}
 \le (|b_0|/F)e^{(2\lambda+4\epsilon\lambda+o(1))N}
      +e^{(h+4\epsilon\lambda+o(1))N}.
\]
先取 \(\epsilon\) 充分小以排除第二项，再令 \(\epsilon\downarrow0,\lambda\downarrow h\)，即得断言。

所以[截断组合](gamma_laguerre_linear_zh.md)在 \(M,K=o(N/\log N)\) 且 \(S=0,\ R\ne0\) 时，若整数权重高度至多 \(e^{(h+o(1))N}\)，则 \(|R|\ge e^{-(h+o(1))N}\)。此时所有涉及 \(\gamma\) 的项已经消去。
