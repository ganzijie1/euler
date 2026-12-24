# 用 Laguerre 系数展开含 J₂ 的积分

取[Gompertz 递推](gamma_gompertz_congruence_zh.md)的 \(Q_n,P_n,R_n=GQ_n-P_n\)。有
\[
 \gamma=\sum_{n\ge0}\frac{(1-n)R_n}{n!(n+1)!},\qquad
 \sum_{n\ge0}\frac{(1-n)Q_n}{n!(n+1)!}=-1/e,\qquad
 \sum_{n\ge0}\frac{(1-n)P_n}{n!(n+1)!}=-\operatorname{Ein}(1).
\]
首式在 \(n\ge2\) 后各项都为负。截到 \(N\) 的误差绝对值为
\[
 \frac{1}{(N+1)!}\exp(-2\sqrt N+O(\log N)).
\]

## 两组正交系数

用 \(e^{-t}dt\) 的标准正交归一 Laguerre 基。令 \(h_n,g_n\) 分别为 \(J_2(2\sqrt t),\log(1+t)\) 的系数。由标准生成函数和 \(a>0\) 时
\[
 \int_0^\infty e^{-at}J_2(2\sqrt t)\,dt=1-(1+1/a)e^{-1/a}
\]
得
\[
 \sum_{n\ge0}h_n z^n=\frac{1-(2-z)e^{z-1}}{1-z},
 \qquad e(h_n-h_{n+1})=(1-n)/(n+1)! .
\]
Laplace 公式可由 Bessel 级数积分直接得到。另一方面 \(g_0=G\)。对 \(n\ge1\) 用 Rodrigues 公式分部积分，再用一次分部积分，得
\[
 g_n=-\frac1n\int_0^\infty e^{-t}\frac{t^n}{(1+t)^n}\,dt
 =\frac{R_n}{n!}-\frac{R_{n-1}}{(n-1)!}.
\]
代入[贝塞尔积分](gamma_derangement_bessel_zh.md)，用 Parseval 恒等式及移项得首式。由 \(R_n/n!\) 正且递减，以及前篇给出的指数估计，用首个舍去项作下界，用后续阶乘和作上界，得到尾项量级。

## 分离有理坐标

令 \(I,C,W\) 同贝塞尔积分笔记。由 \(Q_n\) 的公式，
\[
 F(z)=\sum Q_n z^n/(n!)^2=e^zI(z).
\]
所求第二式的左边为 \(2\int_0^1F(t)dt-F(1)\)。逐项积分，利用[错排数公式](gamma_derangement_zh.md)得到
\(\int_0^1F(t)dt=eC(1)-e^{-1}\)。再用 \(2C(1)-I(1)=e^{-2}\) 得第二式。第三式由 \(\gamma=\operatorname{Ein}(1)-G/e\) 推出。

分离后两组有理坐标的自然公分母为 \(N!(N+1)!\) 的因子。要使用这些截断排除 \(\gamma\) 有理，还须同时处理 \(G\) 及清分母代价。
