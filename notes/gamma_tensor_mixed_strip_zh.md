# 一阶终点关系与窄网格判据

研究草稿。沿用[逐层移动](gamma_tensor_mixed_polynomial_zh.md)的符号，取 \(n=2^k\)，\(d\) 为不超过 \(k\) 的最大奇数，\(A_d\) 为[配平分数](gamma_tensor_balanced_zh.md)。令
\[
 h=\lfloor k^2\sqrt n\rfloor,\qquad
 I=\{n+h,\ldots,n+h+d+1\}.
\]
第一参数 \(a\) 总在 \(I\) 中。第二参数 \(b\) 和形状组 \(s\) 联合选取，限定如下。

* 在原层取 \(b=n-1,\ldots,n+d-2\)。
* 第一条路径从原层的 \(b=n-1\) 出发，固定该值，至 \(s_0\)。
* 第二条路径从原层的 \(b=n\) 出发，固定该值，至 \(s_1\)。
* 第三条路径固定 \(b=n-1\)。

这里只考虑充分大的 \(k\)。记 \(\mathcal I\) 为这些 \((s,a,b)\)，其大小为 \(O(k^2)\)。对固定整数 \(p,q\)，\(q>0\)，设
\[
 V(p,q)=\min\left\{\sum_{\mathcal I}|w_{sab}|:
 p=qA_d+\sum_{\mathcal I}w_{sab}G_s(a,b),\quad w_{sab}\in\mathbb Z\right\}.
\]
下面推导
\[
 \begin{aligned}
 p=q\gamma&\implies V=O(2^k k^2),\\
 p\ne q\gamma&\implies
 \log V=\tfrac12(\log2)k^2-2k\log k+O_{p,q}(k).
 \end{aligned}
\]

## 整数解和行秩

原层含完整的 \(d\times d\) 网格，于是原层从整数权重能产生 \(A_d-H_d\)。其余每层只需由 \(a\) 方向的连续 \(d\) 点分离首列，因为 \(u_1(b)=1\)。因此逐层移动中的 \(c_1\) 公因数证明仍成立，所有整数对都有解。

在每一条固定 \(s,b\) 的线上，用 \(\Delta_a^d\) 将解限制到次数低于 \(d\) 的多项式，行范数为 \(2^d\le n\)。在原层用
\[
 (b+1)G_s(a,b+1)=(b+1+L_a)G_s(a,b)
\]
连接相邻的线，跨层仍用前文的一步关系。所有乘子在 \(u_j(a)\) 基上对角且非零。于是任意公共解均可写成
\[
 \sum_{j=1}^d t_j c_j(s)u_j(a)u_j(b)
\]
且 \(t_j\) 不依赖所选的线。为迫使所有 \(t_j\) 一致，只需施行
\[
 n\nabla_a G_{s_0}(a,n-1)+(d-1-L_a)G_{s_1}(a,n)=0.
\]
确实 \(u_{j+1}(n-1)=n u_j(n)/j\)，而
\(c_{j+1}(s_0)=-j(d-j)c_j(s_1)/n^2\)。所以第 \(j\) 项条件等价于
\((d-j)(t_j-t_{j+1})=0\) 对 \(1\le j<d\) 成立。两侧去掉各一个点后仍有 \(d\) 个取值，足以保证多项式恒等式。

所有整数关系行的一范数为 \(O(n)\)，公共解维数为一。由[整数舍入](gamma_tensor_mixed_lattice_zh.md)，写 \(M=\max_{\mathcal I}|G_s(a,b)|\)，则
\[
 |p-qA_d|/M\le V(p,q)\le |p-qA_d|/M+O(nk^2).
\]

## 两种实数尺度

记 \(R\) 为各形状对应的乘积比，\(t\) 为以各 Gamma 变量的形状代入所得的比值。对 \(2\le m\le 4k+8\) 可一致估计
\[
 \|R/t-1\|_m\ll\sqrt{km/n}.
\]
为说明这一点，令 \(Y=\log(R/t)\)。在 \(|u|\le n/4\) 由 Gamma 商展开有
\(\log\mathbb E e^{uY}\le Ck(|u|+u^2)/n\)，因为各形状均至少为 \(n/2\)。取 \(u=\sqrt{mn/k}\)，用 \(x^{2m}\le (2m)!\,u^{-2m}e^{ux}\) 对 \(x=|Y|\) 得 \(\|Y\|_{2m}\ll\sqrt{km/n}\)。又 \(\|e^{|Y|}\|_{2m}=O(1)\)，由 \(|e^Y-1|\le |Y|e^{|Y|}\) 得证。

原始配平分数的各处有 \(t=1+O(1/n)\)，故由
\[
 |\log R-P_d(R)|\le(1+R^{-1})|R-1|^{d+1}/(d+1)
\]
和 Cauchy–Schwarz 得
\[
 |A_d-\gamma|\ll n\log n\,(Ck/\sqrt n)^{d+1}.
\]
混合差分中 \(t=1+k^2/\sqrt n+O(k/n)\)。形状改动至多涉及 \(O(k)\) 次单位增量。置 \(\delta=k^2/\sqrt n\)，则 \(\|R-1-\delta\|_{2d}=O(\delta/k)\)。由正性及分部积分，
\[
 |G_s(a,b)|=\frac{d}{ab}\mathbb E[R|1-R|^{d-1}]
 \asymp \frac{d}{n^2}\delta^{d-1}.
\]
上界用 Hölder 不等式及 \((1+O(1/k))^d=O(1)\)，下界用概率至少一半的事件 \(|R-1-\delta|\le C'\delta/k\)。所以
\[
 \log M=-\tfrac12(\log 2) k^2+2k\log k+O(k),\qquad
 |A_d-\gamma|/M\le \exp(-k\log k+O(k)).
\]
代回整数舍入估计即得判据。

[精确运算检验](verify_gamma_tensor_strip.py)在 \(k=4,5,7,8,11\) 五组上逐行核对一阶终点关系、各步传送和公因数覆盖。模素数秩依次为 \(89,181,323,341,727\)，各比对应的变量个数少一。
