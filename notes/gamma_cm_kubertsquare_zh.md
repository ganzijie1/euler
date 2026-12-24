# 保留一次项的平方节点逼近

令 \(n\ge2,\ m=n-1,\ x_j=(1+j^2)/n^2\ (0\le j\le m)\)。取 Lagrange 基多项式 \(\ell_j\) 及 \(c_j=\ell_j'(0)\)，定义
\[
 Y_n=-\sum_j c_j\log\Gamma(1+x_j).
\]
无条件有
\[
 \sum |c_j|\asymp n^2,\qquad
 0<\gamma-Y_n=\exp[-(\pi/2+\log 2)n+O(\log n)] .
\]

## 系数的最优量级

对次数不超过 \(m\) 的任意多项式 \(P\)，有 \(\sum c_jP(x_j)=P'(0)\)。在 \([0,1]\) 上用 \(P(x)=T_m(2x-1)\)，由 \(T_m(\cos t)=\cos(mt)\) 知 \(|P'(0)|=2m^2\)，所以任何满足该条件的节点与系数在此区间上都需 \(\sum|c_j|\ge2m^2\)。

记 \(S=\sum 1/x_j=O(n^2)\)，则 \(c_j=-\ell_j(0)(S-1/x_j)\)。直接分解平方差给出
\[
 \ell_0(0)=\prod_{i=1}^m(1+1/i^2)=O(1),\quad
 \ell_j(0)=\ell_0(0)\frac{2(-1)^j(m!)^2}{(1+j^2)(m-j)!(m+j)!}\quad(j>0).
\]
于是 \(\sum|\ell_j(0)|=O(1)\)，给出所求上界。

## 误差积分

令 \(A(s)=\prod_j x_j/(s+x_j)\)。函数 \(1/(s+x)\) 减去它的插值多项式恰为 \(\prod_j(x_j-x)/(s+x_j)\) 再除以 \(s+x\)，可乘回分母检查节点和 \(-s\) 处的值。因此
\[
 \frac1k-\sum_j c_j\log(1+x_j/k)=\int_k^\infty A(s)(S+1/s)\,\frac{ds}s .
\]
这里使用 \(\log(1+x/k)=\int_k^\infty(1/s-1/(s+x))ds\)。用 Gamma 乘积求和得
\[
 \gamma-Y_n=\sum_{k\ge1}\int_k^\infty A(s)(S+1/s)\,\frac{ds}s .
\]
在 \([1,1+1/n]\) 上 \(A(s)\ge e^{-1}A(1)\)。在 \(s\ge1\) 上 \(A(s)\le A(1)(2/(1+s))^n\)，且重数为 \(\lfloor s\rfloor\le s\)，故误差为 \(\asymp n A(1)\)。由阶乘估计与光滑函数的 Riemann 和，
\[
 \log A(1)=n\int_0^1\log\frac{t^2}{1+t^2}\,dt+O(\log n)
 =-(\pi/2+\log2)n+O(\log n).
\]

## 算术障碍

采用[权重导子的假设](gamma_cm_kubertslope_zh.md)，因 \(\sum c_j=0,\ \sum c_j x_j=1\)，得到 \(DY_n=1\)。若 \(\gamma\) 有理，则误差的导数为 \(-1\)，而上式每个 \(k\) 的积分按对数表示求导都为零。这一现象与系数总量达到最优量级相容。这里的系数为有理数，绝对值和没有计入公分母。
