# 指定有理输出时绝对积分与真实距离的比较

对偶数 \(N\) 取 \(J_N=\operatorname{lcm}(1,\ldots,N-1)\)，\(h_i=H_i-1/(2i)\)。存在绝对常数 \(c_0,c_1,c_2,C>0\) 使下述结论成立。设 \(d\) 为不超过 \(c_0\sqrt N\) 的最大偶数，令 \(y\in J_N^{-1}\mathbb Z,\ |y|\le2\)。记 \(F_N(y)\) 为以下整数权重的最小绝对积分
\[
 \int_0^\infty\left|\sum_i w_i\frac{t^2}{i^2+t^2}\right|
 \frac{2\,dt}{t(e^{2\pi t}-1)} .
\]
权重支撑在 \([c_1N,N]\)，\(\sum|w_i|\le e^{CN}\)，满足
\[
 \sum w_i=1,\quad\sum w_i\log i=0,\quad
 \sum w_i i^{-j}=0\ (1\le j\le d),\qquad \sum w_i h_i=y .
\]
则对于充分大的 \(N\) 一致有
\[
 |\gamma-y|\le F_N(y)\le
 (1+e^{-c_2\sqrt N})|\gamma-y|
 +e^{-c_2\sqrt N\log N}.
\]

## 证明

下界由 Binet 公式。上界先取[质量一的二次区间解](gamma_bt_binetjetsquare_zh.md)，固定 \(\epsilon=1/8,\ \beta=2\)，选 \(c_0\) 使该解的最大下标不超过 \(N/2\)。该构造在取绝对值后也给出
\(\|K_0\|_*\le e^{-c\sqrt N\log N}\)。这由比例块取整的一致范数估计及单素数扰动的绝对值上界直接得到。若其调和值为 \(y_0\)，则 \(y_0\in J_N^{-1}\mathbb Z\)，因为 \(i\le N/2\) 时 \(2i\le N\)，对可能的边界可进一步把支撑上限取为 \(N/3\)。

对 \(y-y_0\) 应用[相位控制的有理修正](gamma_bt_binetrepairphase_zh.md)，取 \(\delta=0\)。用三角不等式和 \(|\gamma-y_0|\le\|K_0\|_*\) 即可。重叠支撑上的权重直接相加。

## 剩余问题

固定任何 \(|y|\le2\) 的有理数，充分大 \(N\) 时它都属于该网格，故
\[
 \lim_{N\to\infty}F_N(y)=|\gamma-y|.
\]
若 \(\gamma=y\)，相应的最小绝对积分至多为 \(e^{-c_2\sqrt N\log N}\)。因此一个足够的无理性判据是，对每个固定有理 \(y\in(0,1)\)，沿某个无穷子列证明
\[
 F_N(y)>e^{-c_2\sqrt N\log N}.
\]
此处的 \(c_2\) 须取上述上界中同一个或更小的正数。一个统一更强的充分条件是对每个固定有理输出得到 \(F_N(y)\ge e^{-O_y(\sqrt N)}\)。仅把有理输出条件写成同余条件，尚未给出这个下界。
