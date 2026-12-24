# 直接逼近欧拉常数的正定矩阵对

用[同余格](gamma_gompertz_congruence_zh.md)中的 Laguerre 整数 \(Q_n,P_n\)，\(G=eE_1(1)\)，\(R_n=Q_nG-P_n\)。置 \(N=n+1\)，
\[
 p_n=\frac{1+\sum_{k=1}^N k\binom Nk^2 k!
 (2H_{N-k}-H_k+1/k)}{N^2}.
\]
则
\[
 p_n-\gamma Q_n=e^{-1}R_n+C_n,\qquad
 C_n=\frac1{n+1}\int_0^1\int_0^1
 v(1-u)^{n+1}(1-v)^n e^{-uv}\,du\,dv .
\]
两项都是正测度的矩，前者支撑整个正半轴，后者支撑 \([0,1]\)。特别地，令
\[
 \alpha_n=\min_{v\ne0}\frac{\sum_{0\le i,j<n}v_iv_jp_{i+j}}
                              {\sum_{0\le i,j<n}v_iv_jQ_{i+j}} .
\]
则 \(\alpha_n>\gamma\)，单调不增，并满足
\[
 \log(\alpha_n-\gamma)=-(8+o(1))\sqrt n .
\]

## 积分恒等式

受[Aptekarev 路线的积分表示](https://rivoal.perso.math.cnrs.fr/articles/eulerconstant.pdf)启发，考虑
\[
 S_N(x)=\int_1^x ((x-u)(u-1)/u)^N\,du/u
 =\sum_{k=0}^N\binom Nk^2x^k(\log x+2H_{N-k}-2H_k).
\]
第二式把被积函数展开为 \(\sum_{k,l}(-1)^{k+l}\binom Nk\binom Nl x^k u^{l-k-1}\) 后积分。对角项给对数，其余用
\(\sum_{l\ne k}(-1)^{k+l}\binom Nl/(l-k)=\binom Nk(H_k-H_{N-k})\)，由 \(N!/\prod_{j=0}^N(z+j)\) 在 \(-k\) 的常数项得到。

对两侧求导再乘 \(xe^{-x}/N^2\)，在正半轴积分。右边由 \(\Gamma'(k+1)=k!(H_k-\gamma)\) 给出 \(p_n-\gamma Q_n\)，因为
\[
 \sum_{k=1}^N k\binom Nk^2 k!/N^2=\sum_{i=0}^n\binom ni^2 i!=Q_n.
\]
其中 \(k=0\) 的对数导数贡献为 \(1/N^2\)。

左边求导后为
\[
 \frac1N\int_0^\infty xe^{-x}\int_1^x
 ((x-u)(u-1)/u)^n(u-1)\,du/u^2\,dx.
\]
当 \(0<x<1\)，交换两重积分并令 \(x=uv\) 即为 \(C_n\)。当 \(x>1\)，交换积分并取 \(x=u+t\)，令 \(h=(u-1)/u\)，得到
\[
 \frac{n!}{N}\int_1^\infty e^{-u}h^{n+1}(1+N/u)\,du
 =n!\int_1^\infty e^{-u}h^n\,du/u=e^{-1}R_n.
\]
中间等号对首项分部积分。
## 紧支撑余项与递推

把 \(1/(n+1)\) 写为 \(\int_0^1w^n\,dw\) 即知 \(C_n\) 是 \([0,1]\) 上的正矩，变量为 \(w(1-u)(1-v)\)。展开 \(e^{-uv}\) 并用两个 beta 积分，得
\[
 C_n=(n!)^2\sum_{j=0}^\infty\frac{(-1)^j(j+1)!}{((n+j+2)!)^2}
 \sim n^{-4}.
\]
于是 \(C_{n+1}-2(n+1)C_n+n^2C_{n-1}=1/(n+2)^2\) 对 \(n\ge1\) 成立。事实上按共同分母 \(((n+k+1)!)^2\) 对齐并提出 \((n!)^2\)，在 \(k\ge1\) 的分子为
\[
 (-1)^k(k-1)!((n+k+1)^2+k),
\]
但 \(k=1\) 时应再加 \((n+1)^2\)。前式相邻项相消并抵消 \(k=0\) 项，故只剩所给余量。由 \(Q,R\) 的齐次递推可得
\[
 p_0=1,\qquad p_1=5/4,\qquad
 p_{n+1}=2(n+1)p_n-n^2p_{n-1}+1/(n+2)^2.
\]

## 逼近率

由[Gompertz 矩阵](gamma_gompertz_hankel_zh.md)的正权表示，\(R\) 项已给出下界 \(e^{-1}(G-\lambda_n)\)。上界取同一多项式 \(T=x^l L_j(x)\)，其中 \(l=\lfloor n^{3/4}\rfloor,j=n-1-l\)。在 \([0,1]\) 上 \(|T|\le e^{2\sqrt n}\)，而分母至少为 \(c_\epsilon((4-\epsilon/2)n)^{2l}\)。所以 \(C\) 项对商的贡献小于 \(\exp(-c n^{3/4}\log n)\)。下界和上界给出所述极限。单调性直接由多项式空间嵌套得出。

[有理数核验](verify_gamma_positive_laguerre.py)检查至 100 的递推，并在七个下标比较正积分级数的高精度数值。
