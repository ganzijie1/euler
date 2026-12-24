# 固定阶数的实投影极限

固定 \(h,L\)，令 \(N\to\infty\)，不要求 \(N=6p\)。用[高阶整数闭包](gamma_integer_moments_zh.md)中的 \(P\)，写
\[
 Z(x)=T_h P(x)=h\int_0^1(1-t)^{h-1}P(tx)\,dt
 =\sum_{n\ge L} \frac{c_n}{D(n)}x^{n-1}.
\]
该算子在 \(L^2\) 上有界，因为伸缩的范数至多 \(t^{-1/2}\)。其值域含全部多项式。原来 \(h\) 个零矩等价于 \(Z\) 在 1 处有至少 \(h\) 重零点，因 \(D(t)/(t+j)\) 对 \(0\le j<h\) 张成次数小于 \(h\) 的多项式空间。由[正积分](gamma_backward_beta_zh.md)，在这些零矩条件下
\[
 I(P)=\langle Z,K_h\rangle .
\]

## 取整后的极限空间

令 \(\mathcal P\) 为次数小于 \(h\) 的实多项式空间。\(T_h^*\) 为单射，且其像与 \(\mathcal P\) 的交只有零。确实，\(T_h^*f\) 的第 \(n\) 个矩为 \(O_f(n^{-h-1/2})\)，而非零的 \(\mathcal P\) 元素的矩为 \(\sum_{j<h}a_j/(n+j)\)，非零分子多项式使衰减不可能快于 \(n^{-h}\)。

正积分恒等式给出 \(T_h^*K_h-g\in\mathcal P\)。这里可先对任意具有零矩的实多项式使用 \(L=1\) 的差分展开，再用正交投影从稠密多项式延拓到 \(\mathcal P^\perp\)。于是 \(T_h^* f\in\mathcal P+\mathbb Rg\) 等价于 \(f\in\mathbb R K_h\)。由高阶闭包和连续性，\(S=A=B=0\) 的整数解对应的 \(Z\) 的闭包恰为 \(K_h^\perp\)。固定任意可实现的 \(S=s,A=a,B=0\)，其闭包恰为 \(\langle Z,K_h\rangle=s\gamma-a\) 的超平面。

## 回到有限维

写 \(k=h+r\)。有完全相同的 Bernstein 展开
\[
 Z(x)=\sum_{k=h}^{N-L} z_{k-h}\binom{N-1}k x^{N-1-k}(1-x)^k,\qquad
 z_{k-h}=b_{k-h}/\binom{N-1}k .
\]
对每个固定 \(Z\)，当 \(N\) 增大时这些系数一致逼近 \(Z(1-k/(N-1))\)。对单项式 \(x^j\) 的系数是 \(\binom{N-1-k}j/\binom{N-1}j\)，直接展开即可。因此 \(\|z\|_2/\sqrt N\to\|Z\|_2\)，而任何 \(N\) 都有 \(\|Z\|_2\le\|z\|_2/\sqrt N\)，后者由 Jensen 不等式和每个基函数积分为 \(1/N\) 得到。

令 \(V_N^0\) 为 \(S=A=B=0\) 的解在 \(z\) 坐标的实张成空间，\(V_N\) 仅要求 \(B=0\)，保留零矩和整数条件且 \(A\) 为整数。两者均在相同下标范围。则
\[
 \lim_{N\to\infty}\frac{\|\Pi_{V_N^0}{\bf1}\|_2}{\sqrt N}
 =\sqrt{1-\frac{(\int K_h)^2}{\|K_h\|_2^2}},
 \qquad
 \lim_{N\to\infty}\frac{\|\Pi_{V_N}{\bf1}\|_2}{\sqrt N}=1.
\]
上界用 \(\sum z_r/N=\int Z\) 和 Jensen 不等式。下界先固定逼近目标投影的多项式，再令 \(N\) 增长。第二式使用[整数满射](gamma_signed_surjectivity_zh.md)取得 \(S=0,A=1\) 的单个解，加上 \(K_h^\perp\) 即张成稠密空间。若 \(L<2h\)，只用下标不小于 \(2h\) 的解即可。

这也给出一个固定投影的极限式
\[
 \lim_{N\to\infty}\ \min_{S=s,A=a,B=0}\frac{\|z\|_2}{\sqrt N}
 =\frac{|s\gamma-a|}{\|K_h\|_2}.
\]
前提是满足相同整数条件的投影可实现。证明没有给出 \(N\) 随 \(h\) 增长的一致估计，不能直接代入 \(N=6p,\ h=p-1\)。

## 零投影空间的损失

记 \(\ell=\log h\)。上述第一个极限 \(R_h\) 具有展开
\[
 R_h=\frac{2}{\ell}-\frac{8+2\gamma}{\ell^2}+O(\ell^{-3}).
\]
令 \(t\) 的密度为 \(ht^{h-1}\)，\(Y=\log(h(1-t)/t)\)。Beta 积分对参数求导给出
\(\mathbb EY=\log h-H_{h-1}=-\gamma+O(1/h)\)，且 \(\mathbb E|Y|^j=O_j(1)\)，后者也可由[尾界](gamma_beta_next_moment_zh.md)得到。在 \(L^2(0,1)\) 中写 \(X=\log u-\gamma\)，则
\[
 h\ell^2 K_h(u)=1+2X/\ell+(3X^2+c_h)/\ell^2+O_{L^2}(\ell^{-3}),
 \quad c_h=3\operatorname{Var}(Y)-\pi^2 .
\]
在 \(Y\le\ell/2\) 上对 \((\log u+Y)/\ell\) 展开，余项由 \(O((1+|\log u+Y|^3)/\ell^3)\) 控制。其余部分用 \(Y\) 的正尾超多项式衰减即可。

对均匀的 \(u\)，\(X\) 的均值 \(m=-1-\gamma\)，方差为 1，三阶中心矩为 \(-2\)。故右侧标准差为 \(2/\ell+3(-2+2m)/\ell^2+O(\ell^{-3})\)，二范数为 \(1+2m/\ell+O(\ell^{-2})\)。两者相除即得结论。

## 对有限区间的一致上界

任取 \(N\) 和 \(h\)，若实子空间 \(W\) 中误差恒为零，则 \(\|\Pi_W{\bf1}\|_2/\sqrt N\le R_h\)，这是上面 Jensen 论证直接给出的有限上界。

当 \(N=6p,\ h=p-1,\ L=p+1\) 时，记 \(d=4p+1\)，可改进为
\[
 \frac{\|\Pi_W{\bf1}\|_2}{\sqrt d}\le
 \frac{2\sqrt{1-\tfrac5{16}\log^2 5}}{\log p}+O(1/\log^2p).
\]
事实上令 \(a_r\) 为[加权对偶向量](gamma_beta_next_moment_zh.md)，则 \(W\subset a^\perp\)。把 \(K_h\) 的展开对相应的 Beta 分布积分，得到
\[
 hN\ell^2 a_r=1+\frac{2}{\ell}\left(\log\frac{M-r}N-\gamma\right)+O(\ell^{-2}).
\]
余项对 \(r\) 一致，因为 \(\mathbb E|\log U|^j=O_j(1)\) 由负一次矩有界推出，而 \(\mathbb E\log U=H_{M-r-1}-H_N=\log((M-r)/N)+O(1/p)\)。投影到 \(a^\perp\) 的比例恰为 \(a_r\) 的标准差与均方根之比。取黎曼和极限，用区间 \([1,5]\) 上均匀分布的对数方差即得上界。这里的 \(O(1/p)\) 黎曼和误差由区间上导数有界得出。
