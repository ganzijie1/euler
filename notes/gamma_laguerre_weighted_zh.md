# 三个整数系数与实数端的临界指数

沿用[平移系统](gamma_laguerre_shift_zh.md)，去掉 \(Y_c\) 的第一项，得到三维列 \(X_c\)。仍取 \(F=N!\)，有理数 \(c\) 的分子分母绝对值至多 \(F^{o(1)}\)。

**推导。** 固定 \(0\le h<1/2\)。对非零整数行 \(x\)，若 \(\|x\|_\infty\le F^{h+o(1)}\)，则
\[
 |x X_c|\ge F^{1-2h-o(1)}.
\]
同一高度尺度下这个下界可达，因为三个坐标的大小至多 \(F^{1+o(1)}\)，用三维整数盒按实数值排序，取相邻两项之差即可。

## 分配不同的次数

固定 \(h<\lambda<1/2\)，取 \(0<\alpha<1-2\lambda\) 充分接近 \(1-2\lambda\)，使 \(3\lambda+\alpha>1\)。沿用前文任意固定 \(r\ge2\) 的证明，要求 \(r\lambda/(r+1)>h\)，令
\[
 k=\lfloor\lambda N\rfloor,\quad a=\lfloor\alpha N\rfloor,\quad W=3k+a,\qquad
 L=\left\lfloor\frac{rW+N}{r+1}-\delta N\right\rfloor,\quad l=L-N.
\]
其中 \(\delta>0\) 充分小。常数列 \(A\) 次数至多 \(a\)，其余三列次数至多 \(k\)。此时 \(l>0,\ l<k,\ 2l>W-N+5\)，未知数为 \(r(W+4)\)，约束至多为 \((r+1)L-N\)。

[最高参数项](gamma_laguerre_shift_zh.md)中的根数从 \(k<n<N\) 改为 \(a<n<N\)。即使 \(a<k\)，当移位指标 \(i>n\) 时下降阶乘为零，有理式仍然有效。若最高行第四分量为零，因 \(N-a-1>2k+1\) 仍能排除。若第四分量被 \(z^l\) 整除且最高行本身消失到 \(L\) 阶，则根数 \(N-a-1+l>3k+2-l\)，仍有矛盾。令实际参数次数为 \(u-1\)，前文的 \(2u\) 个平移列仍然独立。

在行递推中常数列只与自身的导数相关，故同一行的次数上限分别为 \(a+j\) 和 \(k+j\)。实际参数次数下的满阶子式有次数上界 \(uW+O_r(1)\)，下界为 \((u+1)L-N\)。若 \(u<r\)，后者与前者之差是
\[
 \frac{r-u}{r+1}(W-N)-(u+1)\delta N+O_r(1)>0
\]
对充分小的 \(\delta\) 及充分大 \(N\) 成立，矛盾。于是 \(u=r\)。秩若小于 \(4r\)，次数上界降为 \(rW-\min(a,k)+O_r(1)\)，取 \((r+1)\delta<\min(\lambda,\alpha)\) 即矛盾。专门化到 \((-1,c)\) 后，取至 \((r+1)\delta N+O_r(1)\) 阶足以张成四维。清分母后的高度分别至多为
\[
 F^{\alpha+2(r+1)\delta+o(1)},\qquad F^{\lambda+2(r+1)\delta+o(1)} .
\]

## 展开行列式

若 \(b_0+xX_c=0\)，清分母所需的因子至多为 \(F^{o(1)}\)。与三条投影行配成行列式，仍有绝对值下界 \(F^{L/N-o(1)}\)。沿关系行展开得
\[
 F^{(r(3\lambda+\alpha)+1)/(r+1)-\delta-o(1)}
 \le |b_0|F^{3\lambda+6(r+1)\delta+o(1)}
 +F^{h+\alpha+2\lambda+6(r+1)\delta+o(1)} .
\]
第二项与左侧的指数差在 \(\delta\downarrow0,\alpha\uparrow1-2\lambda\) 时趋于 \(h-r\lambda/(r+1)<0\)。故 \(|b_0|\) 的下极限指数至少为 \(1-2\lambda-\lambda/(r+1)\)。先对固定的 \(\lambda\) 令 \(r\to\infty\)，再令 \(\lambda\downarrow h\) 即得结论。

## 应用于欧拉常数

对[多截断组合](gamma_laguerre_linear_zh.md)的 \(R,S,H\) 令 \(S\ne0,\ H\le F^{h+o(1)}\)，截断与幂次范围同前文。若 \(\gamma\) 有理，取 \(c=-H_N-\gamma\)，则
\[
 |R-S\gamma|\ge F^{-2h-o(1)}.
\]
事实上 \(F(R-S\gamma)\) 清掉 \(F^{o(1)}\) 的公分母后就是 \(X_c\) 乘一个高度至多 \(F^{h+o(1)}\) 的非零整数行。最后一个坐标的系数非零来自 \(S\ne0\)。

特别对单个 \(m=o(N)\)，若能沿无穷多项达到
\(|\gamma-A_{m,N}|\le (N!)^{-\epsilon}\)
且 \(\epsilon>0\) 固定，就能推出无理性。目前的实误差上界在 \(N\asymp m^2\) 只给出 \(\exp(-c\sqrt N)\) 量级，即使把 \(c\) 提高为任意固定常数也不够。

