# 第二位同余中的指数项

固定 \(p\ge5\)。对 \(U=\sum u_n y^n\)，用形式变量 X 记录
\[
 \mathcal T(U)=\sum_{0\le d<p,\ q\ge0}(pq)!p^q u_{pq+d}\,y^d X^{[q]},\qquad X^{[q]}=X^q/q!.
\]
在 \(y^p=0\) 且 X 采用除幂基的环里逐系数模 \(p^2\) 运算。只处理变换后系数 p 整的级数。

这个变换模 \(p^2\) 保持乘积。余数相加不进位时，所需因子为
\[
 \frac{(p(i+j))!}{(pi)!(pj)!}=\binom{i+j}i R_{i+j}/(R_iR_j)
 \equiv\binom{i+j}i\pmod{p^2},
\]
其中 \(R_i\) 见[第二位公式](gamma_cm_dickmansecond_zh.md)。进位一次时多出一因子 p 和一整段连续 p 个整数的乘积，故贡献为零。

设 G 满足第二位公式、\(G(0)=0,\ G'(0)=1\)，并且 \((pq)!p^q [y^{pq}]G\equiv0\bmod p^2\) 对 \(q>0\) 成立。最后一条由[公分母界](gamma_cm_dickmaninverse_zh.md)可知。令
\[
 Z=X+p(X+3X^2/4),\qquad Y=y\exp Z .
\]
逐项展开即得 \(\mathcal T(G)=G(Y)\bmod p^2\)，右边只用低于 p 次的系数。

对 p 整的有理数 \(\lambda\)，另有
\[
 \mathcal T(e^{\lambda G})\equiv(1+p\lambda X)\exp(\lambda G(Y)).
\]
右边指数按 y 次截断在 \(p-1\)。验证时将原指数按各单项式分别展开。若下标 \(pj+d,\ d>0\) 的单项式用了 m 次，其贡献在变换后至少含
\(2\lfloor md/p\rfloor-v_p(m!)\)
个 p 因子，来自进位和阶乘商。若 \(d=0,\ j>0\)，则下界为 \(2m-v_p(m!)\)。对 \(d>0,\ m\ge p\)，由 \(v_p(m!)\le p\lfloor m/p\rfloor/(p-1)\) 可知只有 \(d=1,\ p\le m<2p\) 还需检查。此时若 \(j>0\)，额外的多项式系数 \((mj)!/(j!)^m\) 含 p，因为把 m 个等大的非空块从有序改为无序可再除以 \(m!\)。所以例外只来自 \(\exp(\lambda y)\)。取 \(m=p+r,\ 0\le r<p\)，
\[
 p!p\,\lambda^{p+r}/(p+r)!\equiv p\lambda\cdot\lambda^r/r!\pmod{p^2}.
\]
其余各因子用普通乘法即可，得到公式。

令 \(D=y\,d/dy,\ F=DG-Ge^G\)。则
\[
 \mathcal T(DG)\equiv(1+pX)(DG)(Y),\qquad
 \mathcal T(F)\equiv(1+pX)F(Y)\pmod{p^2}.
\]
第一式直接把下标 \(pq+d\) 分开，也可用 \(D+pX\partial_X\) 作用到 \(G(Y)\)。故原方程两边同时得到相同乘因子。这也解释了第二位系数的局限。若低次残差不为零，这条公式允许它依次传到高次。
[精确检查](verify_gamma_cm_dickmanjet.py) 在低次残差非零的级数上核对了 2034 组指数同余，并在 \(\lambda=1\) 时核对残差。
