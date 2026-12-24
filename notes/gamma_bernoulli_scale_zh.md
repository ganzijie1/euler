# 整数尺度的圆分项给出对数逼近

取 \(q\ge2\)，写 \(a_j=4\sin^2(\pi j/q)\)，\(1\le j\le q-1\)。则
\[
 R_q(Y)=\frac{g(qx)}{g(x)}=q\frac{\tanh(x/2)}{\tanh(qx/2)}
 =1+\sum_{j=1}^{q-1}\frac{Y}{Y+a_j}.
\]
由[圆分主项](gamma_bernoulli_poles_zh.md)的留数，成对根的合并留数是 \(-2a_j\)。若 \(q\) 偶数，\(j=q/2\) 对应的单独项留数为 \(-4\)，直接在 \(z=-1\) 展开可得。两边在无穷远均趋于 \(q\)。

取 \(q\mid n,\ n>m+1\)，用[逆差分](gamma_bernoulli_inverse_zh.md)的 \(U_k(n)\)。换元 \(x\mapsto qx\) 得
\[
 f_n-f_{n/q}-\log q
 =\int_0^\infty e^{-nx}(g(qx)-g(x))\,dx/x.
\]
令 \(s_k(q)=\sum_{j=1}^{q-1}a_j^{-k}\in\mathbb Q\)。则
\[
 0<(-1)^m\left(f_n-f_{n/q}-\log q-
 \sum_{k=1}^m(-1)^{k+1}s_k(q)U_k(n)\right)<s_{m+1}(q)U_{m+1}(n).
\]
余项是将 \(Y/(Y+a_j)\) 展成有限几何和后乘 \(g\) 积分得到的。

## 消去一个素数的首批极点

对奇素数 \(p\mid n\)，令 \(B=1/g\)。将[逆差分逼近](gamma_bernoulli_inverse_zh.md)中 \(B\) 替换为 \(B-R_p+1\)。新逼近
\[
 J_m(n)=f_{n/p}+\sum_{k=1}^m(-1)^{k+1}(a_k+s_k(p))U_k(n)
\]
的目标是 \(\gamma+\log(n/p)\)。原来的余项与上述几何余项相加，符号相同。由圆分分离，系数在 \(p\) 处的分母指数至多 \(2k/(p(p-1))+O_p(1)\)。

对固定 \(p\) 和 \(n/m\to t>1\)，新余项的绝对值为
\[
 \exp\left(-m\left[(t+1)\log(t+1)-(t-1)\log(t-1)
 -\log(4/a_1)+o(1)\right]\right).
\]
上界由第一遗漏项，下界只取 \(a_1\) 项并将积分限制到 \(z=e^{-x}=(t-1)/(t+1)\) 附近。在此区间几何余项中的因子 \(a_1/(a_1+Y)\) 有正下界，故指数一致。这也量化了去掉首批极点对实误差的影响。
