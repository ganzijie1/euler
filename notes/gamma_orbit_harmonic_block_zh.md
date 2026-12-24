# 分子取值与余项条件的联合行列式

设 \(f=\sum_{i\ge0}\mu_i T^{-i-1}\)，\(\ell(T^i)=\mu_i\)，\(P_Q=[Qf]_{\ge0}\)。给定 \(k\ge1,h\ge0,\ a=k+h\)。用 \(Q=\binom Tj,\ k\le j<k+a\) 依次作列，前 \(k\) 行记录 \(P_Q(0),\ldots,P_Q(k-1)\)，余下 \(h\) 行记录 \(\ell(T^sQ),0\le s<h\)。所得矩阵 \(M\) 满足
\[
 \det M=(-1)^{k(k-1)/2}
 \frac{\prod_{i=0}^{k-1}i!}{\prod_{j=k}^{k+a-1}j!}
 \det(\mu_{i+j})_{0\le i,j<a}.
\]

写 \(G(T)=\prod_{i=0}^{k-1}(T-i)\)。各列均满足 \(Q(i)=0\)，故
\[
 P_Q(i)=\ell\left(\frac{Q(T)-Q(i)}{T-i}\right)
 =\ell\left(\frac{G(T)}{T-i}\frac{Q(T)}{G(T)}\right).
\]
矩阵是配对 \(\ell(UV)\) 关于两组基的矩阵。列基 \(Q/G\) 的次数依次为 \(0,\ldots,a-1\)，首项系数为 \(1/j!\)。行基的后 \(h\) 项 \(T^sG(T)\) 是首一的，前 \(k\) 项 \(G(T)/(T-i)\) 在 \(0,\ldots,k-1\) 上的取值矩阵为对角阵，对角元为 \(G'(i)\)。除以 Vandermonde 行列式即得符号和分子。

在标量逼近中，
\[
 \mu_i=\frac{B_{i+1}}{i+1}\left(1+\sum_t k_t(p_t^{i+1}-1)\right)\quad(i\ge1),\qquad\mu_0=0 .
\]
当 \(a\) 为奇数时奇偶分块使行列式为零。当 \(a\) 为偶数且各 \(k_t\) 为正时，非零块经行列符号调整是严格正定矩阵，由 Binet 表示可见。此公式直接涉及实际 Padé 条件。行列式本身衡量多个独立方向，不能单独推出每个解的高度下界。
