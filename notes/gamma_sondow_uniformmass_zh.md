# 放大后舍入与有理逼近的例外

在[双阶构造](gamma_sondow_optimalorder_zh.md)中设 \(c_0=(\log 2)/16\)，固定 \(0<\epsilon<c_0\) 及 \(0<\alpha<c_0-\epsilon\)。令 \(L=\lfloor e^{\alpha N}\rfloor\)。对充分大的 \(N\)，下面两种结论至少有一个成立。

1. 有严格正、全部对数消去、双次数至多 \(N\) 的整系数分子，积分为 \(l B_h\gamma-a\in[2V_N,6V_N]\)，其中 \(1\le l\le L,\ a\in\mathbb Z\)，且 \(V_N=e^{-(\epsilon+o(1))T_N}\)，\(T_N=N\log\log N/\log N\)。
2. 有整数 \(p,q\)，满足 \(1\le q<1/V_N\)，且 \(|q B_h\gamma-p|\le 2/L\)。

第二条对固定次数只容许一个最简分数 \(p/q\)，因为 \(4/(LV_N)<1\)。它给出指数小的误差。第一条的指数常数可以逼近 \(\epsilon\)，并且只使用正的质量。

## 对所有倍数的一致界

用 \(lB_h\) 代替原证明的 \(B_h\)，对放大后的 \(T,Z\) 重新舍入。每个系数的舍入误差仍至多 \(1/2\)。所构造的正积分 \(lB_h\gamma-R_l\) 的共同上界可取
\[
 V_N=2(b+1)\left(\frac{LB_h}{k\binom{m+k-1}k}
                +\frac{4k^3}{h\binom{m+h-1}h}\right).
\]
第一项至多 \(e^{-(c_0-\epsilon-\alpha+o(1))N}\)，第二项由阶乘估计给出所述渐近式。

另取一个有理数 \(X\)，使 \(0<B_h\gamma-X\le e^{-(c_0-\epsilon+o(1))N}\)。具体用未经舍入的 \(B_h F_k((b+1)t^{m-1}-bt^{2m-1})\) 的调和数项即可。它只有有理系数，素数对数仍精确消去。于是 \(L|B_h\gamma-X|=o(V_N)\)。

## 利用剩余类

对 \(X\) 用抽屉原理，取互素整数 \(p,q\) 使 \(1\le q\le L,\ |qX-p|\le1/L\)。若 \(q<1/V_N\)，则 \(q=e^{o(N)}\)，故 \(|q B_h\gamma-p|\le2/L\)。

若 \(q\ge1/V_N\)，取 \(j=\lceil 3qV_N\rceil\)，解 \(lp\equiv j\bmod q\) 得 \(1\le l\le q\)，令 \(a=(lp-j)/q\)。于是
\[
 3V_N\le j/q\le4V_N,\qquad
 |lB_h\gamma-a-j/q|\le 1/L+L|B_h\gamma-X|=o(V_N).
\]
因此 \(R_l-a\ge V_N\)，且 \(D_N(R_l-a)\) 为整数。加上积分为 \(R_l-a\) 的[非负对角修正](gamma_sondow_diagonalsmall_zh.md)即得第一条。

若第二条从某处起恒成立，相邻次数的分数用[整数行列式](gamma_sondow_twosigns_zh.md)比较，仍推出 \(\gamma\) 有理。需要进一步排除这种最终稳定。单靠有理逼近的唯一性还不足以排除它。

## 有限证书

[验证程序](verify_gamma_sondow_optimalorder.py)用 \(h=20,k=48,m=256,L=10^{28}\) 得到 \(l=6067696770714491251212924500\)。直接展开并加上 39 个非零的对角修正项，得到双次数至多 560 的正分子。其积分为
\[
 M\gamma-a,\qquad
 M=620008689656084371328841295821099173314560000000,
 \quad a=357878728044564879623144616835951815008233089708 .
\]
用区间运算复核得到积分在 \((6.24663371571,6.24663371572)\cdot10^{-9}\) 内。因 \(\gcd(M,a)=12\)，若 \(\gamma\) 有理，则其分母至少为 \(1921034680\)。这远弱于[已有的计算下界](gamma_ten_million_bound_zh.md)，用途是检查构造的各个环节。
