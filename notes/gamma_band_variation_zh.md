# 固定比例区间上整数权重的总变差

固定 \(0<\alpha<1\)。设整数权重 \(w_n\) 支撑于 \([\alpha M,M]\)，记
\[
 S=\sum w_n\ne0,\quad H=\sum|w_n|,\quad
 \sum_n w_n(H_n-1/(2n))\in\mathbb Z.
\]
不要求对数消去或部分和非负。以下推导给出
\[
 H\gg_\alpha \frac M h \min(|S|,M).
\]
其中按 [Li 定理 1.1](https://arxiv.org/pdf/2407.05651#page=2) 可取 \(h=M^{2/43+\epsilon}\)，隐常数另依赖 \(\epsilon>0\)。在 [RH 下的 Selberg 均方估计](gamma_forest_support_RH_zh.md) 下可取 \(h=C_\alpha\log^2 M\)。

## 同余条件的连续形式

记 \(I=[\alpha M/3,\alpha M/2]\)，\(K=\lceil3/\alpha\rceil,\ B=K!\)。置
\[
 f(x)=\sum_{n>x}w_n,\quad G(x)=\sum_{j\le K}f(jx)/j,\qquad
 G_*(x)=\sum_{j\le K}\big(f(jx)+w_{jx}/2\big)/j ,
\]
非整数下标与越界下标的权重均取零。对 \(p\ge\alpha M/3\) 的奇素数，充分大时 \(p^2>M\)。整数调和投影乘 \(p\) 后模 \(p\) 化简得 \(G_*(p)\equiv0\pmod p\)。故 \(BG_*(p)/p\) 是整数。对 \(x\in I\)，反演给出
\[
 BS/x=\sum_{j\le K}\mu(j) BG(jx)/(jx).
\]

设 \(\mathcal E\subset I\) 由这样的 \(x\) 组成，对每个 \(1\le j\le K\)，区间 \([jx,jx+h]\) 都有素数 \(p_j\)。固定任意 \(\delta>0\)，可使 \(|I\setminus\mathcal E|\le\delta M\)。在 Li 定理下选略小的指数并将起点向上取整即可。在 RH 下，Selberg 估计和高次素数幂的例外集给出 \(O_\alpha(M\log^2 M/h+h\sqrt M\log M)\) 的上界，故只需使 \(C_\alpha\) 充分大，允许其依赖选定的 \(\delta\)。

令 \(\|u\|\) 为到最近整数的距离。对 \(x\in\mathcal E\) 用 \(BG_*(p_j)/p_j\) 代替反演各项，得到
\[
 \|BS/x\|\ll_\alpha Hh/M^2+
 M^{-1}\sum_{j,k\le K}\ \sum_{kjx\le n\le kjx+kh}|w_n|.
\]
第一项来自分母变化。第二项包含每次跨过的全部跳跃及端点。每个固定的 \(n,j,k\) 对应起点集长至多 \(h/j\)，故
\[
 \int_{\mathcal E}\|BS/x\|\,dx\ll_\alpha Hh/M.
\]

## 距离积分的下界

变换 \(u= B|S|/x\) 后得到区间 \([2v,3v]\)，其中 \(v=B|S|/(\alpha M)\)，且 \(|dx/du|\asymp_\alpha M/v\)。若 \(v<1/6\)，则全段距离至少 \(2v\)。若 \(v\ge1/6\)，区间中距离小于 \(\eta\) 的部分长度至多 \(2\eta(v+2)\)。取足够小的固定 \(\eta>0\)，再取充分小的 \(\delta=\delta(\alpha)>0\)，就有
\[
 \int_{\mathcal E}\|BS/x\|\,dx\gg_\alpha M\min(1,|S|/M).
\]
合并即得结论。

对任意有理调和投影，可把权重乘其既约分母后再应用。此界限制了固定比例区间上的小高度构造，仍允许积分中出现正负消去。
