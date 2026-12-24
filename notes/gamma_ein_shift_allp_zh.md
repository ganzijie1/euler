# 同一个移位差重现快衰减斜率与各素数的 Frobenius 斜率

令 \(P_n\) 为[有理移位矩阵](gamma_ein_shift_log_zh.md)，写 \(A_n=H_n-(\log P_n)_{00}\)，在节点取值坐标下用 \((\log P_n\,\mathbf1)_0\) 替换对数条目。固定素数 p，令 \(n=p^h\)。在复端使用主对数，在 p 端使用 \(\log_p p=0\) 的分支。则
\[
 L_{p,h}=\frac{A_n-p A_{pn}}{p-1}
 \longrightarrow
 \begin{cases}
 -\gamma&\text{复端},\\
 p\Gamma_p'(0)/(p-1)&\text{p 端}.
 \end{cases}
\]
这两个坐标与[指数积分联络](gamma_ein_dworkdirect_zh.md)中分别按 \(-\log x\) 和 \(-\log t\) 归一的斜率一致。两处极限采用不同的局部对数。这里并未构造极限的算术比较同构。

## p 端

二进情形见[二进移位差](gamma_ein_shift_morita_zh.md)。以下取奇素数 p，\(\pi^{p-1}=-p\)。在未加权二项式基中取
\[
 X=P_n/\pi,\quad C=(n)_n/\pi^n,\quad
 r_i=(-\pi)^i\binom ni/(2n-i)_i,\quad
 u_i=(X^i)_{00}=n^{\underline i}/\pi^i\quad(0\le i<n).
\]
有 \(X^n=-C(1+T)\)，其中 \(T=\sum_{i=1}^{n-1}r_i X^i\)。对 \(0<i<n\) 置 \(d_i=h-v_p(i)\)。用 Legendre 公式得
\[
 v_p(C)=-1/(p-1),\quad
 v_p(r_i)=d_i+s_p(i)/(p-1),\quad
 v_p(u_i)=d_i-s_p(i)/(p-1)\ge0.
\]
这是因为在 \((2n-i)_i\) 的乘积中，第 j 个距 \(2n\) 为 j 的数赋值为 \(v_p(j)\)。对 \(aX^i\) 赋权 \(v_p(a)-i/(n(p-1))\)。则 T 每项权至少 \(d_i+1/p\)，降次不减权。由特征多项式，X 的每个特征值赋值为 \(-1/(n(p-1))\)。故
\[
 n(\log_p P_n)_{00}=\log_p C+
 \sum_{k\ge1}\frac{(-1)^{k-1}}k(T^k)_{00}.
\]

## 将层数提高一次

以撇号表示将所有下标同时乘 p。写 \(G(x)=\Gamma_p(x)\)，\(b=G'(0)\)。分离各阶乘中 p 的倍数，由 \(\pi^{p-1}=-p\) 得
\[
 C'/C=G(2pn)/G(pn),\quad
 u'_{pj}/u_j=G(pn)/G(p(n-j)),
\]
\[
 r'_{pi}/r_i=
 \frac{G(pn)}{G(pi)G(p(n-i))}
 \frac{G(p(2n-i))}{G(2pn)}.
\]
这里 \(G(1+x)=-G(x)\) 对 \(x\in p\mathbb Z_p\) 成立，故平移一格的端点可还原。固定所有下标与 n 的比值，则三个比依次为 \(1+pbn+o(n),1+pbj+o(n),1-pbi+o(n)\)。降次展开的每条路径都有形式
\[
 \pm k^{-1} C^l u_j\prod_{\nu=1}^r r_{i_\nu},
 \qquad ln+j=\sum i_\nu,\quad r\ge k,\quad l<r .
\]
所以一次修正项抵消。

令 \(d=\max d_{i_\nu}\)。由 G 在 0 可微，固定素数时各比与 1 的差赋值至少 \(h-d-O_p(1)\)，且都是单位。单条路径的赋值由数位和次可加性至少为 \(2d-1-v_p(k)\)，因为 \(s_p(\sum i_\nu)=s_p(l)+s_p(j)\)，而若最大 d 只出现一次，j 的分母指数也是 d。另由权至少为 \(d+r-1-v_p(k)\)。两下界取平均，得到赋值减去 d 随 \(d+r\to\infty\) 一致趋于无穷。这也控制新出现的 \(d=h+1\) 的项。故相邻层级数之差除以 n 趋于零。

标量部分 \(\log_p(C'/C)/n\to pb\)。调和部分 \(pH_{pn}-H_n=p\sum_{j\le pn,\ p\nmid j}1/j\to0\)，由剩余类配对。合并即得公式。复端来自正积分。

[独立核验](check_gamma_ein_shift_allp.py)分别用整矩阵幂和 Dwork 递推的 64 项计算。对 \(p=2,3,5,7,11\) 的最高阶 \(pn=64,81,125,49,121\)，两种结果模 \(p^5\) 分别一致为 \(18,45,2650,11354,62568\)。低层的误差一般更大。
