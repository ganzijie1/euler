# 有指定误差方向的指数积分值

令 \(Q_0\) 为[远端伸缩构造](gamma_lift_remote_zh.md)的多项式。取固定 \(0<\alpha<1/3000\)，\(a=\lceil\alpha M^2\rceil\)，
\[
 Z(t)=t^a(1-t)^M,\qquad
 Q_\pm=Q_0\pm(Z(t)-Z(t^2)),\qquad
 H_\pm(z)=\sum_n[t^n]Q_\pm\,\operatorname{Ein}(nz).
\]
支撑上界仍为 \(P^2\)，系数绝对值和 \(e^{O(M)}\)，质量 1。新增项具有零对数值和零至 \(M-1\) 阶的消失条件。因此 \(H_\pm(z)=O(z^M)\) 在原点成立。对固定 \(x>0\)，
\[
 H_\pm(x)-\gamma-\log x
 =\pm\frac{e^{-ax}(1-e^{-x})^M}{ax}\left(1+O_x(1/M)\right).
\]
特别地，取 \(x=1\)，两侧误差严格非零，对数为 \(-\alpha M^2+O(M)\)。

证明用恒等式
\[
 H_\pm(x)-\gamma-\log x=\int_x^\infty Q_\pm(e^{-s})\,ds/s.
\]
其中 \(Q_0\) 部分至多为 \(\exp(-M^2x/1000+O(M))\)，二倍伸缩项至多为 \(e^{-2ax}/(2ax)\)。在主积分中置 \(s=x+v/a\)，除以给定主项后，被积函数为
\[
 e^{-v}\frac{x}{x+v/a}
 \left(\frac{1-e^{-x-v/a}}{1-e^{-x}}\right)^M.
\]
括号的 \(M\) 次幂在 1 和 \(\exp(Mv/(a(e^x-1)))\) 之间，积分后得到相对误差估计。

## 原点到端点的算术问题

若 \(\gamma=r\in\mathbb Q\)，则 \(H_\pm(1)-r\) 是有固定常数项的指数积分线性形式，确实可以指数小。其原点 Taylor 导数满足
\[
 H_\pm^{(k)}(0)=\frac{(-1)^{k-1}}k\sum_n [t^n]Q_\pm\,n^k,\qquad k\ge1 .
\]
这里的有限阶消失、整系数和对数消去都未给出对 \(H_\pm(1)-r\) 的独立下界。特别地，如果去掉质量要求，只取 \(Z(t)-Z(t^2)\)，则常数项为 0 且具有完全相同的误差主项。因此直接从高度、支撑和消失阶推出普遍的较强下界将遇到反例。
