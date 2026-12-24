# 固定倍数区间上用 Möbius 反演约束尾和

取固定 \(C>1,\eta>0\)，整数权重支集在 \([N,CN]\)，高度 \(H\le N^{13/30-\eta}\)。设 \(A=\sum w_j\)，只要求 \(B=\sum w_j h_j\in\mathbb Z\)。则
\[
 |A|\le HN^{2/15+o(1)},\qquad
 \left|B-A\gamma-\sum w_j\log j\right|\le HN^{-43/30+o(1)}.
\]
这推广了[二倍区间结果](gamma_tree_band_primes_zh.md)。所用素数分布结果仍为 [Guth 与 Maynard 的推论 1.3、1.4](https://arxiv.org/pdf/2405.20552#page=3)。

令 \(W(t)=\sum_{j>t}w_j+w_t/2\)，这里 \(t\) 为正整数。记
\[
 F(t)=\sum_{m\ge1}W(mt)/m,\quad
 K=\lceil 2C\rceil+2,\quad D=2\operatorname{lcm}(1,\ldots,K).
\]
对 \(t\ge N/2\)，只有 \(m\le K\) 可能有贡献。相邻整数处 \(W\) 的改变量至多 \(H\)，故 \(F\) 的改变量至多 \(KH\)。

对每个 \(p\ge N/2\) 的素数，充分大时 \(p^2>CN\)，故 \(pB\equiv F(p)\pmod p\)。这里扣掉的半权项恰好对应 \(-1/(2j)\)。整数 \(DF(p)\) 被 \(p\) 整除。由推论 1.3，在 \([N/2,CN]\) 上相邻素数的距离及到下一素数的距离都至多 \(N^{17/30+o(1)}\)。从 \(CN\) 以外的第一个素数倒推，每步整数变化至多 \(DKH N^{17/30+o(1)}=o(N)\)，因此 \(F(p)=0\)。

于是 \(F(t)\ll_C H N^{17/30+o(1)}\)。有限求和的 Möbius 反演给出
\[
 W(t)=\sum_{d\ge1}\frac{\mu(d)}d F(dt).
\]
所以 \(W(t)\) 也有相同的界。改回完整尾和只差至多 \(H/2\)，分部求和即得第二式。

对 \(N/2\le t< N\)，有 \(W(t)=A\)。由推论 1.4，对每个固定 \(1\le d\le K\)，除去 \(o(N)\) 个整数 \(t\)，在 \(dt\) 右侧距离 \(N^{2/15+\epsilon}\) 内有素数。这可直接在 \([dN/2,dN]\) 上应用，指数先取 \(\epsilon/2\)。取同时满足所有条件的一点，则每个 \(F(dt)\ll_C H N^{2/15+\epsilon}\)。再用反演即得第一式。

## 平均误差的改进

由 [Stadlmann 的素数间距平方和估计](https://arxiv.org/abs/2212.10867)，上述第二式可改进为
\[
 \left|B-A\gamma-\sum w_j\log j\right|\le H N^{-177/100+o(1)} .
\]
事实上 \(|F(t)|\) 至多是 \(KH\) 乘以到下一素数的距离，故在 \(N/2\le t\le CN\) 上的绝对值和为 \(O(H N^{1.23+o(1)})\)。反演后 \(W\) 的绝对值和满足同样的界。完整尾和的修正总量是 \(O_C(HN)\)。用 \(R_j-R_{j+1}\ll j^{-3}\) 分部求和，再用 \(|A|R_N\ll H N^{-2+2/15+o(1)}\) 即得。

如果对数和为零，高度为 \(N^{o(1)}\)，无穷多次 \(A\ne0\)，则 \(\gamma\) 有理或其无理性指数至少为
\[
 1+\frac{177/100}{2/15}=\frac{571}{40}.
\]
该命题没有给出非零输出的存在性。

## 以黎曼猜想为附加输入

采用 [Selberg 的条件平方和估计，见推论 2](https://arxiv.org/pdf/1802.07609#page=11)
\(\sum_{p_{n+1}\le x}(p_{n+1}-p_n)^2\ll x\log^3 x\)。
则最大间距也至多 \(O(\sqrt N\log^{3/2}N)\)。取 \(H\le N^{1/2-\eta}\)，前述整除提升仍成立。平均绝对值估计给出
\(\sum_{N/2\le t\le CN}|W(t)|\ll_C HN\log^3 N\)。
在前半段 \(t<N\) 求和控制 \(A\)，在后段分部求和。若对数和为零，则
\[
 |A|\ll_C H\log^3 N,\qquad |B-A\gamma|\ll_C H(\log N)^3/N^2.
\]
因此若高度为 \(N^{o(1)}\) 且无穷多次 \(A\ne0\)，则在此附加假设下 \(\gamma\) 有理或为 Liouville 数。
