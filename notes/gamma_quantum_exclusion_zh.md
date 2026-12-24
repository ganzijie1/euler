# 有限区间表示 1 的双向界

沿用[变阶序列](gamma_quantum_stair_zh.md)，设 \(m(N,K)\) 是整数解 \(\sum B_jv_j=1\) 的最小代价 \(\max_j\|v_j\|_\infty/j^5\)。定义
\[
 R(N,K)=\sup_{0<t\le1/2}
 \frac{t}{\sum_{j=N}^K j^5\sum_{i=1}^3\|tB_{j,i}\|_{\mathbb Z}} .
\]
分母恒正，因为每个 \(B_j\) 都是本原行。则
\[
 R(N,K)\le m(N,K)\le452+10R(N,K).
\]
第一式直接对整数解乘 t 后取整数距离。分母是分段线性函数，因此只须检查有限多个有理断点及原点的右极限。

## 将上界化成三维格问题

令 \(\Lambda=\sum_{j=N}^K H_j\mathbb Z^3\)，令 \(Z=\sum_{j=N}^K j^5H_j[-1,1]^3\) 为 Minkowski 和，\(\nu\) 为以 Z 作单位球的范数。设 \(e=(0,1,0)\)，\(\Pi=\ker e\)。在 \(\Lambda\) 里选 \(ey_0=1\)，则所有第二坐标为 1 的点组成 \(y_0+\Lambda_0\)，其中 \(\Lambda_0=\Lambda\cap\Pi\) 秩为 2。

在 Z 中选三个向量使行列式绝对值最大，以它们为正交单位基定义长度 \(|\cdot|\)。则
\[
 |x|/\sqrt3\le\nu(x)\le\sqrt3|x|.
\]
左边由换列及最大性得出，右边来自三个基向量及其相反数的凸包。对线性泛函 f 有 \(h_Z(f)=\sup_Z|f|\le\sqrt3|f|\)，这里泛函长度按对偶内积取。

对任意 f 满足 \(f(\Lambda_0)\subset\mathbb Z\)，置 \(t=f(y_0)\)。因 \(f-te\) 在 \(\Lambda\) 上取整数值，
\[
 \|f(y_0)\|_{\mathbb Z}
 \le R(N,K)h_Z(f).
\]
事实上对每个 \(H_j\) 的列，f 的值模整数就是 t 乘以相应的 B 分量。把 t 换成居中代表再用绝对值即得。

## 二维舍入

取 \(f=e/(2)\)，得到 \(1/|e|\le\sqrt3 R\)。这控制 y 的垂直分量。取 \(\Lambda_0\) 的二维 Gauss 约化基 \(b_1,b_2\)，夹角正弦至少为 \(\sqrt3/2\)。其对偶基 \(f_i\) 零延拓至法向，满足
\[
 |b_i||f_i|\le2/\sqrt3 .
\]
把 \(f_i(y_0)\) 分别舍入到最近整数，再从 \(y_0\) 减去对应的格向量。得到 y 满足
\[
 \nu(y)\le\sqrt3\left(\sqrt3 R+
 \sum_i |b_i|\sqrt3 R |f_i|\right)<10R .
\]
故有代价至多 \(10R\) 的实系数解给出 y。又 y 属于 \(\Lambda\)，有一组整数特解。[逐阶取整](gamma_quantum_stair_zh.md)使代价增加不超过 451，得证。

## 有限无解证书

[有理数检验](verify_gamma_quantum_exclusion.py)先用平面格的对偶基搜索 t，然后只以整数余数核对
\[
 t>1000\sum_{j=N}^K j^5\sum_i\|t B_{j,i}\|_{\mathbb Z}.
\]
三组 \((16,100),(20,260),(24,450)\) 均通过，故对应区间内不存在满足原来系数上限的表示。这个结论只适用于有限末端。
