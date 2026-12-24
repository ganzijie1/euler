# 素数上的三个余数与 Gregory 截断的非抵消

令 \(P^{3+\delta}\le n\le P^A\)，其中 \(\delta>0,A>3+\delta\) 固定，P 趋于无穷。对 \(P<p\le2P\) 的素数，以下三个数的小数部分联合均匀分布，且对 n 一致，
\[
 n/p,\qquad n/p^2,\qquad n/(p(p-1)).
\]
这给出一个无例外长度的非抵消判据。

## 指数和

写 \(\mathrm e(x)=\exp(2\pi i x)\)。按 Weyl 判据和素数定理，只须对任意固定非零整向量 \((b_1,b_2,b_3)\) 证明
\[
 \sum_{P<j\le 2P}\Lambda(j)\mathrm e(f(j))=o(P),\quad
 f(x)=n(b_1/x+b_2/x^2+b_3/(x(x-1))).
\]
素数幂的贡献为 \(O(\sqrt P\log^2 P)\)，并且区间内 \(\log p/\log P\to1\) 一致。f 的首个非零 Laurent 项为 \(cn x^{-r},1\le r\le3\)，置 \(F=n/P^r\)。各固定阶导数都有逐项可微的此种展开。

用到如下形式的[经典高阶导数估计，见 Heath-Brown 式 (1)](https://arxiv.org/pdf/1601.04493#page=1)。在长度不超过 M 的区间，若每个所需的固定阶数 j 有 \(|g^{(j)}|\asymp T M^{-j}\)，且 \(M^\epsilon\le T\le M^B\)，则指数和为 \(O(M^{1-\eta})\)，其中 \(\eta>0\) 依赖固定参数。

具体地，取 \(j=\lfloor\log_M T\rfloor+2\)，导数参数 \(\lambda\asymp TM^{-j}\) 在常数倍的 \(M^{-2}\) 和 \(M^{-1}\) 之间。上述式 (1) 除以 M 后两项分别为 \(O(\lambda^{1/(2^j-2)})\) 及 \(O(M^{-2^{2-j}}\lambda^{-1/(2^j-2)})\)。当 \(j=2\) 用 \(\lambda\gg M^{-2+\epsilon}\)，当 \(j\ge3\) 直接得到幂次节省。

## 分解

令 \(U=P^{1/4}\)，用下标区分截到 U 和超过 U 的算术函数。由 \(\Lambda*1=\log,\ \mu*1=\mathbf1_{\{1\}}\) 有
\[
 \Lambda=\Lambda_{\le U}+\mu_{\le U}*\log
 -\mu_{\le U}*\Lambda_{\le U}*1+\mu_{>U}*\Lambda_{>U}*1 .
\]
首项不出现。中间两项先固定短因子 \(d\le U^2\)，剩余变量长 \(M=P/d\)，导数参数 \(T=F\) 在固定正幂范围内。短因子系数至多 \(O(\log P)\)，长因子可能的对数权重按分部求和处理。对 d 求和仍有幂次节省。

最后一项把 \(\mu_{>U}*1\) 与 \(\Lambda_{>U}\) 配对，分成 \(x\asymp M,y\asymp L,\ ML\asymp P\) 的二次幂块，\(M,L\gg P^{1/4}\)，系数均 \(O_\epsilon(P^\epsilon)\)。按 x 用 Cauchy 不等式，展开 y 得差相位 \(f(xy)-f(xy')\)，每个固定 j 阶 x 导数绝对值为
\[
 \asymp F M^{-j}|y-y'|/L.
\]
这是对每个 Laurent 项再按 y 求导并用均值定理，首项导数不为零，余项相对 \(O(1/P)\)。

取 \(0<\rho<\min(\delta/2,1/8)\)。对 \(|y-y'|\le LP^{-\rho}\) 的对数为 \(O(L^2P^{-\rho})\)，平凡估计即可。其余对的 T 在 \(P^{\delta-\rho}\) 与 \(O(P^A)\) 之间，故 x 求和有一致幂次节省，区间可取两项范围的交。于是块和平方为
\(O_\epsilon(P^{2+4\epsilon}(P^{-\rho}+M^{-\eta}))\)。选 \(\epsilon\) 充分小并合并各块即得。

## 截断系数

在三坐标小数部分同时属于 \((1/8,1/4)\) 的素数上，写 \(n=pk+a,\ k=(p-1)u+t\)。则 \(a/p,\ (k\bmod p)/p,\ t/(p-1)\) 都在 \((1/9,1/3)\) 内，因后两个坐标与所考察的小数部分至多相差 \(1/p\) 与 \(1/(p-1)\)。于是 \(a+t<p-1,\ p\nmid k\)。对于 \(1\le i<k\)，若 \(v_p(k-i)\ge i\)，则 \(i\le A\) 且 \(k\bmod p=i\)，矛盾。

取 \(C(Y)=1/Y\)，即 \(E(Y)=1\)，[系数块](gamma_gregory_digit_zh.md)中的 \(M_t\) 对正 t 为零。这提醒我们，计算[矩约束](gamma_gregory_ptrace_zh.md)的 \(T_n\) 时须专门处理该情形。
