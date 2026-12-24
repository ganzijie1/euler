# 固定有理数的最小精确输出代价

固定 \(\rho\in\mathbb Q,\ 1<\lambda\le4,\ M=\lfloor\lambda a\rfloor\)。取三尺度 \(b=(1,2,4)\)，符号见[完整网格](gamma_cm_dickmanpairmixedgrid_zh.md)。以 \(H_a(\rho)\) 为所有满足
\[
 S_1+S_2+S_3=1,\quad S_2+2S_3=0,\quad
 \sum_{i,d}w_{id}A_d(b_i)=-\rho
\]
的整数权重在 \(a\le d\le M\) 上的最小最大绝对值。则
\[
 \log H_a(\rho)=(1-\lambda/4)a\log a+O_{\rho,\lambda}(a\sqrt{\log a}).
\]
对任意固定 \(1<\lambda_0<4\)，估计在 \(\lambda_0a\le M\le4a\) 时一致，主项写成 \((a-M/4)\log a\)。

## 上界

记 \(L=\lceil a/\sqrt{\log a}\rceil,\ n=\lfloor M/4\rfloor,\ J=M-1+a-n\)。故 \(J-3n=a+O(1)\)。用[四行构造](gamma_cm_dickmanpairmixedfourcut_zh.md)，取 \(K=J-3n-L\)，乘 \(\binom{M-1+a}J\) 即可使 \(J!n!\) 的整除条件提升到 \((M-1)!a!\)。将这些行除以 \((M-1)!\) 的奇数部分，再乘 \(2^{4M}\)，并按原文作四维齐次增量。

记 \(W=\exp((a-M/4)\log a)\)。由 \(J-M=a-M/4+O(1)\)，四个增量的坐标均至多 \(W\exp O(a\sqrt{\log a})\)，在实积分线性形式上的大小至多
\[
 \frac{W}{a!}\exp O(a\sqrt{\log a}).
\]
这里求导次数 \(O(L)\)，阶乘基系数的对数高度 \(O(a^2/L)\)，均满足所需误差。

从单位特解出发，按上述增量舍入到实目标 \(z=0,\ Y=(\alpha_1+e(\gamma-\rho),0,0)\)，其实积分主项为 \(\gamma-\rho\)。相邻初值基的逆矩阵与整数核舍入只多出 \(e^{O(\sqrt a+\log a)}\) 因子。由[积分拆分](gamma_cm_dickmanpairmixedsplit_zh.md)，所得有理项 \(U_0\) 满足
\[
 |U_0+\rho|\le (W/a!)\exp O_\rho(a\sqrt{\log a}).
\]
充分大时 \(M!\rho\) 整，按[网格修正](gamma_cm_dickmanpairmixedgrid_zh.md)的三项递推将误差置零。第一步倍数至多 \(W\exp O_\rho(a\sqrt{\log a})\)，其余步骤只需多项式高度。即得上界。

## 下界的两类精度

设有一组精确输出，高度 \(H\)。用[六列证明](gamma_cm_dickmanpairmixedsix_zh.md)的相同向量 \(Z=(z,1,v_1,v_2,v_3)\)，实处坐标至多 \(H e^{O(a)}\)，并有
\[
 |\ell_\rho(Z)|\le H e^{O(a)}/a!.
\]
有限处条件没有改变。仍令 \(h=a+u,\ r=M-u\)，这次取
\[
 u=\lfloor M/4\rfloor+C_0 L,\quad k=a,\quad
 j=\left\lfloor\frac{3h+2u-r-3k-L}{2}\right\rfloor .
\]
其中 \(C_0\) 为稍后选择的固定正整数。这样 \(j=u+(2C_0-1/2)L+O(1)\)。原点以 \(H_0=e^x P_1\) 为比例因子，在 \(P_0,P_2,P_3\) 三列要求与 \(H_0\Lambda\) 相差 \(O(x^k)\)，在 \(P_*,Q\) 两列要求 \(O(x^j)\)。因 \(P_1\) 列精确匹配，两组行操作互不干扰。无穷远条件仍为六列证明中的 \(A=O(x^{-r-1}), B=O(x^u)\)。自由度为 \(L+O(1)\)，仍有阶乘基系数至多 \(\exp O(a\sqrt{\log a})\) 的非零解。

若有 \(P_i=0\)，\(1\le i\le3\)，则其余两个都被 \(x^k\) 整除，因 \(r>2(h-k+1)\) 也全零。此时 \(P_*,Q\) 被 \(x^j\) 整除且次数至多 \(u<j\)，矛盾。若 \(Q=0\)，则 \(H_0\) 零阶至少为 \(j-1\)。其余五列的行列式在原点用 \(P_1\) 列消去共同方向后，零阶至少为 \(3k+2j-1\)，但次数至多 \(3h-r+u+O(1)=3k+2j-u+L+O(1)\)，矛盾。故六列行列式非零。在 1 处零阶至多 \(3h-r+2u-3k-2j+O(1)=L+O(1)\)，可在 \(L+O(1)\) 次求导内找到非零配对 \(J_0\)。

由相同的有限处估计及实端尾项估计，
\[
 a!e^{-O(a)}\le |J_0|\le
 h!\exp(C_1a\sqrt{\log a})(H/a!+1/j!).
\]
其中 \(C_1\) 可与 \(C_0\) 无关，因为对任意固定 \(C_0\)，充分大时所有次数均至多 \(6a\)，抽屉原理的自由度与求导次数界都只涉及 \(L+O(1)\)。有
\[
 \log\frac{h!}{j!a!}=-(2C_0-1/2)a\sqrt{\log a}+O(a).
\]
取 \(2C_0>C_1+2\)，末项可吸收。故 \(\log H\ge2\log(a!)-\log(h!)-O(a\sqrt{\log a})\)，即得所需下界。

## 尚不能区分的情形

当 \(\rho\ne\gamma\) 时，积分衰减直接要求权重至少按 \(e^{c\sqrt a}\) 增长，远小于上述固定 \(\lambda<4\) 时的主项。若 \(\rho=\gamma\)，下界仍成立。要区分两种情况，需要进一步控制 \(M=4a+O(a/\sqrt{\log a})\) 区域内的高度，或者证明 \(\gamma\) 本身具有特殊的低代价构造。
