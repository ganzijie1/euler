# 整数对数多项式与有理候选的第一处局部障碍

取互素整数 \(a,b>0,\ q=a/b\)。给定 \(C,B\in\mathbb Z[z]\)，次数不超过 \(N\)，\(C(1)=a,\ B(1)=b\)，写 \(c_j,b_j\) 为系数。取
\[
 P(t)=\sum_{j=0}^N\frac{t^j}{j!}(c_j+b_j(\log t-H_j)),\qquad
 D_N(a,b)=\inf_{C,B}\int_0^\infty |P(t)|e^{-t}dt.
\]
这些被积式均有积分 \(a-b\gamma\)。定义 \(d\) 为使下式无法在整数多项式中成立的首个正整数 \(k\)，此处不限制多项式次数
\[
 C(1+x)+(\log(1+x)-q)B(1+x)\equiv0\pmod{x^{k+1}}.
\]
有
\[
 D_N(a,b)=
 \begin{cases}
 \asymp_{a,b} N^{-d}, &\gamma=q,\\
 |a-b\gamma|+o(1), &\gamma\ne q .
 \end{cases}
\]
下面分别给出局部检验和实数证明。此判别尚需独立证明每个固定候选均不能实现第一种衰减。

## 如何计算 d

对 \(p\nmid b\)，\(B(1+x)\) 的常数项是单位。故需 \(\log(1+x)\) 至 \(k\) 次在 \(p\) 处整，恰好要求 \(k<p\)。反过来取 \(B=b\) 即可局部求解。对 \(p\mid b\)，\(C(1+x)\) 的常数项为单位，等价条件为
\[
 b/(a-b\log(1+x))
\]
至 \(k\) 次在 \(p\) 处整，反向取 \(C=a\)。这些条件合起来充分，因为截断后乘 \(b\operatorname{lcm}(1,\ldots,k)\) 得一个整数系数的有限线性方程组，其 Smith 标准形显示处处局部可解即整数可解。尤其 \(d\) 不超过首个不整除 \(b\) 的素数。

## 下界

记 \(\|P\|=\int |P|e^{-t}dt\)。对固定 \(k\) 有
\[
 \int t^k |P(t)|e^{-t}dt\ll_k N^k\|P\|.
\]
证明先令 \(t=Ne^u,\ 0\le u\le1\)，写 \(P(Ne^u)=\sum_{j=0}^N(\alpha_j+\beta_j u)e^{ju}\)。这些系数绝对值至多 \(e^{O(N)}\|P\|\)。事实上取 \(M=2N+2\)，在 \(u=v+i/M,\ 0\le i<M\) 取样，其中某个 \(0\le v\le 1/M\) 使全部样值绝对值和至多 \(M\int_0^1|P(Ne^u)|du\)，从而至多 \(e^{O(N)}\|P\|\)。它们是序列 \(\sum(A_j+iB_j)y_j^i\)，其中 \(y_j=e^{j/M}\) 且 \(A_j=e^{jv}(\alpha_j+v\beta_j), B_j=e^{jv}\beta_j/M\)。在 \(y_j\) 上作一次导数的 Hermite 插值，基多项式为
\[
 (1-2\ell'_j(y_j)(y-y_j))\ell_j(y)^2,\quad
 (y-y_j)\ell_j(y)^2
\]
其中 \(\ell_j\) 为 Lagrange 基。因 \(|y_i-y_j|\ge|i-j|/M\)，基多项式系数和至多 \(e^{O(N)}\)。将样值作为单项式上的泛函，作用在上述多项式上可分别提取 \(A_j,y_j B_j\)，即得系数界。因此在 \(t>CN\) 时，以充分大固定 \(C\) 可得 \(|P(t)|e^{-t}\le e^{-t/2}\|P\|\)，其余区间直接估计。

对 \(z=1/(1+s)\)，有
\[
 \int_0^\infty P(t)e^{-(1+s)t}dt=z(C(z)+(\log z-\gamma)B(z)).
\]
若 \(\gamma=q\)，前 \(d\) 阶中至少有一个 Taylor 系数非零，其分母整除 \(b\operatorname{lcm}(1,\ldots,d)\)。由矩界得 \(\|P\|\gg_{a,b}N^{-d}\)。

## 上界

无论候选是否成立，取 \(C=az^N,\ B=bz^N\)，由形状参数 \(N+1\) 的 Gamma 分布的对数方差 \(\sum_{l>N}1/l^2\) 得 \(D_N\le|a-b\gamma|+O_b(N^{-1/2})\)。

以下设 \(\gamma=q\)。固定一组达到 \(d-1\) 阶的 \(C_0,B_0\)，再取固定 \(l=2d+3\) 并置 \(J=\lfloor N/3\rfloor\)。将 \(F=C_0+(\log z-q)B_0\) 在 1 展开到次数 \(l-1\)，记所得多项式为 \(T\)，消失阶为 \(d\)。取整数 \(D=\lfloor N/(3l)\rfloor\)。存在实数 \(u_i\) 使
\[
 U(z)=\sum_{i=0}^{l-1}u_i z^{Di},\qquad
 U-T\equiv0\bmod (z-1)^l,\qquad \max |u_i|=O_{a,b}(N^{-d}).
\]
事实上改用 \(z=e^x\)，要求 \(\sum u_i i^k=D^{-k}(\partial_x^k T(e^x))_{x=0}\)，前 \(d\) 个右端为零，其余均为 \(O(N^{-d})\)，再解固定 Vandermonde 系统。

令 \(V=(U-T)/(z-1)^l\)，将其实系数各自取最近整数组成 \(\widetilde V\)。置
\[
 B=z^JB_0,\qquad C=z^J(C_0+(z-1)^l\widetilde V).
\]
次数、整性与首坐标符合要求。在变换端，需估计 \(z^{J+1}(U+(F-T)+(z-1)^l(\widetilde V-V))\) 的逆 Laplace 变换的一范数。第一项只需 \(\sum|u_i|\)。对 \(n\ge J\)，\(z^{n+1}(z-1)^l\) 的逆变换一范数至多
\[
 \sqrt{l!\,n!/(n+l)!}=O_l(N^{-l/2}).
\]
这是因为除以密度 \(e^{-t}t^n/n!\) 后，所得为 \((-1)^l L_l^{(n)}(t)/\binom{n+l}l\)，直接用 Laguerre 正交性。故取整项代价 \(O(N^{1-l/2})\)。

最后 \(\log z\) 的截断余项为
\[
 (-1)^{l-1}(z-1)^l\int_0^1\frac{v^{l-1}}{1+v(z-1)}\,dv .
\]
其中 \(z/(1+v(z-1))=1/(1+(1-v)s)\) 是概率测度的 Laplace 变换。与固定多项式 \(B_0\) 相乘后仍可用前述估计，少一个 \(z\) 只需将 \(n\) 降为 \(J-1\)。截断乘积的额外高次多项式也含因子 \((z-1)^l\)，所以 \(F-T\) 部分代价 \(O(N^{-l/2})\)。合并即证。

