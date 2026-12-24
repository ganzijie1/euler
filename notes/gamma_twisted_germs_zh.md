# 保留欧拉一次项的 Gamma 乘积所需的独立系数

设 \(K=\overline{\mathbb Q}\)，取有限多个 \(g_i\in zK[[z]],\ c_i\in K[[z]]\)。按常数为 1 的形式幂级数定义
\[
 F(z)=\prod_i\Gamma(1+g_i(z))^{c_i(z)},\qquad F(0)=1.
\]
假设 \(\pi,\zeta(3),\zeta(5),\ldots\) 代数独立。若
\(\sum c_i g_i\ne0\)，则 F 的前 N 个系数在 K 上生成的域的超越次数至少为 \(\kappa N-O(1)\)，其中 \(\kappa>0\) 只与给定数据有关。

## 证明

令 \(h_\nu\) 遍历互异的非零 \(g_i^2\)，合并
\(b_\nu=\sum_{g_i^2=h_\nu}c_i g_i\)，删去为零者。设余下 d 组，\(d\ge1\)。对 \(j\ge1\) 置
\[
 L_j=\sum_{\nu=1}^d b_\nu h_\nu^j .
\]
记 \(r=\min_\nu\operatorname{ord}h_\nu\)。存在固定常数 C，使对每个 j 都有
\[
 rj\le\min_{0\le k<d}\operatorname{ord} L_{j+k}\le rj+C.
\]
事实上固定矩阵 \((h_\nu^k)_{0\le k<d,\nu}\) 在 Laurent 级数域上可逆。其逆矩阵作用于上面连续 d 项得到 \((b_\nu h_\nu^j)_\nu\)。取阶数为 r 的 \(h_\nu\) 即得上界。

取固定整数 \(B>C/r\)，依次对 \(j=1,1+B,1+2B,\ldots\) 选择达到上述最小值的一项，直到 \(rj+C>N\) 停止。选中的项阶数互异，故模 \(z^{N+1}\) 线性独立。另一方面
\[
 \log F=-\gamma\sum_i c_i g_i+
 \sum_{j\ge1}\frac{\zeta(2j)}{2j}\sum_i c_i g_i^{2j}
 -\sum_{j\ge1}\frac{\zeta(2j+1)}{2j+1} L_j.
\]
前 N 项作为奇 ζ 值的线性组合，系数矩阵的秩至少为 \(N/(rB)-O(1)\)。添入 \(\pi,\gamma\) 后，常数项和偶 ζ 项都在底域中。在 \(K(\pi)\) 上，这些线性组合的超越次数为该矩阵的秩，再添入 \(\gamma\) 至多损失 1。对数与原级数的有限阶系数生成相同的域，结论成立。

实际证明只需有一个非零 \(b_\nu\)。若全部为零，反射公式将每组约为
\[
 \left(\frac{\pi g_i}{\sin(\pi g_i)}\right)^{\sum_{g_j=g_i} c_j}.
\]
因而全部系数均属于 \(K(\pi)\)。由此得到一个二分结论。只要没有逐对抵消，超越次数至少线性增长。全部抵消时则连 \(\gamma\) 项一起消去。
