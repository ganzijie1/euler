# 六阶正误差下的最小支撑

沿用[整数目标](gamma_six_integer_zh.md)的五个等式或不等式，允许一般的最大下标 \(M\)，不再附加支撑下界。对给定的 \(s,a\) 设 \(\delta=a-s\gamma\in(0,1]\)。当 \(s\to\infty\) 且 \(s\delta/\log^7s\to\infty\)，最小可行上界满足
\[
 M_{\min}\sim X=\left(\frac{s}{84\delta}\left(\frac{\log(s/\delta)}6\right)^7\right)^{1/6}.
\]

## 必要界

由 \(\delta\ge sG(M)\) 知 \(M\to\infty\)。令 \(t=\log M/M,\ \ell_i=\log(1+1/i)\)。由 \(G(i)-G(i+1)\sim\ell_i^7/84\) 和七次幂的切线，在全部 \(i<M\) 上有
\[
 G(i)-G(i+1)\ge\frac{1-o(1)}{84}(7t^6\ell_i-6t^7).
\]
固定初段由左侧严格为正得出，尾段用渐近式。用 \(W_i\) 加权并代入 \(\sum W_i=sM,\ \sum W_i\ell_i=s\log M\)（均限 \(i<M\)），得到 \(\delta\ge(1-o(1))s\log^7 M/(84M^6)\)。先取对数再回代给出 \(M\ge(1-o(1))X\)。

## 保留精确分母

[六阶核的完整分母证明](gamma_six_kernel_zh.md)适用于所有充分大的 16 的倍数 \(M\)。其中 \(T=M/8-1\)，奇素数和三进修正的论证不变。对 2 取 \(2^j\le M<2^{j+1}\) 和 \(n=2^{j-1}-2\in I\)，即得 \(v_2(g_n)=-2j-3\)。取整仅依赖于 \(T\)。

固定 \(\epsilon>0\) 充分小，按[对数稠密网](gamma_forest_optimal_zh.md)取 \(M=2^u3^v\in[(1+\epsilon)X,(1+2\epsilon)X]\)，其中 \(v=O_\epsilon(1)\)，\(u\to\infty\)。仍预留五类区间各 \(B=\lceil C_1 M^3\rceil=o(s)\) 个。记剩余总长度为 \(L\sim sM\)，剩余对数为 \(H=(su-5B)\log 2+sv\log 3\sim s\log M\)。
## 同时达到主项和整数目标

取固定的两个比值 \(p_i/q_i\in(1,1+\eta)\)，见[相邻收敛分数构造](gamma_double_prefix_zh.md)。其 2 和 3 的指数向量为 \((a_1,-b_1),(-c_1,d_1)\)，行列式为 1。把 \((su-5B,sv)\) 分解为这两个向量的非负整数组合，系数 \(N_i\asymp_\eta s\log M\)。第 \(i\) 类用 \(N_i\) 个区间 \([q_i z,p_i z)\)。记 \(h_i=p_i-q_i\)，则 \(\gcd(h_1,h_2)=1\)，因为在任何共同素因子处 2 与 3 均可逆且由行列式为 1 得二者均同余于 1。

令 \(Y=L/H\sim M/\log M\)。每类先用实数 \(z_i=Y\log(p_i/q_i)/h_i\)，从而总长度精确为 \(L\)。将两类 \(N_i z_i\) 取整后用 Bézout 关系作有界调整保持总长度，再在各类内均分为整数。各端点位于 \([(1-O(\eta))Y,(1+O(\eta))Y]\)，因为 \(\log r/(r-1)\to1\)。误差总量至多
\[
 (1+O(\eta)+o(1))\frac L{84Y^7}+O(s/M^6)
 \le \left(\frac{1+O(\eta)}{(1+\epsilon)^6}+o(1)\right)\delta .
\]
选 \(\eta\) 充分小使之严格小于目标。

在第一类内按对移动 \(z\)，每步一个加 1，另一个减 1，使每对中较小的一项最终降至 \(\lceil\rho z_1\rceil\)，其中 \(\rho>0\) 固定且充分小。总长度与对数保持不变。降到小端的区间有 \(\lfloor N_1/2\rfloor\) 个，每个贡献渐近于 \((q_1^{-6}-p_1^{-6})/(504(\rho z_1)^6)\)，故可超过目标。每步变化 \(O_{\eta,\rho}(Y^{-7})\)，第一次越过后用[整数修正](gamma_six_integer_zh.md)精确命中，取整代价为 \(O(M^3)+O_{\eta,\rho}(\log^7 M)\)，故预留足够。最后令 \(\epsilon\downarrow0\)。

本式只处理已经给定正间距的情形。若 \(\gamma\) 有理，对固定正间距的序列也能成立。


