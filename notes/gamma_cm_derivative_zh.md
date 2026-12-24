# 正负位移之差给出第三个独立量

以 \(a>0\) 为变量，沿用[对数矩](gamma_cm_scale_zh.md)及[位移](gamma_cm_mixed_zh.md)。对 \(r\in(0,1/2)\cap\mathbb Q\) 定义
\[
 P_r=\frac1a\int_{\mathbb R}x f(x)(D(x+ra)-D(x-ra))\,dx .
\]
则 \(P_r=d\Delta_r/da\)。当 \(q=e^{-a}\) 是代数数时，对不同的 \(i,j\in(0,1/2)\cap\mathbb Q\) 以及任意上述 \(r\)，三数
\(\Delta_i,\Delta_j,P_r\) 代数独立。

## 导数

令 \(h(x)=e^x/(1+e^x)^2\)。在负位移处将下标换成相反数，利用 \(h(-x)=h(x)\) 和 \(\log(1+e^x)-\log(1+e^{-x})=x\)，得
\[
 P_r=-\sum_{k\in\mathbb Z}(k+r)h((k+r)a).
\]
这恰是 \(\Delta_r\) 的收敛级数的逐项导数。正负两式中 \((1-\gamma)K\) 相同，做差后消失。

## 代数独立性

令 \(L\) 为 \(\overline{\mathbb Q}(E_4,E_6)\) 的代数闭包。使用代数函数芽计算，再在指定的代数 \(q\) 处取值。记 \(D_q=q\,d/dq\)。按 Ramanujan 方程
\[
 D_q E_4=(E_2E_4-E_6)/3,\qquad
 D_q E_6=(E_2E_6-E_4^2)/2.
\]
因而在 \(L\) 上此导子可写为 \(E_2\delta/12+\partial\)，其中 \(\delta\) 按模权计次，\(\partial E_4=-E_6/3,\ \partial E_6=-E_4^2/2\)。两导子唯一延拓到代数扩张。按格子的缩放性质 \(\delta\Delta_r=\Delta_r\)。所以
\[
 P_r=-E_2\Delta_r/12-\partial\Delta_r.
\]
这里 \(\partial\Delta_r\in L\)。因 \(E_4,E_6\) 在取值点独立，代数函数的非零分母不会消失，所用关系可以取值。再由 [Nesterenko 定理](https://www.mathnet.ru/links/14cb2e3131de83d7fbb9a1cd521d43f3/sm158_eng.pdf#page=1)，\(E_2\) 超越于 \(L\)。因 \(\Delta_r\ne0\)，\(P_r\) 也超越于 \(L\)，结论成立。

