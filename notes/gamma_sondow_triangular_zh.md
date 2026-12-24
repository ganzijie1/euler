# 逐阶舍入将正积分的指数常数加倍

记 \(T_N=N\log\log N/\log N\)。对任意固定
\[
 0<\epsilon,\quad 0<\alpha,\qquad \epsilon+\alpha<2\log\varphi ,
 \qquad\varphi=(1+\sqrt5)/2 ,
\]
取 \(h=\lfloor\epsilon N/\log N\rfloor\)。对于每个整数 \(1\le l\le e^{\alpha N}\)，存在双次数至多 \(N\) 的整系数正分子，对数全部消去，质量为 \(lB_h\)，且
\[
 0<I\le \exp(-(2\epsilon+o(1))T_N).
\]
误差项关于 \(l\) 一致。保留[Jacobi 组合](gamma_sondow_jacobimass_zh.md)的实分子和三个平移，只改变最后取整的步骤。

## 在低次系数上逐阶修正

取整数 \(L=\lfloor N/(10h\log\log N)\rfloor\)，令
\[
 A(v)=\left|\frac1L\sum_{j=0}^{L-1} e^{ij\theta}\right|^{4h},
 \qquad v=\sin^2(\theta/2).
\]
它是有理系数多项式，次数 \(2h(L-1)=o(N)\)。有 \(A(0)=1\)，且
\[
 0\le A(v)\le\min(1,(L^2v)^{-2h}).
\]
令 \(u=1-x,\ v=1-xy,\ \mathcal D=-(1-u)\partial_u\)，记
\[
 Z_{j,a}=u^a v^{j+1-a}-uv^j,\qquad 2\le a\le j+1 .
\]
在 \([0,v]\) 上有 \(|\mathcal D Z_{j,a}|\le(a+1)v^j\)，且 \(\mathcal D\) 与乘以 \(A(v)\) 可交换。

按前篇记号，未乘 \(R(t)\) 的目标实分子写成
\[
 lB_hF_h+T(v)+\mathcal D U,\qquad
 T=\sum_{j=h}^k t_jv^j,\qquad U=\sum_{j=h}^{k-1}\sum_{a=2}^{j+1}u_{j,a}Z_{j,a}.
\]
第一项已是整数。取 \(E=8N^2\)。依次对 \(h\le j<2h\) 进行下面两项操作。

* 对当前的 \(u_{j,a}\)，取最近整数与该值之差 \(\delta_a\)，向 \(U\) 加入 \(\sum_a\delta_a A(v)Z_{j,a}\)。因 \(v^s Z_{j,a}=Z_{j+s,a}\)，这一步只改变第 \(j\) 层和更高层，并使第 \(j\) 层全为整数。
* 取 \(\delta\in[E,E+1)\) 使当前 \(t_j+\delta\) 为整数，向 \(T\) 加入 \(\delta A(v)v^j\)。

两项合计对分子增加的量逐点介于零和 \(2E A(v)v^j\) 之间。新增的最大次数至多 \(2h+2h(L-1)=o(N)\)，小于 \(k\)，故无需额外的次数预算。完成后，按同一方法对 \(2h\le j\le k\) 操作，将 \(A\) 换成常数一，\(j=k\) 时只处理 \(T\)。最终所有系数为整数，严格正性保留，增加量不超过
\[
 2EN(A(v)v^h+v^{2h}).
\]
每个改动都属于在一处消失的纯对角项或两端消失的纤维原函数的导数。乘 \(R\) 后质量、对数条件不变。

## 误差

原实分子在乘 \(R\) 后的积分为 \(e^{-\Omega(N)}\) 或更小。由 \(R(t)\ll_\eta(\log N)t^{m-1}\)，额外的积分至多为
\[
 O_\eta(N^3\log N)\left(
 \int_0^1 v^{h-1}\min(1,(L^2v)^{-2h})\,dv+
 \operatorname{Beta}(m,2h)\right).
\]
首项积分在 \(v=L^{-2}\) 处分开，至多 \(2L^{-2h}/h\)。第二项至多 \((2h/m)^{2h}\)。因 \(\log L\sim\log(m/(2h))\sim\log\log N\)，得到所述估计。

## 对最小积分判据的改进

在[指数差判据](gamma_sondow_exponentgap_zh.md)中可把 \(c_*\) 改成 \(4\log\varphi=1.924847\ldots\)。选取 \(A\sigma<2\epsilon<4\log\varphi\)，再取正的 \(\alpha<2\log\varphi-\epsilon\)。原有理逼近 \(X\) 由未取整的实分子给出，误差与 \(e^{\alpha N}\) 相乘后仍指数小，故网格论证不变。对有理情形选 \(2\epsilon>\rho\) 即可。

这里的改进在于有理项未指定时的绝对积分和无理假设下的条件构造。尚未无条件越过有理假设下的分母阈值。
