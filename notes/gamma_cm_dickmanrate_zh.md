# Dickman 正多项式逼近的最佳指数

沿用[归一化矩](gamma_cm_dickman_zh.md)。令 \(P\in\mathbb Q[x]\) 次数至多 \(2n\)，要求 \(P\) 在 \([1,\infty)\) 非负且 \(A(P)=\int_0^1 P(x)dx>0\)。设
\[
 R(P)=\frac{\sum_k [x^k]P\,m_k}{A(P)}.
\]
因为 \(\rho\) 在 \([0,1]\) 等于 1，所以 \(R(P)>e^{-\gamma}\)。本节证明
\[
 \log\inf_P\big(R(P)-e^{-\gamma}\big)=-(4+o(1))\sqrt{n\log n}.
\]
即使限于有理多项式的平方，主项也相同。该结论只限制次数，不控制约分后的分母。

## 尾权

记 \(w(x)=\rho(1+x)\)。有 \(\log w(x)\sim-x\log x\)。为自足起见，由 Dickman 方程积分得 \(u\rho(u)=\int_{u-1}^u\rho(t)dt\)，且函数正且递减。故对固定 \(0<h<1\)，
\[
 (h/u)\rho(u-1+h)\le\rho(u)\le\rho(u-1)/u .
\]
分别迭代到自变量至多 1，取对数再令 h 趋零即得。

## 任意多项式的下界

写 \(P(1+x)=U(x)^2+x V(x)^2\)，其中 U,V 为实多项式，次数至多 n 和 \(n-1\)。这是因为正根重数为偶，非正实根的线性因子有此表示，共轭非实根的因子为 \((x-|z|)^2+2x(|z|-\Re z)\)，且此类表达对乘法封闭。于是
\[
 A(P)\le\int_{-1}^0 U(x)^2dx,\qquad
 \int_0^\infty P(1+x)w(x)dx\ge\int_0^\infty U(x)^2w(x)dx.
\]

取固定 \(\epsilon\in(0,1/4)\)，令 \(\lambda=(1+\epsilon)\log n\)。在 \(0\le x\le n\) 有 \(w(x)\gg_\epsilon e^{-\lambda x}\)。把 \(U(y/\lambda)\) 按普通 Laguerre 多项式
\(L_j(y)=\sum_{k=0}^j\binom jk(-y)^k/k!\)
展开，它们在 \(e^{-y}dy\) 下正交归一（Rodrigues 公式分部积分）。令 \(B=\int_0^\infty U(x)^2 e^{-\lambda x}dx\)，则系数平方和为 \(\lambda B\)。由 \(|L_j(y)|\le\sum (j|y|)^k/k!^2\le e^{2\sqrt{j|y|}}\)，
\[
 |U(x)|^2\le(n+1)\lambda B e^{4\sqrt{n\lambda|x|}} .
\]
当 \(x\ge n\) 时，对充分大 n，指数 \(4\sqrt{n\lambda x}\le\lambda x/2\)。故 B 的这段尾部为 \(o(B)\)。在 \([-1,0]\) 同一估计给出 \(A(P)\le(n+1)\lambda B e^{4\sqrt{n\lambda}}\)。合并并令 \(\epsilon\to0\) 得到所需下界。
## 用分散的零点达到同一主项

现在取 \(\lambda=\lfloor(1-\epsilon)\log n\rfloor\)，令 \(T=\lceil n^{1-\epsilon/2}\rceil\)。由尾权渐近式，充分大时
\(w(x)\le e^{-(1+\epsilon/4)\lambda x}\) 对 \(x\ge T\) 成立。取固定整数 \(J>100/\epsilon\)，设
\[
 T_j=2^jT,\quad b_j=\lceil\lambda T_j/J\rceil,\quad
 F(x)=\prod_{j=0}^{J-1}(1-x/T_j)^{b_j}.
\]
总次数为 \(o(n)\)。在 \([0,T]\) 上 \(F(x)^2\le e^{-2\lambda x}\)。在 \(x\ge T\) 时，仅 \(T_j<x/2\) 的因子可能增大绝对值，所以
\[
 \log F(x)^2\le\frac{4\lambda}J\sum_{T_j<x/2}T_j\log(x/T_j)
 \le \frac{16\lambda x}J .
\]
最后一步用 \(y\log(1/y)\le\sqrt y\) 对 \(0<y<1\) 成立，再按公比 \(1/\sqrt2\) 求和。故在整个正半轴都有 \(wF^2\le e^{-\lambda x}\)。

令 \(m=n-\deg F\)，取 \(P(1+x)=F(x)^2L_m(\lambda x)^2\)。尾部积分至多 \(1/\lambda\)。另一方面在 \([-1,-1+1/\log n]\) 上 \(F(x)\ge1\)，且 Laguerre 展开各项非负。令 \(y=\lambda(1-1/\log n)\)，取 \(k=\lfloor\sqrt{my}\rfloor\) 这单独一项，则由 Stirling 公式
\[
 \log L_m(-y)\ge\log\frac{\binom mk y^k}{k!}
 =2\sqrt{my}+O(k^2/m+\log n).
\]
故 \(\log A(P)\ge(4\sqrt{1-\epsilon}-o(1))\sqrt{n\log n}\)。再让 \(\epsilon\) 下降至零即得。这里按每个固定 \(\epsilon\) 取极限，不要求 J 随 n 增大时估计一致。
## 约分后仍保留的素数幂

设 \(P\in\mathbb Z[x]\)，次数 d 是奇素数 p 的倍数，且首项系数不被 p 整除。由[矩同余](gamma_cm_dickman_zh.md)，
\[
 v_p\left(\sum_k [x^k]P\,m_k\right)=-d/p .
\]
因为首项独自达到此极部。又 \(v_p(A(P))\ge-\lfloor\log_p(d+1)\rfloor\)。故 R 的最简分母必含
\(p^{d/p-\lfloor\log_p(d+1)\rfloor}\)，其中只取正指数。

上节构造把 \(\lambda\) 改为不被 3 整除的最近正整数，所有渐近估计仍成立。将平方根多项式整体乘以 \(m!\prod_j T_j^{b_j}\)，得到首项系数为 \(\pm\lambda^m\) 的整数多项式，平方后不改变 R。于是对 \(3\mid n\)，即使已经约分，
\[
 \log\mathrm{den}(R)\ge (2n/3)\log3-O(\log n).
\]
任意次数上限可以先退到相邻的 3 的倍数。因而具有上述最佳主项的一族逼近也可以在约分后留下指数级大分母。这个结论只针对此构造和满足首项条件的多项式。



