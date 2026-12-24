# 先固定次数再令二进尺度趋于无穷

取 \(B=2^m,\ m\ge1\)。对 \([0,1]\) 上有界变差函数定义
\[
 Q_r f=2^{-r}\sum_{i=0}^{2^r-1}f(i/2^r),\qquad
 D(f)=\sum_{r\ge0}(Q_r f-\int_0^1 f).
\]
这个级数绝对收敛，因为每项至多为 \(2^{-r}\operatorname{Var} f\)。取 \(f(y)=1/(1+y)\)，由调和数望远镜求和得 \(D(f)=\gamma\)。

## 极限与系数

[二进分组](gamma_tensor_strip_dyadic_zh.md)中暂将 \(d\) 固定，令 \(n=2^k\to\infty\)。取 \(x=1+y\)，在 \(s/B\le x<(s+1)/B\) 内定义
\[
 f_d(y)=\frac{1-(1-Bx/s)^d}{x}.
\]
则 \(A_d\to D(f_d)\)。事实上基项 \(P_d(R_{n,n})\) 的期望趋于 \(P_d(1)=0\)。对余项关于形状参数 \(a=\ell\) 取前向差分并乘 \(n\)，因分部积分，所得为 \(n\mathbb E[1-(1-R_{\ell,b_\ell})^d]/\ell\)，与 \(f_d(\ell/n-1)\) 相差 \(O_d(k/n)\)，由各固定阶矩公式即得。代入权重后总误差 \(O_d(k^2/n)\)。取负号后余下的和为 \(\sum_{r=0}^{k-1}(Q_r f_d-Q_k f_d)\)，极限即所述值。

记 \(C_j=D(y^j)\)。级别 \(r<m\) 的采样点都在小区间的左端点，其采样和为 \(H_{B-1}\)。其余级别分区后得到
\[
 A_d^\infty=H_{B-1}+\sum_{j=0}^{d-1}(-1)^j
 \left(C_j-\frac m{j+1}\right)\sum_{s=B}^{2B-1}\frac1{s^{j+1}}.
\]
由多项式 Euler–Maclaurin 公式，\(C_0=0\)，对 \(j\ge1\)，
\[
 C_j=-1+\sum_{\substack{2\le i\le j\\i\ {\rm even}}}
 \binom j{i-1}\frac{B_i}{i}\frac{2^i}{2^i-1}.
\]
这里 \(B_i\) 为 Bernoulli 数。固定次数后，原本随 \(n\) 变化的二项式分母已不出现在公式里。

## 误差两侧

对 \(g_s(y)=y^d/(s+y)\) 有
\[
 (-1)^{d+1}(\gamma-A_d^\infty)=
 \sum_{s=B}^{2B-1}s^{-d}\left(-D(g_s)+m\int_0^1g_s\right)>0.
\]
因 \(g_s\) 单调递增，右边各项同号。对 \(r\le \log_2 d\)，
\(Q_r g_s\le 2^{-r}/(s(\exp(d/2^r)-1))\)，这些采样值之和为 \(O_B(1/d)\)。更高的级别用变差界给出总误差 \(O_B(1/d)\)。故
\[
 |\gamma-A_d^\infty|\sim
 \frac{B^{-d}\log_2 d}{(B+1)d}.
\]

## 二进分母

\(C_j\) 总是 2 整的。由 Bernoulli 数的递推
\((i+1)B_i=-\sum_{h<i}\binom{i+1}h B_h\)，偶数 \(i\) 处归纳得 \(v_2(B_i)\ge-1\)，奇数 \(i>1\) 的项为零。于是 \(i-1-v_2(i)\ge0\) 即得。对 \(r\ge1\)，和 \(\sum_{s=B}^{2B-1}s^{-r}\) 的赋值恰为 \(-mr\)，因为只有 \(s=B\) 达到最低赋值。

设 \(d=2^a\)，\(a>v_2(m)\)。公式最后一项具有唯一最低赋值 \(-md+v_2(m)-a\)。所以最终分母至少为 \(B^d d/2^{v_2(m)}\)，乘以实误差后沿这组次数趋于无穷。
