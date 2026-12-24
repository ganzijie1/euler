# 用素数对上界筛确定混合公式的权重量级

沿用[混合公式](gamma_residue_mixed_zh.md)。在该文的条件下
\[
 T_{\min}\asymp N^3/\log N.
\]
以下补足下界中的两个对数。

假设存在一列参数使 \(T=o(N^3/\log N)\)，取前文筛出的相邻素数对 \(p,p+h\)。共有 \(\gg N/\log N\) 对，\(1\le h\le H=C_2\log N\)，且
\[
 \|f_h(p)\|=o(1),\qquad f_h(x)=\frac{Ah}{x(x+h)}.
\]
前文的初等下界保证 \(N^3/\log^3 N\ll A\ll N^3/\log N\)。因此 \(x\in J=[0.6N,0.8N]\) 时
\[
 \frac1{N\log^3N}\ll f_h''(x)\ll\frac1N.
\]

## 等差数列上的平滑权

固定正整数 \(L\ge2\)。取
\[
 W(t)=L^{-2}\left|\sum_{j=0}^{L-1}e^{2\pi i jt}\right|^2 .
\]
它非负，常数项为 \(1/L\)，在上述所有素数对处 \(W(f_h(p))\ge1/2\) 对充分大 \(N\) 成立。对 \(d\le N^{1/20}\)，任意剩余类 \(u\) 都有
\[
 \sum_{n\in J,\ n\equiv u\bmod d} W(f_h(n))
 =\frac{|J|}{Ld}+O_L(N^{3/5}).
\]
给出初等证明。对每个非零频率 \(1\le k<L\)，令 \(g(t)=k f_h(u+dt)\)。一阶导数单调，范围长度为 \(O_L(d)\)，二阶导数至少为 \(c d^2/(N\log^3N)\)。剔除一阶导数距整数小于 \(d/\sqrt N\) 的部分，剔除的整点数为 \(O_L(\sqrt N\log^3 N+d)\)。其余 \(O_L(d)\) 个区间上每段指数和为 \(O(\sqrt N/d)\)。为见后者，把首尾跨界项去掉，写
\[
 e(g(n))=\frac{e(g(n+1))-e(g(n))}{e(g(n+1)-g(n))-1},
 \qquad e(t)=\exp(2\pi i t).
\]
分母倒数的实部固定，虚部单调且绝对值为 \(O(\sqrt N/d)\)，分部求和即得。负频率取共轭。

## 筛权

令 \(Z=N^{1/40}\)，只用不整除 \(2h\) 的素数，选取由它们组成的无平方因子数 \(d\le Z\)。对 \(d\mid n(n+h)\) 有 \(2^{\omega(d)}\) 个剩余类。记
\[
 g(d)=2^{\omega(d)}/d,\quad
 w(d)=\prod_{p\mid d}2/(p-2),\quad G=\sum_{d\le Z}w(d),
\]
其中和与后面的筛权都限于上述集合。令
\[
 y_r=\mu(r) w(r)/G,\qquad
 \lambda_d=g(d)^{-1}\sum_{d\mid r}\mu(r/d)y_r.
\]
则 \(\lambda_1=1,\ |\lambda_d|\le d\)。利用
\(1/g((d,e))=\sum_{r\mid(d,e)}1/w(r)\) 和 Möbius 反演，
\[
 \sum_{d,e}\lambda_d\lambda_e g([d,e])
 =\sum_r y_r^2/w(r)=1/G.
\]
若 \(n,n+h\) 都是素数，则 \(\sum_{d\mid n(n+h)}\lambda_d=1\)。用这个和的平方加权并展开，代入上面的剩余类估计，得到
\[
 \sum_{\substack{n\in J\\n,n+h\ {\rm prime}}}W(f_h(n))
 \le \frac{|J|}{L G}+O_L(N^{3/5}Z^6).
\]
误差用 \(Z^2\) 对指标，每对权重积至多 \(Z^2\)，每对至多 \(Z^2\) 个剩余类。

## 平均与矛盾

只考虑不超过 \(Y=Z^{1/10}\) 的允许素数。对其全部无平方因子乘积以 \(w\) 赋权，归一化后 \(\log d\) 的均值为
\(\sum_{p\le Y,\ p\nmid2h}2(\log p)/p\le(2+o(1))\log Y\)。
由 Markov 不等式，至少一半权重在 \(d\le Z\)。用 Euler 乘积与调和级数，
\[
 G\gg \log^2 N\prod_{p\mid h,\ p>2}(1-2/p).
\]
这里用到 \((1-2/p)^{-1}\ge(1-1/p)^{-2}\)。右端乘积的倒数在 \(h\le H\) 上平均有界，展开后其均值至多 \(\prod_{p>2}(1+2/[p(p-2)])\)。

因此前述相邻素数对的数目至多
\[
 O\left(\frac{N}{L\log N}\right)+O_L(N^{3/4}\log N).
\]
第一项隐常数与 \(L\) 无关。先固定充分大的 \(L\)，再令 \(N\) 趋于无穷，与下界矛盾。由此得出权重的准确量级。结论描述的是实现给定有理数需要多少项，仍需另外证明能取得一列约分后误差趋零的目标。
