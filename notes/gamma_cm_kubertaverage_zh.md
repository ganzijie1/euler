# 任意小区间的正则性与对数幂增长

设 \(f:\mathbb Q/\mathbb Z\to\mathbb C\) 为奇函数，满足所有整数倍分布公式，且
\[
 q^{-1}\sum_{j\bmod q}|f(j/q)|\ll(1+\log q)^A
\]
对某个固定 \(A\ge0\) 成立。若 \(f\) 在任一开区间 \(I\subset(0,1)\) 的有理点上等于连续函数 \(F\)，则
\[
 F(x)=c(x-1/2)\qquad(x\in I).
\]
这把[有限变差结论](gamma_cm_kubertmeasure_zh.md)推广到不要求测度表示的情形。

## 移动分母

令 \(a(q)=q^{-1}\sum f(j/q)e^{-2\pi i j/q}\)。若 \(k\mid q\)，则由分布公式，频率 \(k\) 的对应平均为 \(a(q/k)/k\)。对任意光滑紧支撑测试函数 \(g\)（支撑在 \(I\) 内），记
\[
 b_k=(\widehat g(-k)-\widehat g(k))/k,\quad
 B_g=\sum_{k\ge1} b_k,\quad C_g=\int_I g(x)F(x)dx .
\]
\(\widehat g(k)=\int g(x)e^{-2\pi i kx}dx\)。\(b_k\) 快速衰减，并且 \(B_g=-2\pi i\int g(x)(x-1/2)dx\)。

取整数 \(s>A\)，大参数 \(T\)。考虑分母
\[
 q=\prod_{p\le T}p^{e_p},\quad
 2s\lceil\log T\rceil\le e_p\le
 3s\lceil\log T\rceil+T/p^2.
\]
其对数为 \(O_s(T)\)，由 Chebyshev 估计和 \(\sum_p\log p/p^2<\infty\)。把每个 \(e_p\) 取为 \(3s\lceil\log T\rceil\) 加上 \(s\) 个独立均匀变量之和，各均匀变量取 \(0,\ldots,\lfloor T/(sp^2)\rfloor\)。从这些分母起，允许除以至多 \(s\) 个不超过 \(T\) 的整数。所得分母始终趋于无穷且足以再执行所需的除法，因为每次指数减量至多 \(\log_2 T\)。

写 \(S_k a(q)=a(q/k)\)，\(L_g=\sum_{1\le k\le T}b_k S_k\)。由傅里叶展开和黎曼和，在所有至多经过 \(s-1\) 次移动的分母上一致有
\[
 L_g a=C_g+o(1).
\]
截断后的误差至多 \(O(T^A\sum_{k>T}k|b_k|)=o(1)\)，这里正负频率用到了奇性。

## 反复作差

当 \(B_g\ne0\)，令 \(D=1-L_g/(\sum_{k\le T}b_k)\)。它是 \(1-S_k\) 的线性组合且杀掉常量。于是
\[
 D^s a=a-C_g/B_g+o(1)
\]
在起始分母上成立，因为展开后每个 \(L_g\) 的算子范数一致有界。

另一方面，对起始分母的分布取期望。指数向量的分布是 \(s\) 个相同分布的卷积再平移。将 \(s\) 个差分各放到一个卷积因子上。单次移动 \(k\) 使单个因子的总变差范数至多改变
\[
 2\sum_{p\mid k}\frac{v_p(k)}{1+\lfloor T/(sp^2)\rfloor}
 \ll_s k^2(1+\log k)/T .
\]
故将 \(D\) 的系数加权求和后，单因子差分范数为 \(O_{s,g}(T^{-1})\)。由卷积不等式以及 \(|a|\ll T^A\) 得
\(\left|\mathbb E D^s a\right|\ll T^{A-s}=o(1)\)。
因此 \(\mathbb E a\to C_g/B_g\)。左端与 \(g\) 无关，故 \(C_g\) 与 \(B_g\) 成固定比例。对 \(B_g=0\) 的函数用线性组合，结论相同。于是 \(F\) 是锯齿函数的常数倍。

特别地，若指数导子在有理 Gamma 对数上的值满足这个平均增长条件，则任意小区间的奇幂级数兼容都迫使 \(\partial\gamma=0\)。目前没有证明任意指数导子有该增长控制。
