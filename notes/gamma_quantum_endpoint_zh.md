# 临界参数与末端的次主项

令 \(h(j)\) 是满足
\[
 (j+h)!\le(j!)^2\exp(-\sqrt{2j})
\]
的最大非负整数。仅考虑充分大 j。相邻阶 h 的增量仍为 0 或 1，因为指数因子比值趋于 1。用[变阶整数判据](gamma_quantum_stair_zh.md)中的同一递推和系数界，定义 \(K(N)\) 为表示 1 所需的最小末端，不能表示时为无穷。记 \(L=\log N\)。若 \(\gamma\) 无理，则
\[
 \liminf_{N\to\infty}
 \frac{K(N)-N^2 L^2/2}{N^2 L}
 \le \frac78\log4-1 .
\]
若 \(\gamma\) 有理，则 \(K(N)\) 最终为无穷。这个上界的逆否命题也给出一个纯整数形式的有理性判据。

## 在临界参数下仍有衰减

由 Stirling 公式，
\[
 j-h(j)=(\log4+o(1))\frac j{\log j}.
\]
事实上 \(\log((2j)!/(j!)^2)=j\log4+O(\log j)\)，而从 \(2j\) 降低到 \(j+h\) 每次减少 \(\log j+O(1)\)。所以对 \(s=j^2/(j+h)\)，
\[
 2\sqrt s=\sqrt{2j}\left(1+\frac{\log4+o(1)}{4\log j}\right).
\]
同时 \(\log(M_j/A_j)=\sqrt{2j}+O(\log j)\)，此处 \(A_j=(j+h)!/h!\) 是尺度。于是
\[
 \log(YZ)=-\frac{(\log4+o(1))\sqrt{2j}}{4\log j},
 \quad
 \log(Y/M)=-\Phi(j)+O(\log j),\qquad
 \Phi(j)=\sqrt{2j}+2\sqrt s.
\]
第一项保证任意固定多项式加权后的误差可求和。因此有理时仍不能从充分大的起点表示 1。

## 终点的选择

给定常数 \(c>\frac78\log4-1\)，令 \(K_N=\lceil N^2(L^2/2+cL)\rceil\)。则
\[
 \Phi(K_N)=2NL+(2c+\tfrac14\log4+o(1))N.
\]
又 \(\log M_N=NL+(\log4-1+o(1))N\)，因此 \(\Phi(K_N)>2\log M_N+\epsilon N\) 对某个固定 \(\epsilon>0\) 成立。

若这些区间最终全无解，用[双向估计](gamma_quantum_exclusion_zh.md)恢复[两个相邻起点的有理数](gamma_quantum_switch_zh.md)。转移分子及分母的界不变，首端 \(|a|\le e^{O(\sqrt N)}\)，末端估计改善为
\[
 |c'-a\gamma|\le\exp(-\Phi(K_N)+O(\log K_N)),
\]
其中 \(c'\) 是三元组的第三坐标。这里将 \(H_{K_N}^{-1}\) 限制到 \((1,g,\gamma)\) 的核中，正好使用 \(Y/M\) 的新估计。比较相邻起点时调和数差的分母只有 \(O(N^2)\)，所以分数 \(c'/a\) 最终不变。又 \(|a|\ge1/M_N\)，这些分数趋于 \(\gamma\)，故 \(\gamma\) 有理。逆否即得结论。

参数选择可以完全用有理数实现。将 \(\exp(\sqrt{2j})\) 换成 \((1+1/j)^{\lfloor\sqrt{2j^3}\rfloor}\)，其对数仅改变 \(O(j^{-1/2})\)，相邻项比值仍趋于 1，全部估计保持。

[程序](verify_gamma_quantum_path.py)的临界选项用二进制权。令 \(m\) 为 j 的二进制位数，取
\[
 l_m=2\sum_{k=0}^{m-1}\frac{3^{-2k-1}}{2k+1},\quad
 W_j=2^{\max(0,\lfloor\sqrt{2j}/l_m\rfloor-6)} .
\]
因为 \(\log2-l_m=O(9^{-m})\)，故 \(\log W_j=\sqrt{2j}+O(1)\)。相邻权重的比值最终介于 \(1/2\) 和 2 之间。程序对每阶单独检查最大阶数条件。运行参数为
\(\texttt{--critical 20,1000 24,1600 28,3000 32,4600 40,8000}\)。
五组均在整数上核对总和为 1，系数绝对值均小于 \(3.2j^5\)。这些是有限区间的计算。
