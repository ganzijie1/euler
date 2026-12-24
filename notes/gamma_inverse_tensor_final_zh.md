# 指定调和值的权重降到 \(d^d e^{O(d)}\)

固定整数 \(C\ge8\)，设 \(d\) 为充分大的偶数，\(M=Cd,\ L=32M,\ N=L(L+1),\ D=\operatorname{lcm}(1,\ldots,N)\)。对任意 \(b\in D^{-1}\mathbb Z\)，存在整数权重使
\[
 \sum w_n=0,\quad\sum w_n\log n=0,\quad
 \sum w_n n^{-h}=0\ (1\le h\le d),\qquad
 \sum w_n h_n=b,\quad h_n=H_n-1/(2n)
\]
且 \(n\le N+O_C(d^{3/4})\)，\(\|w\|_1\le(1+|b|)d^d e^{O_C(d)}\)。

## 每个大素数只用一个低阶差分

对 \(L<p\le N\) 选整数 \(i_0,j\) 使
\[
 2\le j<i_0,\qquad 2d<i_0=O_C(d),\qquad
 0<i_0j-p<j,\qquad i_0j-p=O_C(d^{3/4}).
\]
若 \(p\le d^{3/2}\)，取 \(j=\max(2,\lfloor p/(4L)\rfloor)\) 和 \(i_0=\lceil p/j\rceil\)。否则取
\[
 k=\lceil16L^2/p\rceil,\quad a=\lceil\sqrt{p/k}\rceil,\quad
 v=\lfloor\sqrt{a^2-p/k}\rfloor,\quad i_0=k(a-v),\quad j=a+v .
\]
此时 \(i_0\asymp L,\ j\asymp p/L\)，且 \(0<i_0j-p\le k(2v+1)\ll L^{3/2}/\sqrt p\ll_C d^{3/4}\)。后一个界未必小于 \(j\)。因此再固定所得 \(j\)，把 \(i_0\) 换成 \(\lceil p/j\rceil\)，既不增大间隙也不改变所需量级。严格正性来自 \(p\) 为素数。具体地 \(i_0\sim\sqrt{kp}\ge4L\) 而 \(j\le(1+o(1))(L+1)/4\)。

取 \(a_0=i_0-d-1\)，令
\[
 Z_p=\left(\prod_{p<r\le i_0j,\ r\ {\rm prime}}r\right)
 \Delta^{d+1}_{i=a_0}\big[i^d(e_{ij}-e_{i(j-1)})\big].
\]
这些方向均满足质量、对数与矩的齐次条件。乘上的因子至多 \(e^{o_C(d)}\)，故范数至多 \(d^de^{O_C(d)}\)。只有末项的 \(i_0 j\) 跨过 \(p\)，因为 \(i_0>j\)。故调和值 \(z_p\) 在 \(p\) 处赋值恰为 \(-1\)，且无更大素数分母。对 \(r>L\) 的素数，\(r^2\ge (L+1)^2>N+O_C(d^{3/4})\)，所以其分母指数至多为 1。

## 恢复精确目标

令 \(S=\prod_{r\le L,\ r\ {\rm prime}} r^{\lfloor\log_r(4N)\rfloor}\)，则 \(\log S=O_C(d)\)。令 \(B_d\) 为[半整数留数构造](gamma_inverse_tensor_residue_zh.md)的公因子。先用[矩形投影](gamma_inverse_tensor_projection_zh.md)取得 \(b\) 的某个整数表示。把该表示的各个系数对 \(SB_d\) 取余。留下的权重范数至多 \(d^de^{O_C(d)}\)，因为只有 \(O_C(d^2)\) 个方向且每个方向的范数至多 \(2^{d+2}L^d\) 乘以固定常数。

将剩余目标除以 \(B_d\)。所得有理数的分母只含大于 \(L\) 的不同素数。由大到小减去整数倍的 \(Sz_p\)，每步系数不超过 \(p\)，可以消掉相应素数且不会重引入已消去的素数或小素数。余下整数 \(u\) 满足
\[
 |u|\le(1+|b|)d^d e^{O_C(d)},
\]
只需用 \(|h_n|\le1+\log n\) 和前述范数上界。乘回 \(B_d\) 后，前面修正的范数仍在要求范围内。用半整数留数给出的奇数幂从大到小表示 \(B_du\)，其首个商至多 \((1+|b|)e^{O_C(d)}\)，后续各商不超过 \(3^d\)。这给出结论。

## 局限

叠加[双因子初始解](gamma_inverse_tensor_sharp_zh.md)即可指定质量 1 和任意允许的调和值，保持同一权重量级。初始解全部位于二次量级的下标，修正时则用到低至 1 的下标。因此不能把初始解的指数误差界直接用于修正后的解。
