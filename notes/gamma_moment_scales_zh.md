# 任意固定阶的误差消去与缩放组合的分母

取固定 \(d\ge1\)，设
\[
 R(z)=\prod_{r=1}^{d-1}\frac{z-4^r}{1-4^r}=\sum_{i=0}^{d-1}b_i z^i,\quad
 Z_n=\sum_{i=0}^{d-1}b_i Y_{n,2^i}.
\]
则 \(\gamma-Z_n\sim c_d(\log n)^{-2d}\)，其中 \(c_d\ne0\)。但对 \(0<\eta<1\)，在 \([N,2N]\) 内除 \(O_{d,\eta}(N^\eta)\) 个例外外，仍有
\[
 \log\operatorname{den}(Z_n)\ge(\eta/100)n\log n .
\]

## 实数误差

沿用[余弦变换](gamma_moment_block_error_zh.md)。组合后的生成函数只需将 \(\Phi(w)\) 换成 \(\sum b_i\Phi(w/2^i)\)。这些变换在同一去角邻域解析。分部积分得到 \(w^{-2r}\) 的系数
\((-1)^r g^{(2r-1)}(0)R(4^r)\)。前 \(d-1\) 个都消失，而
\[
 g^{(2d-1)}(0)=2(2d-1)!\left(\frac{(-1)^d}{d!}+\frac1{(2d-2)!}-\frac1{(2d)!}\right)
\]
非零，因为括号乘 \((2d)!\) 是奇数。故 \(c_d=(-1)^d4^d g^{(2d-1)}(0)R(4^d)\)。

## 块号的剩余类

按[变素数估计](gamma_moment_almost_zh.md)取 \(N^{\beta/2}<p<N^\beta,\ \beta=\eta/10\)。写 \(n=pa+s\) 并固定 \(a\equiv b\bmod(p-1)\)。把 \(4^{-1}\) 在 \(\mathbb Z_p^\times\) 中写为 \(\omega u\)，其中 \(\omega^{p-1}=1,\ u\equiv1\bmod p\)。在[整块插值](gamma_moment_interpolate_zh.md)中，第 \(2(a+j)\) 次系数变成
\(C_j(a)R(4^{-(a+j)})\)。因此只需使用
\[
 \widetilde C_j(X)=C_j(X)R(\omega^{b+j}u^{X+j}).
\]
指数由 \(p\) 进对数定义。在闭单位盘上新因子范数至多 1，且负下标仍保持所需的各个零点。因 \(R(1)=1\)，分母中的 \(P_{2n}(0)\) 不变。

## 极点的赋值

[差商分析](gamma_moment_unscaled_zh.md)的极点权重增加了 \(v_p(R(\omega^{b-l}))\)。此量非负且一致为 \(O_d(p/\log p)\)。事实上每个因子分子都是 \(4^r\) 与单位根之差，赋值至多为 \(v_p(4^{r(p-1)}-1)\)，用整数大小估计即可。没有极点因此消失。

同一正斜率参数 \(b'\ge1\) 下，各下标差是 \(p\) 的倍数。原权重的相邻候选差至少为 \(2p-p/(p-1)-4\)，见[有理权重估计](gamma_moment_window_rational_zh.md)。附加赋值为 \(o_d(p)\)，故仍能严格区分。斜率零的赋值非负。取 \(l=a_0\bmod p^2\) 作比较，权重至多 \(4p^2\)，用 \(20p^2\) 至 \(20p^2+10\) 的差商即得同样矛盾。

增加模 \(p-1\) 的分组使每个素数至多有 \(O(p^8)\) 个例外。对素数求和得到 \(O(N^{9\beta})\)，足够推出所述界。
