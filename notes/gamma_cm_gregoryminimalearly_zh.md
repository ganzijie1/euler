# 消去初段逐行累积的额外乘数

令 \(p\) 为充分大的素数，\(n=p-1,\ J=\lceil\sqrt p\log^2p\rceil\)，沿用[相邻分母](gamma_cm_gregoryradix_zh.md)。对每个 \(1\le k\le 2^{\lfloor p/100\rfloor}\)，可取初段截断值 \(S_J\)，使
\[
 L=kb_0,\qquad D_{J+1}S_J\in\mathbb Z,\qquad
 |L\gamma+S_J|\le\exp(-c\sqrt p\log p).
\]
这里 \(c>0\) 为绝对常数，所有多项式 \(E=XC\) 次数严格小于 p。这个 \(b_0\) 已是要求 \(D_1 S\) 整时最小的正乘数，因为 \(S-LT_0\in D_1^{-1}\mathbb Z\)。前 \(\lfloor\sqrt p/4\rfloor\) 行可同时精确消去对数，其余初段行只保证显示的误差界。

## 每一行分两次处理

沿用[末段构造](gamma_cm_gregoryterminal_zh.md)的二次幂初值，乘以 \(kb_0\)。由 \(\log b_0=o(p)\) 及 \(H(1/8)>(\log2)/100\)，初值误差指数小。对 \(1\le r\le J\) 写
\[
 g=\gcd(2^r-1,b_r),\qquad
 H_{r,a}=X^a(1-X)^r,\qquad
 U_{r,t}=H_{r,a}(X)-H_{r,a}(X^t).
\]
在 \(C(1-z)\) 中它们的 r 次首项系数分别为 1 与 \(1-t^r\)。后者对数和为零，因为 \(\sum [X^i]H_{r,a}=0\)。设本行需匹配的首项为 \(w\bmod b_r\)。

* 若 \(r\le\sqrt p/4\)，先用 \(3\le t\le r+1\) 的 \(U_{r,t}\) 匹配 \(w\bmod g\)，每个系数取在 \([0,g)\)。这是因为
\[
 \gcd(2^r-1,3^r-1,\ldots,(r+1)^r-1)=1.
\]
若有共同素因子 q，则 \(q>r+1\)，而 \(1,\ldots,r+1\) 在域中是 \(X^r-1\) 的不同根，矛盾。若 \(g=1\) 无须操作。各项取 \(a=\lfloor p/(2t)\rfloor\)。
* 若 \(r>\sqrt p/4\)，用 \(H_{r,\lfloor p/3\rfloor}\) 的 \([0,g)\) 内倍数匹配 \(w\bmod g\)。
* 两种情形最后均取 \(a=\lfloor p/3\rfloor\)，用 \(U_{r,2}\) 的 \([0,b_r/g)\) 内倍数完成模 \(b_r\) 的匹配。旧式始终无须再乘任何因子。

## 误差核算

最后一步由 \(\log b_r\le(1/2+o(1))p\) 及 \(H(1/3)>1/2\) 得指数小误差。第一种情形中，\(a\gg\sqrt p\)，且 \(t(a+r)\le 3p/5\)。用[割线积分](gamma_cm_gregorysmall_zh.md)，每个单项式的区间范数至多 \(\exp(-c_1\sqrt p\log p)\)，这里额外的系数总量为 \(O(p^2 4^{\sqrt p/4})\)，可以吸收。

第二种情形中，割线项仍指数小，对数项乘系数后的绝对值至多
\[
 2^r\mathrm B(a,r)\le (2r/a)^r\le\exp(-c_2\sqrt p\log p).
\]
这是由 \(-\log x\ge 1-x\) 与 Frullani 公式直接得到。合并全部行，得到所称精度。

## 余数的变化

在[末项余数](gamma_cm_gregorylast_zh.md)、[末段进位](gamma_cm_gregorycarry_zh.md)和[二维分布](gamma_cm_gregoryjoint_zh.md)中，可将原 \(B_p\) 统一换为 \(b_0/p\)，并将初段指数误差换成上述超多项式小量。这里 \(p\mid b_0,\ p^2\nmid b_0\)，且每次增量截断值在 p 处属于 \(p\mathbb Z_{(p)}\)，所以最终余数同余不变。二维分布证明只需舍入后的误差趋零和 \(p B_p=\exp(o(p))\)。这仍没有给出对角 Fourier 频率的无条件消失。
