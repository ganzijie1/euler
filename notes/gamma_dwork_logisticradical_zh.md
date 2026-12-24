# 端点 0 的素数指数检验

取[同时对数求积](gamma_dwork_logisticlogs_zh.md)的 \(C_0\)，\(W_j=D w_j\)。设
\[
 A_\ell=\sum_{j=0}^J W_j v_\ell((M/4+j)/M),\qquad
 d=\frac{2D}{\gcd(2D,(A_\ell)_\ell)} .
\]
只需取不超过 \(M/4+J\) 的素数。则 \(C_0^d\) 有理，且 \(d=[\mathbb Q(C_0):\mathbb Q]\)。事实上 d 为取得有理幂的最小正指数，另一方面 \(C_0\) 的共轭都是它乘单位根，取范数的绝对值得到次数次幂有理。

若 \(\gamma\) 有理，存在 \(c_\gamma>0\) 使对充分大 N 上述整数 \(d>c_\gamma\sqrt N\)。所以找到无穷多个 N 和合适的权重使 \(d=o(\sqrt N)\) 就可排除有理性。这一必要条件只需以下两项估计
\[
 h(C_0)=O(\log N),\qquad
 |\log C_0+\gamma|\le \exp(-5N\log N+O(N)).
\]

## 积分下界

设 \(\gamma=u/v>0\)，u,v 是固定正整数。记 \(R=C_0^d,\ r=ud/v\)。则 R 为分母至多 \(\exp(O(d\log N))\) 的有理数，且
\[
 |R-e^{-r}|\le\exp(-5N\log N+O(N))
\]
当 \(1\le d\le c_\gamma\sqrt N\) 时成立。取
\[
 P(t)=t^N(ud-vt)^N/N!,\qquad
 I=\int_0^r e^{-t}P(t)\,dt=A-e^{-r}B.
\]
这里 \(A=\sum_j P^{(j)}(0), B=\sum_j P^{(j)}(r)\)，两者均为整数，因为在 r 处展开有 \(P(r+s)=(-s)^N(ud+vs)^N/N!\)。直接由二项式展开得 \(|B|\le\exp(2N\log N+O(N))\)。取中间三分之一区间作下界，在全段取最大值作上界，得到
\[
 \exp(-N\log N-O(N))\le I
 \le r\left(\frac{e u^2d^2}{4vN}\right)^N.
\]
选 c 足够小使括号不超过 \(1/2\)。于是 \(A-RB\) 严格为正，又至多 \(2r\,2^{-N}\)。而其分母至多 \(\exp(O(\sqrt N\log N))\)，矛盾。

## 为什么只做有理线性同余还不够

如果全部 \(W_j\) 同时整除一个大因子，矩条件本身会产生限制。另一方面目标只要求素数赋值加权和 \(A_\ell\) 被整除。求解时还必须控制舍入前后的各高阶差分系数，使实精度和高度界同时保持。前篇没有给出能达到所需公因子的权重。
