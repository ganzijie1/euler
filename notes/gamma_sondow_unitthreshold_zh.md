# 把大素数从分母中全部移除后的精确阈值

沿用[双阶构造](gamma_sondow_optimalorder_zh.md)，记 \(I_N=B_h\gamma-R_N\)，取正的有理上界
\[
 U_N=2(b+1)\left(\frac{B_h}{k\binom{m+k-1}k}
                +\frac{4k^3}{h\binom{m+h-1}h}\right).
\]
有 \(0<I_N\le U_N=\exp(-(\epsilon+o(1))T_N)\)，其中 \(T_N=N\log\log N/\log N\)。设 \(0<\rho<\epsilon\)，取 \(s=\lfloor\rho T_N\rfloor,\ q=D_s\)。则可以显式构造同次数、同质量、无对数、严格正的整系数分子，积分 \(I'_N\) 满足
\[
 I'_N=B_h\gamma-a_N/q,\qquad
 0<q I'_N<1+2qU_N,\quad a_N\in\mathbb Z.
\]
在此 \(qU_N=\exp(-(\epsilon-\rho+o(1))T_N)\)。于是有理项分母只需用到 \(s=o(N)\) 以下的素数，未清分母的正积分仍达到最优数量级。

## 构造及可检验条件

令 \(a_N=\lfloor q(R_N-U_N)\rfloor\)。则
\[
 U_N\le r_N=R_N-a_N/q<U_N+1/q,\qquad D_N r_N\in\mathbb Z .
\]
由[纯对角修正](gamma_sondow_diagonalsmall_zh.md)，因 \(U_N=e^{-o(N)}\)，对充分大的 \(N\) 能以非负对角多项式实现 \(r_N\)。将其加到原分子上即得 \(I'_N\)。等式
\[
 q I'_N=\{q(R_N-U_N)\}+q(I_N+U_N)
\]
说明唯一尚未排除的情形是小数部分靠近一。

更精确地，以下陈述等价。

1. \(\gamma\) 无理。
2. 有无穷多个 \(N\) 满足 \(\{q(R_N-U_N)\}<1-2qU_N\)。
3. 有无穷多个 \(N\) 满足 \(qI'_N<1\)。

第二条推出第三条。若 \(\gamma\) 有理，则其分母最终整除 \(B_h\)，故 \(q I'_N\) 最终为正整数，排除第三条。若第二条失败，则对所有充分大的 \(N\)，有
\[
 |q B_h\gamma-(a_N+1)|\le 2qU_N .
\]
令 \(M_N=qB_h\)。对充分大的 \(N\)，\(s,h\) 在一步里各自至多增长一，且单调不减。因此 \(M_{N+1}/M_N\) 为正整数，至多
\[
 (s+1)\prod_{p-1\mid h}p\le(s+1)(h+1)^{2\sqrt h}
 =e^{o(T_N)} .
\]
于是 \((a_{N+1}+1)-(M_{N+1}/M_N)(a_N+1)\) 是趋于零的整数，最终恒零。故 \((a_N+1)/M_N\) 最终为常数，极限 \(\gamma\) 为有理数。

第 2 条只涉及有理运算。这里还没有证明它无穷多次成立。改用 \(q=1\) 时等价性同样成立，此时 \(\gamma\) 的系数仅为 \(B_h\)。

[验证程序](verify_gamma_sondow_optimalorder.py)对三组参数各取 \(s=1,h\)，逐项检查了非负修正的系数及积分、取整不等式和纯有理判据。六例均满足严格不等式。\(h=20,k=48,m=256\) 时，取 \(q=232792560\)，得到 \(qI'_N\approx0.15691524\)。有限次验证不能代替无穷多次成立。
