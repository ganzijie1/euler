# 保持分母与节点时改变局部极限

沿用[局部极限](gamma_fredholm_local_zh.md)和[扰动](gamma_fredholm_perturb_zh.md)的记号，\(q=p^h,\ P=p^{h-1},\ m=(q-1)/2,\ d=(p-1)/2,\ p\ge5\)。下述扰动只用原有 \(j/q\)，清分母的倍数仍为 \(D_m\)。

令 \(g_v(j)=F_v(1-j/q)-F_v(1+j/q)\)，补 \(g_v(0)=0\)。写 \(a=2\lfloor d/2\rfloor+1,\ L=aP\)。存在只依赖于 \(p\) 的整数 \(b\)，\(-d\le b\le d-a\)，使
\[
 V_v=\Delta^L g_v(bP),\qquad
 V_p\in\mathbb Z_p^\times,\qquad
 |V_\infty|\le\exp(-H(2/5)q+O(\log q)),
\]
其中 \(H(t)=-t\log t-(1-t)\log(1-t)\)。

## 选择起点

在 \(-d\le k\le d\) 上定义
\[
 f(k)=k\log_p k/p\bmod p,\quad f(0)=0.
\]
必有某个 \(b\) 使 \(\Delta^a f(b)\ne0\)。否则这 \(p\) 个值可由次数至多 \(a-1\) 的模 \(p\) 多项式 \(R\) 表示。对 \(|k|\le\lfloor d/2\rfloor\) 有
\[
 R(2k)-2R(k)=2k\log_p 2/p\bmod p.
\]
有 \(a\) 个不同的点，故这是多项式恒等式。一次系数比较迫使 \(\log_p2/p\equiv0\bmod p\)。然而 \(2d=p-1\)，有 \(R(2d)=R(-1)=0\)，而
\(2R(d)\equiv(p-1)\log_p(p-1)/p\equiv1\bmod p\)，矛盾。

## 局部差分

有 \(V_p\equiv-2\Delta^a f(b)\bmod p\)。局部展开给出
\[
 g_p(j)=\frac{2j}{q}\left(1-\log_p j-R_0(q/j)\right)
\]
其中 \(R_0\) 是前文的 Bernoulli 余项。线性项被差分消去，每个余项乘 \(j/q\) 已属于 \(p\mathbb Z_p\)。对 \(j=(b+r)P\) 的对数项，使用 \(\binom{aP}{rP}\equiv\binom ar\bmod p\)，恰得目标同余的右边。

对其余项写 \(i=rP+t,\ 1\le t<P,\ j=bP+i\)。有
\[
 \binom{aP}i\frac jP=a\binom{aP-1}{i-1}\frac ji,\qquad
 j/i\equiv1\bmod p.
\]
由 Lucas 同余，乘差分符号后右侧模 \(p\) 为 \(a(-1)^{a-1-r}\binom{a-1}r\)，只依赖 \(r\)。另一方面
\(\sum_{1\le t<P}\log_p((b+r)P+t)/p\bmod p\)
与 \(r\) 无关。因 \(v_p(t)<h-2\) 的项直接不变，\(t=p^{h-2}u\) 的改变量正比于 \(\sum_{u=1}^{p-1}1/u\equiv0\)。当 \(h=1\) 时此和为空。故这部分由交错二项式和消失。

## 实差分

对 \(\log\Gamma\) 用 Weierstrass 展开，常数和线性项消失。每个方向的第 \(n\) 项的绝对值为
\[
 \int_0^\infty e^{-x_n t}(1-e^{-t})^L\,\frac{dt}{t},
 \quad x_n\ge nq-dP .
\]
这是对 \(\log(nq\pm j)\) 取差分所得。把 \(n\) 求和，并用 \(1/t\le1/(1-e^{-t})\) 与 \(1/(1-e^{-qt})\le1/(1-e^{-t})\)，得
\[
 |V_\infty|\le2\mathrm B(q-dP,L-1)
 \le 2\mathrm B(q-dP,dP-1).
\]
Stirling 公式与 \(2/5\le d/p<1/2\) 给出所述界。

## 任意局部极限

令 \(J_h=D_m/p^{h-1}\)，这是 \(p\) 进单位。对任意 \(\xi\in\mathbb Z_p\)，可取 \(0\le n_h<p^{3h+3}\) 使
\[
 X_v=T_v(1,q)+n_h V_v/J_h,\qquad
 X_p-T_p(1,q)\equiv \xi\bmod p^{3h+3}.
\]
修正项在乘以 \(D_m\) 后的系数均为整数。相邻两层的差仍保持原来模 \(p^{3h}\) 的首项。并且
\[
 D_m|X_\infty-T_\infty(1,q)|
 \le \exp(-H(2/5)q+O(\log q)).
\]
由于 \(H(2/5)=0.6730\ldots>(3\log3)/2-1=0.6479\ldots\)，清分母后修正项仍指数小于原误差。该结论保留节点范围、清分母倍数及实误差主项。它只保持低于 \(L\) 次的多项式矩，原始系数的全部 \(2m\) 次精确求导条件能唯一确定系数。
