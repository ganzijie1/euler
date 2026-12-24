# 一次差分同时控制大素数幂和绝对积分

记 \(d\ge4\) 为偶数，\(N\) 为偶数且 \(N\le d^C\)，固定 \(\epsilon>0\)，取
\[
 T=\left\lceil\frac{2(1+\epsilon)d\log d}{\log 2}\right\rceil.
\]
给定整数权重 \(w\) 在下标 \(1,\ldots,N\)，可用整数修正 \(z\) 保持质量、对数和以及 \(1,\ldots,d\) 的全部倒数矩，并得到
\[
 \operatorname{den} A(w+z)\mid
 2^{\lfloor\log_2 N\rfloor+1}\operatorname{lcm}(1,\ldots,T),
 \qquad \|K_z\|_*\le\exp(-\epsilon d\log d+O_{\epsilon,C}(d)),
 \qquad \|z\|_1\le\exp(O_{\epsilon,C}(d\log d)).
\]
这里 \(A(w)=\sum w_n h_n\)，绝对积分记号沿用[逐层修正](gamma_inverse_repair_zh.md)。证明考虑充分大的 \(d\)。

## 单个差分

对奇素数幂 \(P=p^k>T,\ P<N\)，取
\[
 B=(P+1)/2,\quad D=\lfloor T/4\rfloor,\quad a=B-D,\qquad
 W_P=\Delta^D(i^d U_i)_{i=a},\qquad U_i=e_{2i}-e_i-e_2+e_1.
\]
因 \(D>d\)，固定下标项消失，质量、对数和与所需倒数矩全部为零。对调和值乘 \(P\)，仅有最后一个下标 \(2B=P+1\) 含 \(1/P\)，没有其他分母含 \(p^k\)。故
\[
 P A(W_P)\equiv B^d\not\equiv0\pmod p.
\]
调和值的奇分母整除 \(\operatorname{lcm}(1,\ldots,P)\)，因为 \(P+1\) 的奇部小于 \(P\)。于是按 \(P\) 递减，每层用不超过 \(p/2\) 的有符号整数倍即可消去该层。固定的差分阶数给出 \(\|W_P\|_1\le 2^{D+1}N^d\)，故总高度符合要求。

## 绝对积分

核为 \(F(t/2)-F(t)\)，其中
\[
 F(t)=\Delta^D\left(i^d\frac{t^2}{t^2+i^2}\right)_{i=a}
 =(-1)^{D+d/2}D!t^{d+1}\Im\prod_{i=a}^{B}(i-\mathrm i t)^{-1}.
\]
故
\[
 |F(t)|\le\frac{t^{d+1}}{a\binom BD},
 \qquad \binom BD\ge\binom{2D}D\gg4^D/\sqrt D.
\]
积分得
\[
 \|K_{W_P}\|_*\ll \frac{\sqrt D}{a4^D}\frac{d!}{(2\pi)^{d+1}}.
\]
所有修正系数的绝对值和不超过 \(N^2\)，代入 \(T\) 便得到结论。

## 应用于平移差分

对[平移差分](gamma_inverse_shift_zh.md)的 \(a_{\rm shift}=d^3\)，有符号积分与绝对积分的主项均保留。对[奇偶判据](gamma_inverse_parity_zh.md)中的每个 \(X_{d,j}\)，该变换同时保留误差区间和质量，故替换为修正后的有理数，仍有同样的奇偶充要条件。它没有保证每个具体取整值不变，临近半整数时需要额外检验。

[局部对照](gamma_inverse_local_zh.md)若将极限换为 \(\lambda\ne\gamma\)，其修正绝对积分至少为 \(2^j b_d|\lambda-\gamma|-O(d^{-5})\)，由 Binet 公式和三角不等式即得。这里的修正量满足更严格的绝对积分限制。留下的公分母对数仍为 \(O(d\log d)\)，需要继续降低。

## 对下标范围的反向限制

考虑逐个 \(P\) 处理的方案，要求每次使用非零整数修正，保持头 \(d\) 个倒数矩为零，绝对积分至多 1，并且最大下标 \(M\le C_1P\)。[极点估计](gamma_inverse_poisson_zh.md)给出 \(d/2=O(M/\log M)\)。由 Vandermonde 性质 \(M>d\)，所以 \(P\gg_{C_1} d\log d\)。这说明若要逐层处理到 \(o(d\log d)\)，须放宽至少一项限制。前面的构造在这些要求下已达到正确数量级。

