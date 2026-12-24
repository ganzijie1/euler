# 正交展开的平方和条件与素数分块

用[整数矩](gamma_moment_rounding_zh.md) \(m_k\) 和如下首一多项式
\[
 P_0=1,\quad P_1=t,\qquad P_{j+1}=tP_j-j^2P_{j-1}.
\]
定义线性泛函 \(\ell_x(1)=2+x,\ \ell_x(t^{2k})=m_k\ (k>0),\ \ell_x(t^{2k+1})=0\)。则
\[
 \sum_{n\ge0}\left(\frac{\ell_x(P_{2n})}{(2n)!}\right)^2<\infty
 \quad\Longleftrightarrow\quad x=\gamma .
\]
事实上 \(P_j(t)/j!=p_j(t/2)\)，见[双曲正割正交展开](gamma_paired_hankel.md)。对 \(x=\gamma\)，该泛函由实轴上密度 \(g(|t|)/2\) 表示。相对权 \(\operatorname{sech}(\pi t/2)/2\)，密度之比平方可积，因为 \(\pi/2<2\)，故适用 Bessel 不等式。其余 \(x\) 增加的数列为 \((x-\gamma)(-1)^n\binom{2n}n/4^n\)，平方和发散。

## 模素数

对奇素数 \(p\)，写 \(\epsilon=(-1)^{(p-1)/2}\)，则
\[
 P_p(t)\equiv t^p-\epsilon t,\qquad
 P_{rp+s}\equiv(t^p-\epsilon t)^r P_s\pmod p,\quad 0\le s<p.
\]
第二式由递推在整倍下标处重启。第一式在 \(\mathbb F_{p^2}\) 中取 \(i^2=-1\)，代入 \(t=i(2l+1),\ 0\le l<p\)。生成函数
\[
 \sum_{j\ge0}P_j(t)z^j/j!=\frac{e^{t\arctan z}}{\sqrt{1+z^2}}
 =\frac{(1+iz)^l}{(1-iz)^{l+1}}
\]
在该代入下系数是高斯整数，乘 \(p!\) 后给出 \(p\) 个不同零点。首一性即得结果。

若 \(p\ge7\) 不整除有理数 \(x\) 的分母，令 \(h=((p-1)/2)!\)。直接代入 \(m_k\) 并用 Wilson 定理有
\[
 \ell_x(P_{2p})\equiv10-2\epsilon h,\qquad
 \ell_x(P_{4p})\equiv229-2\epsilon h\pmod p .
\]
特别是除去 \(p=73\)，至少一个非零，对应的归一化系数的最简分母恰含 \(p^2\) 或 \(p^4\) 的相应幂。更强的是 \(h^2\equiv-\epsilon\)，故第一式为零要求 \(p\mid 25+\epsilon\)。对 \(p>13\)，第 \(2p\) 项分母一定保留 \(p^2\)。

[模算术核验](verify_gamma_moment_blocks.py)检查了 \(7\le p<300\) 的全部素数。分母大本身与实数平方和收敛相容。
