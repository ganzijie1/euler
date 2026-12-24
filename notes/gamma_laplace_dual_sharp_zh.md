# 对数多项式逼近的双侧指数尺度

沿用[移位对偶](gamma_laplace_dual_zh.md)中的 \(d_{N,m}\)。对充分大的 \(N\) 及所有 \(m\ge1\)，
\[
 e^{-C N\sqrt m}\le d_{N,m}\le e^{-c N\sqrt m}.
\]
下面证明新的下界。构造一个实函数 \(h\)，其 \(L^\infty\) 范数至多 \(e^{O(N\sqrt m)}\)，并使归一化 Mellin 变换 \(R(s)\) 在全部 \(j=0,\ldots,N\) 处至 \(m\) 阶与 \(\sin(2\pi s)/(2\pi)\) 一致。此时 \(R(0)=0,\ R'(0)=1\)，且 \(h\perp W\)。按范数缩放即得结论。

## 半圆盘上的有理插值

令 \(z=s+1,\ L=4(N+1)\sqrt{m+1}\)，取
\[
 B(z)=\prod_{j=1}^{N+1}\left(\frac{z-j}{z+j}\right)^{m+1},\qquad
 F(z)=(1+z)^2 L^{-z}\Gamma(z)\frac{\sin(2\pi z)}{2\pi}.
\]
在零点 Gamma 函数的极点可去。设 \(\mathcal C\) 为右半圆盘 \(|w|\le L\) 的正向边界。作插值
\[
 P(z)=\frac{1}{2\pi i}\int_{\mathcal C}
 F(w)\,\frac{1-B(z)/B(w)}{w-z}\,dw .
\]
对固定 \(w\)，商在 \(z=w\) 处可去，作为 \(z\) 的有理函数分母整除 \(\prod_{j=1}^{N+1}(z+j)^{m+1}\)，且在无穷远消失。故 \(P\) 也是同型真分式。由 Cauchy 公式，盘内 \(F-P\) 被 \(B\) 整除，因而各节点处的 Taylor 匹配成立。实对称性给出 \(P\) 系数为实数。

在边界上 \(|F(w)|\le e^{O(L)}\)。事实上当 \(u=\Re w\) 时，\(|\Gamma(1+w)|\le\Gamma(1+u)\)，而 \(\Gamma(1+u)L^{-u}\le1\) 对充分大的 \(L\) 可由对数凸性在两端检查。剩余的 \(\sin(2\pi w)/w\) 至多指数增长。直边上 \(|B(w)|=1\)。圆弧上
\[
 \log|1/B(w)|\le O\left((m+1)\sum_{j\le N+1}j/L\right)=O(L).
\]
在整个闭右半平面内，每个因子模至多 1，所以 \(|B'|\le2(m+1)\sum_{j\le N+1}1/j\)。沿 \(z,w\) 间线段估计差商，得到
\[
 \sup_{\Re z\ge0}|P(z)|\le e^{O(L)} .
\]

## 回到有界扰动

置 \(D(z)=P(z)/(1+z)^2\)。它的所有极点都是负整数。在右半平面有
\[
 D(z)=\int_0^\infty e^{-zu} f(u)\,du,
 \qquad \|f\|_\infty\le\frac1{2\pi}\int_{\mathbb R}|D(iv)|\,dv\le e^{O(L)} .
\]
第一式由部分分式逐项反演得到，\(f\) 是多项式乘负指数的有限和。第二式由把 \(f\) 在负半轴延拓为零后作 Fourier 反演得到。

取 \(h(t)=e^t f(\log(L/t))\) 对 \(0<t\le L\)，其余置零。则
\[
 \int_0^\infty h(t)e^{-t}t^{z-1}\,dt=L^z D(z).
\]
因此除以 \(\Gamma(z)\) 后得到指定的 Taylor 系数，且 \(\|h\|_\infty\le e^{O(L)}\)。

## 范围

这里匹配的是同一个周期函数的 Taylor 系数，所以适用于整数移位关系。它一般不满足全部 Beta 张量恒等式。若对任意 \(P\in W\) 的积分范数误差提出小于 \(e^{-\omega(N\sqrt m)}\) 的要求，本下界会排除它。这个下界没有排除积分中不同符号之间的进一步抵消。
