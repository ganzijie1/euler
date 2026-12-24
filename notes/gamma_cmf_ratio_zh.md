# 多参数轨迹的投影比值

对 [Kalisch 等人猜想 1](https://arxiv.org/pdf/2610.13919#page=9)，考虑秩 \(r\ge3\)、非正上参数方向 \(a_i\) 和严格正的下参数方向 \(b_i\)，全部为整数。设
\[
 b=\min b_i>0,\quad k=\#\{i:b_i=b\}\ge2.
\]
用原始欧拉导数基，\(H_n=\Phi_{M_{0,t}}(n)^{-T}\)，\(p,q\) 用原文定义 19。以下推导支持全部上述方向上任意固定非零实列 \(v\) 的比值收敛
\[
 \frac{p^tH_nv}{q^tH_nv}\to\gamma .
\]
这里不假设完整向量收敛到论文定理 3 中的状态向量。[三阶轨迹](gamma_cmf_112_zh.md)表明这两条命题需要分开。

## 从伴随解恢复比值

写 \(A_i=-na_i,\ B_i=nb_i\)，
\[
 U(X)=\prod_{i=1}^r(X-B_i),\qquad
 V(X)=(-1)^{r-1}\prod_{i=1}^{r-1}(X+1+A_i),\qquad
 L=U(D)+zV(D),\quad D=z\,d/dz .
\]
取 \(W(x)=\prod_i\Gamma(1+B_i+x)^{-1}\prod_i\Gamma(1+A_i-x)^{-1}\)，令
\[
 g_l(z)=[s^l]\sum_{m=-\max B_i}^\infty W(m+s) z^{m+s},\qquad l=0,1 .
\]
由 \(\prod_i(x+B_i)W(x)=\prod_i(1+A_i-x)W(x-1)\)，两者满足伴随方程 \(U(-D)g+V(-D)(zg)=0\)。最右侧因至少两个零因子而截断，最左侧以下亦然。

令 \(P_v(x)\) 是关于 \(X\) 的下列多项式按 \(X^i\mapsto v_i\) 作线性替换的结果
\[
 \frac{U(X)-U(-x)}{X+x}+
 \frac{V(X)-V(-x-1)}{X+x+1}.
\]
这是配对 \(C_L(z^x,y)\) 在 1 的系数行作用于 \(v\)，因为乘回分母对应对配对施行 \(D\)，得到 \(gLy-yL^*g\)。下参数 \(B_i\) 增一的解转移为 \(B_i-D\)，上方 \(A_i\) 增一的解转移为 \(D+1+A_i\)。前者的交织算子为 \(B_i+1-D\)，后者为 \(D+1+A_i\)，它们的伴随分别把新 \(g_l\) 送回旧 \(g_l\)，由 Gamma 递推即得。与[三阶配对](gamma_cmf_112_zh.md)同样，配对值沿转移保持。

初始 \(g_0=1,\ g_1=\gamma+\log z\)。将 \(U=X^r,\ V=(-1)^{r-1}(X+1)^{r-1}\) 代入差商，在 \(x=0\) 处值为 \((-1)^{r-1}q^tv\)，导数为 \((-1)^rp^tv\)。因此
\[
 \frac{p^t H_nv}{q^t H_nv}-\gamma
 =-\frac{\sum_m(WP_v)'(m)}{\sum_m W(m)P_v(m)}.
\]

## 正权区与右尾

记 \(i=m+bn,\ c_l=b-a_l>0,\ d_l=b_l-b\ge0,\ c_*=\min c_l\)。在 \(0\le i\le nc_*\) 上
\[
 w_i=W(i-bn)=\frac1{(i!)^k\prod_{d_l>0}(nd_l+i)!\prod_l(nc_l-i)!}.
\]
相邻比
\[
 \frac{w_{i+1}}{w_i}=\frac{\prod_l(nc_l-i)}
 {(i+1)^k\prod_{d_l>0}(nd_l+i+1)}
\]
严格递减，在 \(i\sim uR\) 时趋于 \(u^{-k}\)，其中
\(R=(\prod_l c_l/\prod_{d_l>0}d_l)^{1/k} n^{1-1/k}\)。
因此 \(i/R\to1\) 且任何固定相对窗口外的总权重占比为 \(O(e^{-\eta R})\)，其中 \(\eta>0\) 可依赖窗口。对数导数为
\[
 W'/W=\gamma-kH_i-\sum_{d_l>0}H_{nd_l+i}+\sum_l H_{nc_l-i}.
\]
在 \(i/R\) 位于正紧区间时等于 \(-k\log(i/R)+o(1)\)，全区间为 \(O(\log n)\)。故绝对值的加权均值趋零。

令 \(j\) 为 \(v\) 的第一个非零坐标，\(h=r-1-j\)。对 \(x=-bn+o(n)\)，有
\[
 n^{-h}P_v(x)\to v_j[X^j]\frac{\prod_i(X-b_i)}{X-b}\ne0.
\]
这里第二个差商只给低一阶项，首项非零性用到全部 \(b_i>0\)。全求和区间上 \(P_v=O(n^h),\ P'_v=O(n^{h-1})\)。这证明正权区的分母量级为 \(n^h\sum w_i\)，分子为其小量。

左侧 \(i<0\) 至少 \(k\) 重零，无一阶贡献。右侧 \(i>nc_*\) 只有在最小 \(c_l\) 唯一时才有一阶项，最多延续到第二小的 \(nc_l\)。越过第一端点的倒数 Gamma 导数的模为 \((i-nc_*-1)!\)，来自 \(1/\Gamma\) 在非正整数处的导数。故一致地有
\[
 \log|W'(i-bn)|=-(\sum d_l+\sum c_l)n\log n-i\log n+O(n)
\]
在非零尾项处成立，直接逐项使用 Stirling 即得。相比 \(w_0\) 的对数额外损失至少 \(nc_*\log n-O(n)\)。故右尾也可忽略，结论成立。
