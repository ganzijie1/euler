# 拉盖尔展开中移动截断点

令 \(L_k(x)=\sum_{j=0}^k\binom kj(-x)^j/j!\)，
\(Q_k=(-1)^k k!L_k(1)\)。由生成函数或三项递推，
\[
 Q_0=1,\quad Q_1=0,\quad Q_{k+1}=-2k Q_k-k^2Q_{k-1}.
\]
取 \(m\ge1,\ N\ge m\)，在权重 \(e^{-x}\) 下将 \(x^m(\log x+\gamma)\) 正交投影到次数不超过 \(N\) 的多项式，记其在 1 处的值为 \(A_{m,N}\)。

## 有理数公式

直接积分或用 Rodrigues 公式得到
\[
 \int_0^\infty e^{-x}x^s L_k(x)\,dx=(-1)^k\Gamma(s+1)\binom sk .
\]
在 \(s=m\) 求导并加入 \(\gamma\) 倍的原式，\(k\le m\) 时系数为
\((-1)^k m!\binom mk (2H_m-H_{m-k})\)，\(k>m\) 时为
\((-1)^{m+1}(m!)^2(k-m-1)!/k!\)。因 \(x^m\) 本身投影不变，
\[
 A_{m,m}=2H_m+\sum_{h=1}^m(-1)^h(h-1)!\binom mh^2.
\]
这里将 \(L_k(1)\) 展开后，使用
\(\sum_{l=0}^h(-1)^l\binom hlH_{h-l}=(-1)^{h-1}/h\)，该恒等式对积分表示 \(H_j=\int_0^1(1-t^j)/(1-t)\,dt\) 作有限求和即得。因此
\[
 A_{m,m+h}-A_{m,m+h-1}
 =\frac{(-1)^{h+1}(h-1)!\, Q_{m+h}}{((m+1)\cdots(m+h))^2}\qquad(h\ge1).
\]

## 实端

有 \(|L_k(x)|\le e^x\) 对 \(x\ge0\) 成立。用
\(e^{-x}L_k(x)=\int_0^\infty e^{-t}t^k J_0(2\sqrt{xt})\,dt/k!\)
及 \(J_0\) 的圆周平均公式即可，积分恒等式可按生成函数验证。因此无穷投影和在紧区间上一致收敛。它在平方可积意义下等于原函数，因为与所有多项式正交的平方可积函数乘权重后，其 Laplace 变换在零点解析且全部导数为零。由连续性在 1 处也相等。由望远镜求和，
\[
 |\gamma-A_{m,N}|\le e(m!)^2\sum_{k>N}\frac{(k-m-1)!}{k!}
 =\frac{e\,m!}{m\binom Nm}.
\]
特别当 \(N=\lceil c m^2\rceil\) 时误差上界的对数为
\(-(2+\log c)m+O_c(\log m)\)。
