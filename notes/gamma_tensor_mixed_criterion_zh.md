# 变动分母形状后的整数输出判据

以下研究推导需独立复核。取 \(n=2^k\)，充分小的固定 \(\alpha>0\)，取奇数 \(d\sim\alpha n/k\)。取 \(0<\epsilon<1/10\) 固定，区间 \(I=[n,(1+\epsilon)n]\cap\mathbb Z\)。在[混合差分](gamma_tensor_mixed_lattice_zh.md)中让分母的 \(k\) 个 Gamma 变量形状都变为 \(z\)，其中 \(2n\le z\le2n+d+1\)。记相应输出为 \(G_z(a,b)\)。原始逼近 \(A_d\) 仍用[配平构造](gamma_tensor_balanced_zh.md)和 \(z=2n\)。

给定整数 \(p,q\)，记 \(V(p,q)\) 为下式整数解的最小一范数
\[
 p=qA_d+\sum_{z,a,b}w_{zab}G_z(a,b).
\]
每个混合差分消去对数均值，对每个 \(z\) 都成立。

## 所有整数均可达到

每层的对角展开系数为
\[
 c_j(z)=\frac{(-1)^j}{j}\binom dj j!\frac{\binom{n+j-1}j^{k-1}}{\binom{z-1}j^k}.
\]
故混合差分的整数张成等于所有 \(c_j(z)\) 的整数张成。只看 \(c_1(z)=-dn^{k-1}/(z-1)^k\)。当 \(z=2n+1\) 时此数为 \(-d/n^2\)，其分子仅可能含 \(d\) 的素因子。对任意奇素数 \(r\le d\)，选 \(z-1\) 被 \(r^{\lfloor\log_r d\rfloor}\) 整除，这是长度 \(d+2\) 的连续区间能做到的。此时
\[
 v_r(c_1(z))\le -(k-1)\lfloor\log_r d\rfloor .
\]
对于 \(r=2\)，\(-d/n^2\) 的赋值已经足够。故这些 \(c_1(z)\) 的整数张成包含 \(1/\operatorname{lcm}(1,\ldots,d)\)，从而包含 \(H_d\) 及所有整数。因 \(A_d-H_d\) 在原层的张成中，每个 \(p,q\) 都有解。

## 层间关系

相邻层满足
\[
 z^k G_{z+1}=(z-1-L_a)^kG_z
\]
因为 \(\binom{z-1}j/\binom zj=(z-j)/z\)。每层使用[小整数行](gamma_tensor_mixed_short_zh.md)时，只需把算子中的 \(2n-2\) 换成 \(z-2\)。每层解空间只有一维，层间关系又强制相邻倍数相同。确实右端在去掉最右 \(k\) 个网格点后仍不恒为零，由多项式次数即知。因此全部整数关系行张成余维一的空间，各行一范数为 \(e^{o(d)}\)。记 \(M=\max|G_z(a,b)|\)，由整数舍入得
\[
 |p-qA_d|/M\le V(p,q)\le |p-qA_d|/M+e^{o(d)} .
\]

## 实方向的高度

以 \(R\) 表示形状为 \(a,b,z\) 的乘积比。分部积分两次得到
\[
 G_z(a,b)=-\frac{d}{ab}\mathbb E[R(1-R)^{d-1}]<0,
\]
其中 \(d\) 为奇数。任取参数子列使 \(ab\,n^{k-1}/z^k\to t\)，则 \(e^{-\alpha/2}\le t\le(1+\epsilon)^2\)。除以该确定性尺度后，对数的指数矩仍有[相同的极限](gamma_tensor_weighted_centers_zh.md)，因为形状 \(z=2n+O(n/k)\)。故
\[
 \lim d^{-1}\log M=
 \max\{J_+((1+\epsilon)^2),\,J_-(e^{-\alpha/2})\},
\quad
 J_\pm(t)=\sup_{\pm(te^x-1)>0}
 \left(\log|te^x-1|-\frac{x^2}{3\alpha}\right).
\]
两个端点都可达到。取 \(\alpha\) 充分小，第一项趋近 \(\log(2\epsilon+\epsilon^2)<0\)，第二项趋于负无穷。记上式右端为 \(-\lambda<0\)，有 \(-\lambda>J(\alpha)\)。

## 二分判据

因此对固定 \(p,q\)，\(q>0\)，
\[
 \lim_{k\to\infty}\frac{\log(1+V(p,q))}{d}
 =\begin{cases}
  0,&p/q=\gamma,\\
  \lambda,&p/q\ne\gamma .
 \end{cases}
\]
第一种情形使用 \(|p-qA_d|\le\exp((J(\alpha)+o(1))d)\)，第二种情形使用 \(|p-qA_d|\to|p-q\gamma|>0\)。尚需排除对某个固定整数对存在次指数大小的解。
