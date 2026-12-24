# 离散对数矩的素数方向

沿用[阶梯核](gamma_cm_dickmanbesseldiscrete_zh.md)的 \(J_N,P,L\)。令
\[
 Y_N=J_N/(PL)-(P+L)/2 .
\]
对任一固定素数 r，以 \(\delta_r\log n=v_r(n)\) 作用于有限表达式，固定所有有理系数和求和上界。下面证明
\[
 Y_N\to\gamma,\qquad \delta_rY_N\longrightarrow-\frac1{r-1}.
\]
形式求导只需要把素数对数当作符号。采用 Schanuel 结论后，它也在这些对数的有理函数域上定义了导子。

## 固定截断点的计算

设 \(F_b(X)=\sum_{j\le bX}\log(b/j)/j\)。当 \(X\ge1\)，由和与积分比较得
\[
 F_b(X)=-\tfrac12\log^2 X+\tfrac12\log^2 b+\gamma\log b+C+
 O_b((1+\log X)/X),
\]
常数 C 与 b 无关。写 \(\Delta F=F_{pl}-F_p-F_l+F_1\)，故 \(\Delta F(X)\to PL\)，并在所有正 X 上有界。

求导后来自分母 j 的对数变化项为
\[
 -\sum_{h\ge1}r^{-h}\left(\Delta F(N/r^h)-h\log r\,D(r^h/N)\right)\ \longrightarrow\ -PL/(r-1).
\]
这里使用 \(v_r(j)=\sum_{h\ge1}\mathbf1_{r^h\mid j}\)，并在 \(j=r^h k\) 时保留 \(\log(b/j)=\log(b/k)-h\log r\) 的两项。D 在正轴有界且趋向零点时为 \(O(t)\)，固定 r 后可用支配收敛。来自 \(\log^2 N\) 的项为 \(-v_r(N)\log N\,D(1/N)=o(1)\)。来自 b 的变化项仅在 \(r=p,l\) 存在。当 \(r=p\) 时为
\[
 F_{pl}(N)-F_p(N)\to L(\gamma+P+L/2).
\]
这恰为 \(PL(\gamma+(P+L)/2)\) 在固定 \(\gamma\) 时对 P 的偏导。\(r=l\) 同理。代入商法则得结论。

## Euler 乘积的独立核对

取 \(\lambda\) 在 0 附近，令
\[
 Z_\lambda(s)=\sum_{n\ge1}n^{-1-s} e^{-s\lambda v_r(n)}
 =\zeta(1+s)\frac{1-r^{-1-s}}{1-r^{-1-s}e^{-s\lambda}} .
\]
先在正实 s 上按 r 次幂求和，再在 0 展开，得
\[
 Z_\lambda(s)=s^{-1}+\gamma-\lambda/(r-1)+O(s).
\]
故同一变化率也来自 Euler 因子。这个变化发生于一族求和公式。要推出无理性仍需证明它保留极限的有理数等式。
