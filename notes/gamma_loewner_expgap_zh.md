# 指数精度下的相邻阶数比与重值限制

沿用[第一处极点](gamma_loewner_resonance_zh.md)，设 \(r\) 偶，\(l=6j\)，\(0<|r-R_l|\le1\)。记 \(t_r=T_r(-r-l)\)，对大 \(r\) 这里的 \(l\) 唯一。给定实数 \(x\)，称 \(|t_r-x|\le \exp(-r+o(r))\) 为命中，其中误差指数中的余项预先固定。

**命中间隔。** 对两次命中 \(r<s\)，若 \(t_r\ne t_s\)，则
\[
 s/r\ge 15/11-o(1).
\]
若 \(t_r=t_s\)，则充分大时两个 \(j\) 必须相邻。因此每个 \([X,2X]\) 中最终至多有六次命中。

## 不同的两个值

写 \(t_r=3H_r-w_r\)，由[六步递推](gamma_loewner_negative_zh.md)乘 \(r^2\) 清分母，存在绝对常数 \(C\) 使
\[
 \log\operatorname{den}w_r\le (2l+1)\log r+Cl.
\]
仅需考察 \(s/r\to c\in[1,15/11]\) 的子列。令 \(D=\operatorname{lcm}(r+1,\ldots,s)\)。每个整除区间中某数的素数幂都位于
\[
 (0,s/3]\ \cup\ (r/2,s/2]\ \cup\ (r,s].
\]
按素数定理，\(\log D\le (c/3+3(c-1)/2+o(1))r\)。非零差的分母整除 \(D\operatorname{den}w_r\operatorname{den}w_s\)，而绝对值至多 \(\exp(-r+o(r))\)。于是 \(c/3+3(c-1)/2\ge1\)，即 \(c\ge15/11\)。

## 两个值相同

[既约分母渐近式](gamma_loewner_negative_zh.md)先给 \(s/r\to1\)。设 \(m=s-r\)，第二个偏移为 \(l'=l+6k\)，则
\[
 k\ge1,\quad k=o(l),\qquad m=(12/s_0+o(1))kl,\quad s_0=\pi/\sqrt3.
\]
对 \(p>m\)，在 \(r+1,\ldots,s\) 中至多一个数含因子 \(p\)。故这些素数在区间乘积中的全部幂次都保留在 \(3(H_s-H_r)\) 的分母中。对 \(p\le m\)，区间乘积的赋值至多
\(v_p(m!)+\lfloor\log s/\log p\rfloor\)，逐次计数倍数即可。于是
\[
 \log\operatorname{den}(3(H_s-H_r))
 \ge m\log r-\log(m!)-\pi(m)\log s
 \ge m\log(r/m)-O(m),
\]
这里 \(m\gg\sqrt r\)。若两值相同，右侧至多 \((4+o(1))l\log r\)。若 \(k\ge2\)，由 \(m=o(r)\) 及 \(u(\log(r/u)-C)\) 在该范围递增，下界至少
\((12/s_0+o(1))l\log r\)，且 \(12/s_0>4\)，矛盾。

三个相同值会使首尾下标相差至少二。四个不同值会使最大与最小阶数之比至少为 \((15/11)^3-o(1)>2\)。这给出每个倍增区间的上界。对固定 \(x=\gamma\)，此界仍无法保证任何一次命中。

## 加强到三个并完全排除重值

递推的初值与实际二项式和相差一个标量。设 \(U_l,V_l\) 从 \((2,1)\) 开始每步乘清分母的整数矩阵。按[相邻参数恒等式](gamma_loewner_height_zh.md)直接代入 \(z=-r-j\)，有
\[
 (U_l,V_l)=\frac{2(r(r+1)\cdots(r+l-1))^2}{S(-r)}
 \left(S(-r-l),D(-r-l)/r\right).
\]
该文插值行列式给出的最大公因数估计同样适用于负整数，因为整值二项式展开和逐素数差分估计对所有整数成立。由 \(D(-r)=r S(-r)/2\)，
\(v_p(S(-r))\le6\lfloor\log(2r)/\log p\rfloor+v_p(2)\)。
因此对所有 \(p\le l\)，
\[
 v_p(\gcd(U_l,V_l))\ge2v_p(l!)-7\lfloor\log(2r)/\log p\rfloor.
\]
当 \(l\asymp\sqrt r\)，对数加权求和得公共因子的对数至少
\(2\log(l!)-O(l)=l\log r-O(l)\)。
因此 \(\log\operatorname{den}w_r\le l\log r+O(l)\)。两个值相等时，短调和和分母对数上界降至 \((2+o(1))l\log r\)，而 \(k\ge1\) 已给出下界 \((6/s_0+o(1))l\log r\)，矛盾。

故充分大的阶数之间没有重值，间隔比界适用于所有命中对，每个倍增区间最终至多三次。

[精确检验](../check_gamma_loewner_expgap.py)在偶数 \(2\le r\le200\)、\(0\le l\le30\) 的 3100 组输入上，独立按二项式求和，核对了标量关系和 \((l!)^2\mid\gcd(U_l,V_l)\operatorname{lcm}(1,\ldots,2r)^7\)。
