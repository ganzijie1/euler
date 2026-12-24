# 直接对欧拉常数的插值余项再作插值

对 \(h=1,2,3\) 取 \(f_n=\gamma-S(hn)\)，各列的指数衰减率为 \(h\lambda\)，其中 \(\lambda=\log(1+b^2)\)，\(b=\pi+\arctan b\)。令 \(c_k\) 为以 \(f_n\) 为节点值的 Newton 增量。

* \(h=1,2\) 时，不可能有 \(|c_k|\le e^{-\lambda k+o(k)}\)。因为[节点误差界](gamma_bt_nodeexponent_zh.md)会迫使 \(h\lambda\ge2\pi\)。
* \(h=3\) 时，确实有 \(|c_k|\le e^{-\lambda k+o(k)}\)，但若 \(\gamma\) 有理，非零 \(f_n\) 已经迫使其分母至少为 \(e^{3\lambda n+o(n)}\)。这高于[二项式平均](gamma_bt_nodeaverage_zh.md)所覆盖的增长率。因此有理假设本身没有提供所需的分母上界。

## 从节点衰减反推增量

若 \(|f_j|\le e^{-\tau j+o(j)}\)，\(\tau>0\)，取 \(s>1\) 满足
\[
 2s-\log\frac{s+1}{s-1}=\tau .
\]
则
\[
 \limsup_{k\to\infty} k^{-1}\log|c_k|\le -\log(s^2-1).
\]
事实上，插值多项式的常数项相减得到
\[
 c_{N-1}=\sum_{j=1}^N
 \frac{2N^2(-1)^{N-j}j^{2N-2}}{(N-j)!(N+j)!} f_j,\qquad N\ge2 .
\]
令 \(x=j/N\)，各项模的对数除以 \(N\) 一致地至多
\[
 2+2\log x-(1-x)\log(1-x)-(1+x)\log(1+x)-\tau x+o(1).
\]
这里 \(0\log0=0\)，阶乘的对数误差为 \(O(\log N)\)。该函数严格凹，最大值在 \(x=1/s\) 取得，代回即得。对 \(f_j=(-1)^j e^{-\tau j}\) 各项同号，取最接近 \(N/s\) 的一项便得等号。

对 \(\tau=3\lambda\)，有 \(4.49<b<4.50\)，\(3.05<\lambda<3.06\)，由单调性 \(s>4.78\)，故 \(\log(s^2-1)>3.08>\lambda\)。
