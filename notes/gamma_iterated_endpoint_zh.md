# 一对相反指数的端点常数与对数独立性

在[嵌套积分](gamma_iterated_regular_zh.md)中选相反的指数，令
\[
 W_b(x)=e^{bx} E_1(bx)=\int_0^\infty\frac{e^{-bxt}}{1+t}\,dt,\qquad b>0.
\]
取有限部分时以 \(x\) 为统一的坐标。下式只需绝对收敛积分，且在零点可用函数本身的对数导数消去常数。写 \(D=x\,d/dx\)，有
\[
 K(b)=\frac12\int_0^\infty(\log x)^2 D^2 W_b(x)\,\frac{dx}{x}
     =\frac12(\gamma+\log b)^2+\frac{\pi^2}{4}.
\]

## 端点计算

当 \(x\downarrow0\) 时 \(DW_b=bxW_b-1\)，故 \(D^2W_b=O_b(x(1+|\log x|))\)。在无穷远由积分式换元 \(u=bxt\) 得 \(W_b,DW_b,D^2W_b=O_b(1/x)\)。又
\[
 D^2W_b= bx\int_0^\infty\frac{u e^{-u}}{(bx+u)^2}\,du>0.
\]
这里对 \(DW_b=-\int_0^\infty u e^{-u}/(bx+u)\,du\) 再微分即可。因此 \(D^2W_b\,dx/x\) 是概率测度。

在 \(0<s<1\) 分部积分两次，先对 \(x\) 作梅林积分给出
\[
 \int_0^\infty x^s D^2W_b\,\frac{dx}x
 =s^2 b^{-s}\Gamma(s)\frac{\pi}{\sin\pi s}
 =b^{-s}\Gamma(1+s)\frac{\pi s}{\sin\pi s}.
\]
零点二阶系数就是 \(K(b)\)。由 \((\log\Gamma)'(1)=-\gamma\) 及 \((\log\Gamma)''(1)=\pi^2/6\) 得所列公式。一阶系数为 \(-\gamma-\log b\)。

## 在 Schanuel 猜想成立的条件下

以 [OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 中的结论为前提，全部正有理 \(b\) 中至多一个 \(K(b)\) 为代数数。若两个不同的 \(b,c\) 都给出代数数，令 \(L=\log(b/c)\)，则
\[
 \gamma+\log b=(K(b)-K(c))/L+L/2.
\]
代回 \(K(b)\) 后得到 \(\pi^2\) 在 \(\overline{\mathbb Q}(L)\) 中，违反 \(L,i\pi\) 的代数独立性。

若 \(b_1,\ldots,b_m\) 是乘法独立的正有理数，则
\[
 \operatorname{trdeg}_{\mathbb Q}\mathbb Q(K(1),K(b_1),\ldots,K(b_m))\ge m .
\]
因为再加入一个 \(\gamma\) 后可代数地恢复 \(\pi\) 和所有 \(\log b_j\)。若上述 \(m+1\) 个矩存在任何非零有理多项式关系，便能推出 \(\gamma\) 超越。事实上若 \(\gamma\) 代数，此时超越次数须为 \(m+1\)。目前没有找到这样的关系，且 \(\gamma\) 与这些普通对数及 \(\pi\) 若代数独立，这样的关系就不存在。

## 不用 Schanuel 的部分

若 \(b,q\) 为正代数数且 \(q\ne1\)，则
\[
 K(bq^2)-2K(bq)+K(b)=\log^2 q
\]
为超越数，因非零代数数的指数超越。更一般地，在 \(\{bq^s:s\in\mathbb Q\}\) 上，至多两个 \(K\) 为代数数。若有三个，由二次插值得首项系数 \(\log^2 q/2\) 为代数数，矛盾。

还可用第一差分得到 \(\gamma\) 的无条件判据。若 \(q>1\) 为有理数，则
\[
 K(q)-K(1)=\gamma\log q+\tfrac12\log^2 q .
\]
故若左边为代数数，\(\gamma\) 必超越。若 \(\gamma\) 为代数数，则对任意这样的 \(q\) 左边必超越。后一推论允许所有有理 \(\gamma\)，无法据此排除它们。

将 \(t=\log x\) 后对 \(-65\le t\le65\) 数值积分，用 \(D^2W_b=y((1+y)e^y E_1(y)-1)\)，\(y=be^t\)。在 \(b=1/2,1,2,3\) 上依次得到约 \(2.4741211584,2.6339900622,3.2743119798,3.8716007653\)，与闭式的绝对差均小于 \(3\cdot10^{-23}\)。这是浮点复核。
