# 首层的素数平移与参数变化

取正整数 \(K\)，在 \(X_{a,n},Y_{a,n}\) 的每个求和项乘 \(K^j\)，其余不变。用 \(X_{a,n}(K),Y_{a,n}(K)\) 表示得到的列，取下标 0 的分量作比 \(z_a(K)=Y_{a,n,0}(K)/X_{a,n,0}(K)\)。令
\[
 I_{ab}(K)=\frac{b z_a(K)-a z_b(K)}{b-a}.
\]
用[离散集中性](gamma_ein_hp_tensor_periods_zh.md)时，\(i=n-j\) 的相邻比多出 \(1/K\)，故中心为 \(n^{1-1/a}K^{-1/a}\)，因此
\[
 z_a(K)-aH_n\to-\gamma+\log K,\qquad
 I_{ab}(K)\to-\gamma+\log K .
\]
各个整数列都仍有原来的连续性，因局部幂级数中只增加 \(p\) 整因子 \(K^j\)。

[模素数计算](gamma_ein_hp_tensor_mod_zh.md)的下标 \(j=p+t\) 产生额外因子 \(K^p\equiv K\)。故对 \(n=p\)，在每个不整除 \(b-a\) 的素数处
\[
 z_a(K)\equiv -(2a-1)K,\qquad I_{ab}(K)\equiv K\pmod p .
\]
在固定 \(K\) 内，这个平移量与幂次无关，特别 \(K=1\) 时各组同移 1。若把同一个素数操作直接用于所有参数，实数端的零值不一定保持。事实上
\[
 I_{34}(1)-2 I_{34}(2)+I_{34}(4)\to0
\]
而平移后极限为 \(1-4+4=1\)。乘各 \(X\) 的首坐标清分母可将这条关系写成真正的整数张量，按原方式做首坐标归一化仍给同一极限。

更一般地，若某种共同操作在参数 \(K\) 上增加 \(f(K)\)，且保持全部已知的乘法对数关系，就必须满足
\[
 f(KL)=f(K)+f(L)-f(1).
\]
若 \(f\) 为有理多项式，令 \(L=2\)，比较最高次项即可知 \(f\) 必为常数。因此所有固定 \(N\) 的下标 \(n=pN\) 给出的素数平移及其固定有理线性组合，因为均正比于 \(K\)，在要求对全部参数一致保持关系时只能给出零操作。这个反例未排除只在 \(K=1\) 上另行建立常数平移。
## 可以把平移量调成常数，但存在歧义

设 \(I_n(K)=I_{34}(K)\)。对所有正整数 \(K\)，定义
\[
 D_n=I_n(1)-2I_n(2)+I_n(4),\qquad
 J_n(K)=I_n(K)-(K-1)D_n.
\]
则 \(D_n\to0,\ D_p\equiv1\bmod p\)，故 \(J_n(K)\to\log K-\gamma\) 且 \(J_p(K)\equiv1\bmod p\)，包括 \(K=1\)。然而
\[
 \widetilde J_n(K)=J_n(K)-I_n(1)+D_n
\]
同样满足 \(\widetilde J_p(K)\equiv1\bmod p\)，极限却为 \(\log K\)，在 \(K=1\) 处确实有零值。这种调节不能保证极限关系在平移下保持。更一般地，给任何有理系数组合加 \(b D_n\)，都能任意改变下标为素数时的剩余类而不影响极限。

对照 [OpenAI 预印本中 Outline of the proof 及 The residue argument and the affine group](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)，其局部代数群必须实际包含在由原代数关系给出的局部像中。这里只是从指标平移得到各个代表式上的同余。上述 \(D_n\) 说明这个操作还没有在实数极限的等价类上良定义。

