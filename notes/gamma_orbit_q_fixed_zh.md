# 固定整数参数的线性无关近似

令 \(G(x)=\prod_{\nu\ge1}(1+x/2^\nu)\)。对正整数 \(N\) 置
\[
 A_N=\int_0^\infty e^{-t}\left((1+t/N)^N G(t/N^2)-1\right)\frac{dt}{t}.
\]
下文取 \(N=3^k\) 及 \(2N^2\) 消去全部对数项。

## 所有不同的奇整数

对所有正奇整数 \(N\)，\(1,A_N\) 整体在有理数上线性无关。事实上由乘积展开，与 \(G\) 的常数项相乘的部分给出有理数
\[
 B_N=\sum_{j=1}^N\binom Nj(j-1)!/N^j.
\]
余下是 \(\sum_{j=0}^N\binom Nj N^{-j}(\theta)_j S_2(1/N^2)\)，其中 \(\theta=z\,d/dz\)，\((\theta)_j=\theta(\theta+1)\cdots(\theta+j-1)\)，先求导后代入。最高次系数是 \(N^{-N}\)。不同奇数给出的 \(1/N^2\) 之比不为 2 的整数幂，[带权级数的线性无关性](gamma_orbit_integer_q_log_zh.md)即给出结论。

## 极限

有
\[
 A_N=B_N+O(N^{-3/2}),\qquad
 B_N=\tfrac12(\gamma+\log(2N))+\frac{\sqrt{\pi/2}}{3\sqrt N}+O(N^{-1}).
\]
第一式由 \(1\le G(x)\le e^x\) 对 \(x\ge0\) 及
\[
 f_N(t)=e^{-t}(1+t/N)^N\le
 \begin{cases}
 e^{-t^2/(4N)},&0\le t\le N,\\
 e^{-(1-\log2)t},&t\ge N
 \end{cases}
\]
得出，因为差至多 \(N^{-2}\int f_N(t)e^{t/N^2}dt\)，只需对大 \(N\) 使用此式。第二式先算
\[
 \int_0^\infty(e^{-t^2/(2N)}-e^{-t})\,dt/t
 =\lim_{s\to0^+}\left(\frac{(2N)^{s/2}}2\Gamma(s/2)-\Gamma(s)\right)
 =\frac{\gamma+\log(2N)}2 .
\]
再令 \(t=y\sqrt N\)。在 \(0\le y\le N^{1/12}\)，
\[
 f_N(y\sqrt N)=e^{-y^2/2}
 \left(1+\frac{y^3}{3\sqrt N}+O((y^4+y^6)/N)\right).
\]
余段由上述指数界控制，积分三次项给出所列系数。

## 消去对数项

取 \(N=3^k\)，\(M=2N^2\)。虽然 \(M\) 偶，参数 \(1/M^2\) 所在的 2 幂轨道与奇数 \(N^2\) 相同。限制 \(k\) 遍历正奇数，即可使所有 \(N,M\) 的奇部互不相同。因此
\[
 X_k=4A_N-2A_M,\qquad
 X_k-\gamma=\frac{4\sqrt{\pi/2}}{3\sqrt N}+O(N^{-1}).
\]
所有这些 \(X_k\) 连同 1 在有理数上线性无关。这个结论没有使用关于 \(\gamma\) 的假设。若 \(\gamma\) 有理，则相应误差和 1 也线性无关。此处仍缺乏对极限的算术控制。
