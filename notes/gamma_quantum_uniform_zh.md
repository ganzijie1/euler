# 随 N 变化的统一下界

沿用[正积分](gamma_quantum_tail_zh.md)，令 \(D=N!, L=\log N\)。固定 \(A>0\)。若 \(\gamma\in\mathbb Q\)，存在常数 C，使得充分大 N 有
\[
 \min_{1\le l\le D^A} l\|l I_N\|_{\mathbb Z}
 \ge \exp(-C N L^{3/4}).
\]
更一般地，把 \(I_N\) 换成 \((e(\operatorname{Ein}(1)-a)-T)/D\)，固定 \(a\in\mathbb Q\)，则不需要有理性假设。小分母区间内对这一替换同样适用[二列格](gamma_quantum_lowtail_zh.md)的证明，只需把 g 换成对应的固定实数。

## 同时选取微分阶数

设[多列插值](gamma_quantum_even_zh.md)系统维数 r，按行提升得到 \(R_i\)，前 r 行行列式在 1 的消失阶为 b。能选 r 个独立行且其下标之和至多
\[
 r(r-1)/2+b .
\]
事实上，行列式的 \(\theta\) 导数是各行分别提升后的行列式之和减去连接矩阵的迹乘原行列式。应用 b 次并在 1 取值，至少一个非零项符合所需的下标和条件。因下标互异，每个至多为 \(r-1+b\)。

## 所取参数

令 \(m=\lfloor L^{1/4}\rfloor,\ b_0=\lceil N/\sqrt L\rceil,\ E=N L^{3/4}\)。取
\[
 \sigma=\max(1/2,\log l/\log D),\qquad
 J=\left\lceil N(\sigma+B L^{-1/4})\right\rceil,\qquad \tau=J/N
\]
其中 B 是稍后选定的大常数，充分大 N 时 \(\tau\le A+2\)。当 \(J<N\) 时取 \(2m\) 列和
\(k=\lfloor m(2J-N)/(m-1)-b_0\rfloor\)。此时 \(k-(2J-N)\ge 2B N L^{-1/4}/(m-1)-b_0-1>2\)，故非退化证明仍适用。当 \(J\ge N\) 时取 \(2m-1\) 列和
\(k=\lfloor mJ/(m-1)+J-N-b_0\rfloor\)，仍有 \(k>2J-N+2\)。

两种情况中未知数个数均为 \(O_A(mN)\)，超出方程数至少 \((m-1)b_0\)。阶乘基下单个方程只用相邻两对列，系数清分母后至多为 \(\exp(O_{A,a}(N))\)。初始解的对数高度至多为 \(O_{A,a}(N^2/b_0)=O_{A,a}(N\sqrt L)\)。零点和无穷远的次数之差至多 \(O(m b_0+m^2)\)，其中 \(O(m^2)\) 来自每次提升至多增加一次及行数。因此上述独立行下标之和也为 \(O(m b_0+m^2)\)。

## 逐行代价

写 \(\beta\) 为多列插值中相应的 \(\beta_m(\tau)\) 或 \(1-m\tau/(m-1)\)。第 i 行高度与实数误差分别不超过
\[
 D^\tau\exp(C_i),\quad D^\beta\exp(C_i),\qquad
 C_i=O_{A,a}(N\sqrt L+i L).
\]
具体地，初始 p 的阶乘基系数由 q 的系数乘 \(1/\binom ji\) 再带符号求和给出。卷积指数和整指数积分函数后第 l 项的阶乘基系数至多多出 \(O((l+1)^2 2^l)\) 因子。提升 i 次的多项式系数代价至多 \((C_A(N+i+m))^{O(i)}\)。零点余项直接用 \(\theta L_j-j L_{j-1}\) 的递推，得到 \((l+m)^i\) 因子。求和从 k 开始，若 i 大于 k，可用 \((l+m)^i\le(C_A N)^i\) 到 \(l=C'_A N\)，后段由相邻项比小于 \(1/2\) 控制。用 \(\log(k!)=k\log N+O_A(N)\)，以及 \(b_0 L=O(N\sqrt L)\)，即得所写界。故在所选独立行上
\[
 \sum C_i=O_{A,a}(mN\sqrt L+(m b_0+m^2)L)=O_{A,a}(E).
\]

## 比较

记 \(g_a=e(\operatorname{Ein}(1)-a)\)。对满足 \(v\equiv Tl\bmod D\) 且 \(|v|\le O_a(D^\sigma)\) 的整数对，按多列证明仅放入第一对位置。设同余对数为 h。行列式下界 \(D^h\)，换列损失为 \(\exp(O(m))\)。待测行落在普通列时，贡献至多 \(D^{h+\sigma-\tau}\exp(O_{A,a}(E))\)。选 B 充分大使这一项小于下界的一半，因各个上界中的常数均可按 \(\tau\le A+2\) 选取，无需依赖 B。由误差列得到
\[
 |v-g_a l|\ge D^\beta\exp(-O_{A,a}(E))
 \ge D^{1-\sigma}\exp(-O_{A,a}(E)).
\]
若 \(l\ge\sqrt D\exp(-C_0N)\)，把最近整数代入时，可先假定 \(|v-g_a l|\le D/l\)，故 \(|v|\le O_a(D^\sigma e^{C_0N})\)。多出的指数并入行列式代价即可。于是 \(l|v-g_a l|/D\ge\exp(-O_{A,a}(E))\)。更小的 l 用二列格下界，证毕。
