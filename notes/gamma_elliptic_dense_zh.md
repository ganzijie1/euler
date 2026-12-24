# 稠密调和下标的整数权重与正核积分

设 \(1\le m<N\)，整数向量 \(c\ne0\) 满足
\[
 \sum_{n=1}^N c_n n^{-2j}=0\quad(1\le j\le m),\qquad H=\max|c_n|.
\]
当 \(m\ge\delta N,\ \delta>0\) 固定，最小可能的 \(\log H\) 为 \(2m\log N+O_\delta(N)\)。对任何这样的向量还有
\[
 \int_0^\infty\left|\sum_n\frac{c_n}{n^2+t^2}\right|
 \frac{2t\,dt}{e^{2\pi t}-1}\ \ge H e^{-O(N)}.
\]

## 整数权重

多项式 \(P(X)=\sum_n c_n\prod_{j\ne n}(1-j^2 X)\) 的次数至多 \(N-1-m\)，因为除以全乘积后在无穷处为 \(O(X^{-m-1})\)。代入 \(1/n^2\) 得
\[
 n^{2m}\mid c_n\prod_{j\ne n}(n^2-j^2),\qquad
 \left|\prod_{j\ne n}(n^2-j^2)\right|
 =\frac{(N-n)!(N+n)!}{2n^2}.
\]
故非零项满足
\[
 \log|c_n|\ge 2m\log n-2N\sum_{p\mid n}\frac{\log p}{p-1}.
\]
末尾的和在 \(1\le n\le N\) 上平均至多 \(\sum_p\log p/(p(p-1))<\infty\)。由 Vandermonde 行列式至少有 \(m+1\) 个非零项，其中至少一半满足 \(n\ge m/2\)。选取这些下标中末尾和最小的一项得下界。反向取 \(K=m+1\)，
\[
 c_n=(-1)^{K-n}\binom{2K}{K+n}n^{2K}\quad(1\le n\le K)
\]
并将其余项取零。对称延拓到 \([-K,K]\) 后用 \(2K\) 阶差分即证各矩为零，且总和为 \((2K)!/2\)。

## 从积分恢复权重

写 \(x=t^2/N^2,\ a_n=n^2/N^2,\ Q(x)=\sum c_n\prod_{j\ne n}(x+a_j)\)。在 \([1,2]\) 上全乘积不超过 \(3^N\)，且 \(2t\,dt=N^2dx\)，故文首积分至少为
\[
 3^{-N}e^{-2\pi\sqrt2 N}\int_1^2 |Q(x)|\,dx.
\]
将区间等分成 \(2N\) 段，隔段抽一段，每个抽中的区间选一点使函数绝对值至多 \(2N\int_1^2|Q|\)。在这些点做 Lagrange 插值，距离至少为相应序号差除以 \(2N\)，故在 \([-1,0]\) 上
\[
 |Q|\le 2N\int_1^2|Q|\,dx\cdot
 (6N)^{N-1}2^{N-1}/(N-1)! .
\]
而 \(|Q(-a_n)|=|c_n|(N-n)!(N+n)!/(2n^2 N^{2N-2})\ge |c_n|e^{-O(N)}\)，合并即得。

## 对无理性方法的限制

若再有 \(\sum c_n\log n=0\)，置 \(B=\sum c_n,\ T=\sum c_n(H_n-1/(2n))\)。当核在正半轴不变号时，Binet 公式给出
\[
 |T-B\gamma|\ge\exp(2m\log N-O_\delta(N)).
\]
因此要用这样的正核得到趋零的整数线性形式，清掉 \(T\) 的分母后还需要约去至少同量级的公因子。这个结论未限制最终约分后的精度，也未排除变号核中的积分抵消。
