# 调和数相位与完全可加函数的最小距离

取 \(P=\operatorname{lcm}_{N\le j<6N} D_j\)，\(t\) 为整数，\(t_0\) 为模 \(P\) 的最小绝对值代表。定义
\[
 E_N(t)=\min_\alpha\max_{N\le i\le12N}
 \|t h_i+\alpha(i)\|_{\mathbb R/\mathbb Z},\qquad
 \alpha(i)=\sum_{p\mid i}v_p(i)\alpha_p,\quad\alpha_p\in\mathbb R/\mathbb Z.
\]
其中 \(v_p(i)\) 表示 \(p\) 的指数。记
\[
 U_N(t)=|t_0|/N^2+\|t_0\gamma\|_{\mathbb R/\mathbb Z}/\log N .
\]
存在绝对常数满足 \(E_N(t)\ll U_N(t)\)，且 \(E_N(t)\le c/N\) 时 \(U_N(t)\ll E_N(t)\)，其中 \(c>0\) 足够小。

## 上界

由[分母覆盖](gamma_tree_rotation_optimal_zh.md)，可将 \(t\) 换成 \(t_0\)。取 \(\theta\) 为 \(t_0\gamma\) 模 1 的最小绝对值代表。令
\(\alpha(i)=-(t_0+\theta/\log N)\log i\)。由 Binet 公式即得。

## 小相位提升

取最优相位的实代表 \(y_i\in[-E,E]\)，其中 \(E=E_N(t)\)。记
\(z_j=y_{2j}-y_j-y_{2j+2}+y_{j+1}\)，则 \(z_j\equiv t/D_j\bmod1\)。对[旋转构造](gamma_tree_rotation_zh.md)中每条局部整数关系 \(r\)，有 \(r z\in\mathbb Z\)，且绝对值至多 \(O(NE)<1\)。行空间结论给出 \(z_j=b/D_j\)，其中 \(b\equiv t\bmod P\) 是整数。望远镜求和
\[
 |b|\sum_{j=N}^{2N-1}\frac1{D_j}
 =|y_{2N}-y_N-y_{4N}+y_{2N}|\le4E
\]
给出 \(|b|\ll N^2 E\)，因此充分大时 \(b=t_0\)。取 \(2^a=M\in[N,2N)\)，组合 \((a+1)y_M-a y_{2M}\) 消去可加项，得到
\[
 \|t_0\gamma\|\ll E\log N+|t_0|N^{-2}\log N\ll E\log N.
\]

## 纯有限维判据

令 \(e_N=\min_{1\le t<P}E_N(t)\)。取 Dirichlet 逼近的分母上界 \(N/\sqrt{\log N}\)，得 \(e_N\ll1/(N\sqrt{\log N})\)，所以最小值落入上述范围。于是
\[
 N^2 e_N\asymp \min_{1\le b\le P/2}
 \left(b+\frac{N^2}{\log N}\|b\gamma\|\right).
\]
因此 \(\gamma\) 无理等价于 \(N^2 e_N\to\infty\)。左侧只涉及有限个有理系数的分段线性优化。

## 最小相位的渐近公式

当 \(0<U=U_N(t)=o(1/\log N)\) 时，令 \(\theta\) 为前述有符号小数部分。则
\[
 E_N(t)=\tfrac12\operatorname{osc}_{0\le s\le \log12}
 \left(\frac{\theta}{\log N}s+\frac{t_0}{12N^2}e^{-2s}\right)+o(U),
\]
其中振幅为最大值减最小值。

令 \(b_p\) 是 \(\alpha_p+t_0\log p\) 模 1 的最小代表。对 \(p=2,3\) 比较 \(N,pN\) 两点得 \(b_p=O(U)\)。取 \(p^a\in[N,pN)\) 得 \(\theta+a b_p=O(U)\)，因为左边为 \(o(1)\)，模 1 后无需进位。因此
\(b_p=-(\theta/\log N)\log p+O(U/\log N)\)。

用 \(i=2^u3^v\) 且 \(i\in[N,12N]\) 的坐标，固定基点 \(i_0=2^{\lfloor\log_2 N\rfloor+1}\)。对任意固定整数 \(r,l\)，若 \(i=i_0 2^r3^l\) 为整数且在区间内，写 \(s=\log(i/N)\)，则
\[
 y_i=\mathrm{const}-\frac{\theta}{\log N}s-\frac{t_0}{12N^2}e^{-2s}+o(U),
\]
常数对这些坐标相同。由 \(\log_2 3\) 无理，集合 \(r\log2+l\log3\)（\(r\in\mathbb Z,l\ge0\)）稠密。对任何固定网格精度，有限多个这种偏移足以让可用的 \(s\) 在全段稠密到指定精度，且与 \(i_0/N\in[1,2]\) 的选择无关。故由导数界 \(O(U)\) 和先取极限再缩小网格得下界。上界在前述对数斜率中另加 \(c/\log N\)，以 \(c=O(U)\) 使振幅居中即可。

特别地若 \(\gamma=p/q\) 既约，则最小相位最终由 \(t_0=\pm q\) 给出，\(N^2 e_N\to q(1-12^{-2})/24\)。因为前述比较式迫使极小者 \(t_0\) 有界，且为 \(q\) 的非零倍数。

## 有限尺度的乘积下界

记 \(J_N\) 为[两组输出的归一化成本](gamma_tree_rotation_optimal_zh.md)。则充分大时
\[
 N^2 e_N J_N\ge1.
\]
取最小相位，沿用 \(y_i,b_p,t_0,\theta\)。对每个素数 \(p\le12N\) 可取 \(a\ge0\) 使 \(p2^a\in[N,12N]\)，故
\[
 \|b_p\|\le E+|\theta|+O(|t_0|/N^2)+a|b_2|=O(E\log N).
\]
取最小绝对值代表后，\(\sum v_p(i)b_p=O(E\log^2 N)=o(1)\)。所以对所有坐标都有实数等式
\[
 y_i=\theta-t_0R_i+\sum v_p(i)b_p.
\]
令 \(l=t_0\gamma-\theta\in\mathbb Z\)。任意对数和为零、输出为整数的权重满足
\[
 \sum w_i y_i=t_0 B-l A .
\]
两组独立输出至少有一组右侧为非零整数，因此得到下界。若 \(\gamma\) 有理，前述两条极限说明乘积趋于 1。

## 有理线性规划

记 \(V_{ip}=v_p(i)\)，两整数参数对应的线性规划为
\[
 C_N(b,l)=\min_{x\in\mathbb R^{\pi(12N)}}\|bh-l{\bf1}+Vx\|_\infty .
\]
则充分大时
\[
 e_N=\min_{1\le b\le N,\ 0\le l\le b} C_N(b,l).
\]
每个线性规划的可行解降到模 1 都给出相位。反过来，极小相位的实提升给出 \(b=t_0,\ l=t_0\gamma-\theta,\ x_p=b_p-t_0\log p\)。由前文 \(|t_0|\ll N/\sqrt{\log N}\)，必要时整体变号后得到所述参数范围。对固定 \(b,l\) 还可写成
\[
 C_N(b,l)=\max_{V^T w=0,\ \|w\|_1\le1} w^T(bh-l{\bf1})
\]
由有限维线性规划对偶即得。两端系数全为有理数。

[线性规划核验](../check_gamma_rotation_dual.py)在 \(N=4,8,12,16,24,32\) 及 \((b,l)=(7,4),(26,15)\) 这 12 组中，先数值定位活跃约束，再用有理数验证原问题可行性、对偶可行性和两个目标值相等。核验的是各固定参数的线性规划。
