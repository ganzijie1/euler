# 线性阶端点插值与整化

沿用[整化证明](gamma_bernoulli_oddjetclear_zh.md)的记号。可以取 \(k=\lfloor m/100\rfloor\)。对充分大 \(m\)，有整数式
\[
 e^{-1.92m}<S\gamma-A+\sum_{3\le p\le1010m}B_p\log p<e^{-1.82m},
 \quad S=4^m\,2(m+1)4^k D_0,
\]
其中只取奇素数，\(D_0\) 为原证明的小素数因子，\(\log D_0=o(m)\)。每个 \(B_p\) 仍满足[差分整除条件](gamma_bernoulli_fleck_zh.md)，取 \(N=1010m\)。这尚保留大量对数项。

## 一次投影

设 \(H=K+b,\ s=1+t,\ P=(2-s)^bs^H,\ T=s\,d/ds\)。在 \(s^{H+i}\) 上用特征值 \(H+i\)，可得
\[
 \binom{T-H-1}bP=(-2)^bs^H.
\]
按 Vandermonde 恒等式展开算子，用 \(\binom Tj=s^j\partial_t^j/j!\)。乘 \(t^{a-1}\) 积分，分部 \(j\) 次，因 \(a>b,\ j\le b\)，两端边界项均为零。于是
\[
 2^b I_H(a)=\sum_{j=0}^b\binom{H+b-j}{b-j}
 \sum_{i=0}^j\binom ji\binom{a-1+i}j J_+(a+i-j),
 \qquad I_H(a)=\int_0^1t^{a-1}(1+t)^Hdt.
\]
原证明中消去 \(C_-\) 的部分仍适用，前两行的分母和素数比较区间保持原界。故 \(KwJ_+\) 在内部所有整数下标均整，\(2^bKwI_H\) 也在去掉左端 \(b\) 个下标后整。将 \(t^{a-1}(1+t)^{H+1}\) 求导积分给出
\[
 (a+H)I_H(a)+(a-1)I_H(a-1)=2^{H+1}.
\]
因此 \(K2^{K+2b+1}w\) 为整数。若 \(C_+\ne0\)，在 \(a=2m+1\) 处将积分限制在 \([0.98,0.99]\)，得到
\[
 |C_+|J_+(a)\ge
 \frac{0.01\cdot0.98^{2m}\,0.01^b\,0.99^K}{K2^{2b+1}}>e^{-0.13m}.
\]
所以可取 Fourier 证明的 \(\delta=0.14\)。取 \(2000m\) 次独立求和已足够。远处修正的误差至多为
\(\exp((-\log16+0.14+0.01\log2+o(1))m)\)。

## 主项正性

在[端点插值](gamma_bernoulli_oddjet_zh.md)的生成函数中代入 \(y=0.01\)，得
\(\sum_{j<k} b_j\le 100^k \exp((0.0051+o(1))m)<e^{0.052m}\)。
双 Beta 积分中的余弦变换在实轴上一致趋于
\[
 \int_0^\infty \frac{e^{-\pi x}}{\pi}\cos(yx)\,dx
 =\frac1{\pi^2+y^2}.
\]
这是用 \(t=x^2\) 代换和双曲正弦乘积给出的 \(L^1\) 控制。故在 \(u,v\ge0.01\) 时有一致正下界。单个 Beta 变量落在 \(0.01\) 以下的概率至多 \(e^{-m}\)，可由 \(\int_0^{0.01}u^{a/2-1}du\) 除以 Beta 常数并用 Stirling 公式得到。故即使乘上指数增长的权重，负贡献仍可忽略。主项指数在
\[
 \log4-3\log3+0.01\log4+o(1)
 \quad\text{和}\quad
 \log4-3\log3+0.01\log4+0.052+o(1)
\]
之间，给出所述界。上述投影和两条积分递推的[有理数核验](verify_gamma_bernoulli_oddproject.py)覆盖 990 组参数。
