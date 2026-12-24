# 零阶的正项展开和含奇数 zeta 值的单边界

置 \(D(r)=1-r/\operatorname{arctanh}r\)。从
\(\gamma=\int_0^1(1/t+1/\log(1-t))dt\)
代入 \(t=2r/(1+r)\)，得
\[
 \gamma-\frac12=\int_0^1\frac{D(r)}{r(1+r)^2}dr
 =\sum_{n\ge0} c_n(A_n-I_n),
\]
其中
\[
 c_n=\frac{n+1}{n+2}\frac{\binom{2n+2}{n+1}}{4^{n+1}},\quad
 A_n=\int_0^1(1-r^2)^n dr,\quad
 I_n=\int_0^1(1-r^2)^n\frac r{\operatorname{arctanh}r}dr .
\]
事实上 \(1/(r(1+r)^2)=(1/r+r-2)/(1-r^2)^2\)，在 \(1-r^2\) 上展开即得，且 \(c_n A_n=1/(2(n+2))\)。

取 \(m=n+1,\ \prod_{j=1}^{m-1}(x+4j^2)=\sum_{k=0}^{m-1} a_k x^k\)。有
\[
 I_n=\frac{\pi}{2(2m)!}\int_0^\infty
 \frac{s^2\prod_{j=1}^{m-1}(s^2+4j^2)}{\sinh(\pi s/2)}ds
 =\sum_{k=0}^{m-1}
 \frac{a_k(2k+2)!(2^{2k+3}-1)}{(2m)!\pi^{2k+2}}\zeta(2k+3).
\]
证明代入 \(r=\tanh v\)。以 \(\int_0^\infty e^{-\epsilon s}\sin(sv)ds\) 逼近 \(1/v\)，利用 \(\tanh v\operatorname{sech}^{2m}v=-(\operatorname{sech}^{2m}v)'/(2m)\) 分部积分。余弦变换由 \(e^{2v}\) 代换和 Beta 积分得
\[
 \int_0^\infty\cos(sv)\operatorname{sech}^{2m}v\,dv
 =\frac{\pi s\prod_{j=1}^{m-1}(s^2+4j^2)}
 {2(2m-1)!\sinh(\pi s/2)}.
\]
两端均可用支配收敛去掉阻尼，按正指数项展开双曲余割即可。

## 指数小的正尾项

写 \(D(r)=\sum_{k\ge1}g_k r^{2k}\)。各系数为正有理数，总和为 1。令 \(b_j=1/(2j+1)\)，有
\(g_n=b_n-\sum_{j=1}^{n-1}g_j b_{n-j}\)。
从 \(b_n/b_{n-1}\) 严格递增及上一步等式归纳即得正性。特别地 \(g_1=1/3\)，原正项级数的第 n 项等于 \(1/(12n^2)+O(n^{-3})\)，因 \(0\le D-r^2/3\le r^4\) 并可用 Beta 积分。

取 \(K,N\ge1\)，令 \(B_{n,k}=\operatorname{Beta}(k+1/2,n+1)/2\) 和
\[
 L_k=\int_0^1\frac{r^{2k-1}}{(1+r)^2}dr
 =(2k-1)(\log2+H_{k-1}-H_{2k-2})-1/2.
\]
由正项级数重排，
\[
 S_{K,N}=\frac12+\sum_{k=1}^K g_k L_k+
 \sum_{n=0}^{N-1} c_n(A_n-I_n-\sum_{k=1}^K g_k B_{n,k})
\]
满足
\[
 0<\gamma-S_{K,N}\le\tfrac12\operatorname{Beta}(K+1,N+1).
\]
事实上 \(c_n\) 递减，故其幂级数从 N 起的尾部不超过全和乘 \((1-r^2)^N\)。g 的尾部不超过 \(r^{2K+2}\)。相乘积分即可。取 \(K=N\) 时上界为 \(O(4^{-N}/\sqrt N)\)。

这里每次正逼近含 \(\log2\) 和到 \(2N+1\) 为止的归一化奇数 zeta 值。即使采用它们的代数独立性，也没有直接排除这些严格下界趋于有理数。
