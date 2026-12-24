# 微分后首个非零矩的界

设 \(F\) 在割平面全纯，在 \(|\arg z|\le\pi-\epsilon\) 内有 \(|F|\ll1/\epsilon\) 对 \(0<\epsilon<1\) 成立。由 \(|z+t|\gg\epsilon(|z|+t)\)，[密度受控的 Stieltjes 积分](gamma_prevost_hardy_zh.md)满足这个条件。设 \(D=z\,d/dz\)，令
\[
 U(z)=\sum_{j,l\le d} a_{jl} D^l(z^j(1-z)^d F(z)),\qquad
 d=O(\sqrt n),\quad |a_{jl}|\le H.
\]
若前 \(n\) 个矩消失，则
\[
 \left|\int_0^1x^nU(x)dx\right|
 \le H\exp(-n\log16+O(n^{3/4}\log n)).
\]
允许把 \(D\) 换成 \(-D-1\)，因只增加 \(e^{O(d)}\) 的系数代价。

## 略缩小解析角度

令 \(a=2-n^{-2}\)，在右半平面取 \(z=s^a\)。在 \(|v|\le1/(4n^2)\) 对 \(z e^v\) 用 Cauchy 导数界，得
\[
 |U(s^a)|\le H\exp(O((d+1)\log n))(1+|s|)^{4d}.
\]
所以 \(U(s^a)/(1+s)^{4d+1}\) 在[半平面空间](gamma_prevost_hardy_zh.md)中的范数至多 \(H\exp(O((d+1)\log n))\)，由有界乘子性质即可。

取 \(k=\lfloor n^{3/4}\rfloor\)，定义
\[
 w(s)=(1+s)^{4d+1}(1+s/n)^{2k},\qquad
 T_j(f)=\int_0^1 x^j w(x^{1/a}) f(x^{1/a})dx .
\]
记 \(d_j\) 为 \(T_j\) 在前 \(j\) 个核之交上的范数。对 \(j\le n\)，仍有 \(d_j\gg16^{-j}\)。用[正交构造](gamma_prevost_cubic_zh.md)时把正权乘 \(w(x^{1/a})\)，将得到的割平面函数取在 \(s^a\) 上。其模至多 \(|s|^{a/2}/|1+s^{a/2}|^4\)，乘 \(1+s\) 仍一致有界。且 \(w\ge1\) 使下界保留。

## 体积上界的变化

在[原行列式](gamma_prevost_hardy_zh.md)里将 \(s^2,t^2\) 改成 \(s^a,t^a\)，Jacobian 改为 \(as^{a-1}\) 与 \(at^{a-1}\)。对 \(0<v<u\le1\) 有
\[
 \frac{u^a-v^a}{u^2-v^2}\le u^{a-2}\le (uv)^{-1/(2n^2)} .
\]
故在 \(n+1\) 行时每个变量最多多出 \(s^{-1/(2n)}\)。与 Jacobian 和原来 \(s^{-1/2}\) 合并，指数仍非负。因 \(w\le e^{O(d+1)}\)，得
\[
 \prod_{j=0}^n d_j\le e^{O(n(d+1))}16^{-n(n+1)/2}.
\]
最后取 \(0\le i<k\)，令
\[
 f_i(s)=s^{ai}U(s^a)/w(s).
\]
由 \(|s^{ai}/(1+s/n)^{2k}|\le n^{ai}\)，范数至多 \(H\exp(O((d+k+1)\log n))\)。其前 \(n-i\) 个矩为零，下一矩是待估量。将后 \(k\) 个估计相乘，使用体积上界及前 \(n+1-k\) 个 \(d_j\) 的下界，开 \(k\) 次方即得结论。

