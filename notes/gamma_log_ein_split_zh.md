# 截断 Ein 余项的符号障碍

取[整数取值格](gamma_log_ein_grid_zh.md)的权重，令 \(H=\sum |w_n|,\ W(t)=\sum w_ne^{-nt}\)，\(T\) 为 \(W\) 在零点的 \(L\) 阶 Taylor 多项式。则
\[
 \sum w_n E(n)-\gamma=
 \int_0^1(W-T)\frac{dt}{t}+\int_1^\infty W\frac{dt}{t}.
\]
因为 \(\int_0^1(1-e^{-nt})dt/t=\gamma+\log n+\int_1^\infty e^{-nt}dt/t\)。记 \(\mathcal E\) 为右侧在积分号内分别取绝对值所得的和。存在绝对常数 \(C\)，使
\[
 \mathcal E\ge e^{-CL}H^{-C}.
\]
故指数高度的整数权重要给出格间距内的误差，必有符号抵消。

## 证明

\(T(0)=1\)。令 \(I=[1/2,3/4]\)。把 \(I\) 等分为 \(L+1\) 段，在每段中间一半选一点使 \(|W-T|\le 8(L+1)\mathcal E\)，必要时可将常数放大到 16。插值到零点，节点间距至少 \(1/(8(L+1))\)，Lagrange 系数绝对值和至多
\((8(L+1))^L 2^L/L!=e^{O(L)}\)。因此
\[
 e^{-O(L)}\le \sup_I|W|+16(L+1)\mathcal E.
\]

取 \(J=[1,5/4]\)。同法在 \(J\) 上取 \(m\) 个节点，各点 \(|W|\le 16m\mathcal E\)。插值到 \(x\in I\)，插值多项式绝对值至多 \(C_0^m\mathcal E\)。余项可直接用半平面有界性估计。在以 \(5/4\) 为圆心、半径 \(6/5\) 的圆上有 \(|W|\le H\)，且到所有节点的距离至少 \(19/20\)，到 \(x\) 的距离至少 \(9/20\)。Cauchy 插值余项公式给出
\[
 \sup_I |W|\le C_0^m\mathcal E+3H(15/19)^m .
\]
取 \(m=\lceil C_1(L+\log H)\rceil\) 使最后一项小于第一式左侧的一半即可。
## 任意阶积分后的一致界

置 \(F=W-\mathbf1_{(0,1)}T\)，对任意正整数 \(h\) 定义
\[
 F_h(t)=h\int_0^1(1-u)^{h-1}F(ut)\,du .
\]
这相当于从零开始连续积分 \(h\) 次，再乘 \(h!/t^h\)。由 Fubini 定理，\(\int F_h(t)dt/t=\int F(t)dt/t\)。一致地有
\[
 \int_0^\infty |F_h(t)|\,dt/t\ge e^{-C(L+\log H)} .
\]

记 \(T=\sum a_j t^j\)，则 \(a_0=1\)。对 \(s=i\xi,\ \xi>0\)，取 Mellin 变换
\[
 \widehat F(s)=\int F(t)t^{s-1}dt
 =\Gamma(s)\sum w_n n^{-s}-\sum_{j=0}^L\frac{a_j}{s+j}.
\]
上式先在右半平面成立，再取边界值。对 \(F_h\) 的变换再乘 \(\prod_{k=1}^h k/(k-s)\)，其模不小于
\(\sqrt{\pi\xi/\sinh(\pi\xi)}\)，由双曲正弦的无穷乘积得出。

令 \(Q(s)=\prod_{j=0}^L(s+j)\sum_{j=0}^L a_j/(s+j)\)。它次数至多 \(L\)，且 \(Q(0)=L!\)。取 \(R=A(L+\log H)\)，在 \(i[R,2R]\) 上取 \(L+1\) 个等距点。插值至零点的系数绝对值和至多 \((4e)^L\)，因而某点满足
\[
 \left|\sum_{j=0}^L a_j/(s+j)\right|\ge\frac{L!}{(4e)^L(3R)^{L+1}} .
\]
由 Stirling 公式和 \(L\log(1+(\log H)/L)\le\log H\)，此下界不小于 \(\exp(-C_0(1+\log A)(L+\log H))\)。取充分大的绝对常数 \(A\)，\(|\Gamma(i\xi)|H\) 不到此数的一半。再乘上述乘积下界即得一致结论。故任意次这种积分都无法单凭全区间保号，给出指数高度下格间距以内的误差。
