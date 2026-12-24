# 最简分母与误差同时取下界

对[相邻幂次的未加权构造](gamma_ein_trace_lattice_zh.md)，设 \(a=b-1,\ b\sim(\log n)/c,\ c>0\)，写 \(R_M=p_M/q_M\) 为最简分数。则每个充分大的 \(n\) 至少存在一个 \(0\le j<2b\)，使 \(M=bn+j\) 满足
\[
 \log |q_M\gamma-p_M|\ge (1/4-o(1))n/b.
\]
这里使用最简分母。结论只保证每组至少一个下标。

## 素数怎样留在分母中

取 \((bn+2b)/(2a)<p<n\) 中的素数。定义
\[
 W_M=b S_{M-ap}-a S_{M-bp},\qquad S_k=[w^k]\exp(w^a+w^b)
\]
并令负下标系数为零。在 \(ap\le M<2ap\) 内，\(W_M\) 是 \(p\) 整的。原和中 \(u+v<2p\)。由 Wilson 定理，当 \(u=p+s\) 时 \(p/u!\equiv-1/s!\pmod p\)，且 \(pH_u\equiv1\pmod p\)。对 \(v\) 同理。于是
\[
 pS_M\in\mathbb Z_{(p)},\quad
 p^2 S_M R_M\equiv-W_M\pmod p.
\]
若 \(W_M\ne0\bmod p\)，就有 \(v_p(R_M)\le-1\)，故 \(p\mid q_M\)。

在 \(M<2ap\) 内，由求导递推
\[
 MW_M\equiv aW_{M-a}+bW_{M-b}\pmod p .
\]
这里 \(ap,bp\) 的平移在模 \(p\) 后消失。初值 \(W_{ap}=b\) 非零。连续 \(b\) 项若全零，则由末项反推前一项也是零，直至与初值矛盾。因此 \(bn\le M<bn+b\) 中有一个非零项。

## 确保同一项误差也足够大

沿用前文的 \(F_1,t_*,Q,D\)。把偏移因子留在驻点处，得到一致于 \(0\le j<2b\) 的公式
\[
 R_{bn+j}-\gamma=
 4\pi e^{\Re F_1(t_*)-x-y}
 \left[\Im\left(C e^{-ij(2\pi+t_*)/b}\right)+O(n^{-1/5})\right],
\quad
 C=e^{i\Im F_1(t_*)}\sqrt{Q/(-F_1''(t_*))}.
\]
确实，在半径 \(n^{-2/5}\) 的积分段，三阶余项是 \(O(n^{-1/5})\)，振幅的相对变化为 \(O(n^{-2/5})\)。主分支的分母同样允许这个误差。注意 \(|C|\to1\)，且
\[
 b\Re t_*\to 2\pi/(1+e^c)>0 .
\]
设 \(\lambda=(2\pi+\Re t_*)/b\)。若 \(j\) 的相位 \(\arg C-j\lambda\) 距 \(\pi\mathbb Z\) 小于 \(\epsilon/b\)，则 \(j+1\) 和 \(j+b\) 的距离都至少为 \(\epsilon/b\)。这里取充分小的固定 \(\epsilon>0\)，因为两个相位改变量模 \(2\pi\) 分别为 \(\lambda,\Re t_*\)。

若刚才选出的非零项相位不佳，由
\[
 (M+b)W_{M+b}\equiv aW_{M+1}+bW_M\pmod p
\]
可知 \(W_{M+1},W_{M+b}\) 至少一项非零。这样每个素数都能分配给一个相位距离至少为 \(\epsilon/b\) 的下标。在这些下标上
\(\log|R_M-\gamma|\ge-O(n/b^2+\log b)\)。

素数定理给出所用素数的对数和为 \((1/2+o(1))n\)。按 \(2b\) 个位置取平均，有一个合格位置的最简分母对数至少为 \((1/4-o(1))n/b\)。与误差下界相加即得结论。
