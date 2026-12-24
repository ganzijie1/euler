# 临界区间的指数余项

令 \(D=N!,\ g_a=e(\operatorname{Ein}(1)-a)\)，a 为固定有理数，\(T=\sum_{i<N}(-1)^ii!\)。对任何固定 \(A>0\)，充分大的 N 满足
\[
 \min_{1\le l\le\sqrt D e^{AN}}l\left\|l\frac{g_a-T}{D}\right\|_{\mathbb Z}
 \ge e^{-C_{A,a}N}.
\]
若欧拉常数有理，取 \(a=\gamma\) 即得[正积分](gamma_quantum_tail_zh.md)的同一下界。

由[半阶以下的证明](gamma_quantum_lowtail_zh.md)，仅需处理 \(l\ge\sqrt D e^{-A_0 N}\)，其中 \(A_0\) 固定。选最接近的整数，得到 \(v\equiv lT\bmod D\)，满足 \(|v-g_a l|/D\) 等于所需整数距离。可以假定 \(|v-g_a l|\le D/l\)，从而 \(|l|,|v|\le\sqrt D e^{A_1N}\)。

## 预先消去无穷远条件

取大的固定 B，令
\[
 J=\left\lceil N/2+BN/\log N\right\rceil,\quad
 n=N-J,\quad d=J-n,\quad
 k=\lfloor(2-\epsilon)d\rfloor,\qquad\epsilon=1/100 .
\]
在[四列插值](gamma_quantum_four_zh.md)中，对 q 和 t 只用 \(d+1\) 个基元
\[
 q_r(x)=\sum_{i=0}^n\binom ni\frac{x^{i+r}}{(i+r+1)!},
 \quad 0\le r\le d.
\]
这些基元最低次数互异，且由[差分恒等式](gamma_quantum_lowtail_zh.md)满足全部 n 个无穷远条件。乘 \(\operatorname{lcm}(1,\ldots,J+1)\) 后阶乘基系数为整数且至多 \(e^{O(N)}\)。相应 p、r 列的阶乘基分母还能由同一最小公倍数吸收一次，因为 \(\binom ji\) 的每个素数赋值至多 \(\lfloor\log_p j\rfloor\)，这是逐层相减阶乘赋值得到的。故全部零点条件清分母后系数至多 \(e^{O_a(N)}\)。

剩余 \(2(d+1)\) 个未知数和 k 个方程，超出比例有正下界。抽屉原理给出对数高度 \(O_a(N)\) 的非零解，常数与固定 B 无关。因 \(k>d+2\)，四列的非退化证明适用。用[行下标和估计](gamma_quantum_uniform_zh.md)选取四个在 1 独立的提升行，下标之和至多 \(2d-k+O(1)\)。

## 行列式中的常数

第 i 行清分母后，高度至多
\(J!\exp(i\log N+O_a(N))\)，实误差至多
\((J!/k!)\exp(i\log N+O_a(N))\)。
每次提升至多乘 \(O(N)\)，尾和在 \(k\le l\le 4N\) 使用 \((4N)^i\)，再远由阶乘控制。因为 \(d=o(N)\)，常数可独立于固定 B。于是
\[
 \log(J!)=\tfrac12\log D+BN+O(N),\quad
 \log(k!)=(4-2\epsilon)BN+O(N),\quad
 \sum i\log N\le 2\epsilon BN+O(\log N).
\]
用 \((l,v,0,0)\) 与三条辅助行比较，行列式绝对值至少 \(D^2\)。换上误差列只乘 \(1/e\)。沿待测行展开，普通列上的项至多
\[
 D^2\exp\left((-1+4\epsilon)BN+O_{a,A_1}(N)\right).
\]
选 B 充分大使此项可忽略。其余项的余子式至多 \(D^{3/2}\exp(O_{A,a}(N))\)，故 \(|v-g_a l|\ge\sqrt D e^{-O_{A,a}(N)}\)，得证。

[整数复算](verify_gamma_quantum_reduced.py)在 450 组参数上使用上述基元，检查零点条件、两组同余及四行满秩。
