# 矩阵指数单个条目对欧拉常数指数的几何逼近

采用[二项式基](gamma_ein_horizontal_newton_zh.md)的矩阵 \(B_n\)。则对每个固定 \(R>0\)，在 \(|z|\le R\) 一致有
\[
 (e^{zB_n})_{00}=e^{\gamma z}\frac{\Gamma(n+1)}{\Gamma(n+1-z)}
   +O_R(n^{C_R}4^{-n}).
\]
尤其 \((e^{B_n})_{00}/n\) 以几何速度趋于 \(e^\gamma\)。有限维矩阵相似于有理矩阵，其中的相似变换是对角的，故该条目保持不变。

## 无限 Newton 展开

令 \(g_z(t)=e^{\gamma z}\Gamma(t+1)/\Gamma(t+1-z)\)。由微分
\[
 \partial_z g_z(t)=(\psi(t+1)+\gamma)g_z(t)-\partial_t g_z(t).
\]
在节点 \(t=n,\ldots,2n-1\) 上第一项系数等于 \(H_t\)。有
\[
 g_z(t)=\sum_{k\ge0}a_k(z)\binom{t-n}k,\qquad
 a_k(z)=g_z(n)\frac{z^{\underline k}}{(n+1-z)_k}.
\]
当 \(\Re z<0\) 时，把 \(g_z(t)\) 写成
\(e^{\gamma z}\int_0^1 y^t(1-y)^{-1-z}dy/\Gamma(-z)\)，展开 \(y^{t-n}\) 即得。对于所需节点及其小邻域，二项式展开在积分下绝对可积。再用解析延拓即可。具体地，对 \(n>2R+4\)，由乘积估计
\[
 |a_k(z)|\le C_R n^R (1+k)^{C_R}\binom{n+k}k^{-1}.
\]
在节点附近 \(\binom{t-n}k\) 对固定 n 随 k 至多有固定次幂增长（可用相邻项比估计），故充分大 n 时可逐项求导。

## 截断余项

在未加权基下写矩阵为 M，\(v(z)=(a_0,\ldots,a_{n-1})^\top\)。高阶二项式在全部节点取零，但其导数有贡献。故
\[
 v'=Mv+r,\qquad
 r_i=-\sum_{k\ge n}(-1)^{k-i-1}a_k(z)/(k-i),\qquad v(0)=e_0.
\]
由相邻比 \(k/(n+k)\) 可得，对固定整数 d 且充分大的 n，
\[
 \sum_{k\ge n}(1+k)^d/\binom{n+k}k\ll_d n^d/\binom{2n}n.
\]
例如取 \(D=d+2\)，对 \(j>n\) 用 \(j/(n+j)\le((j-1)/j)^D\)，这由 \(n\ge j((1-1/j)^{-D}-1)\) 在大 n 时一致成立。故 \(\|r\|_\infty\le n^{O_R(1)}4^{-n}\)。M 的上三角绝对行和至多 \(H_n\)，下三角由几何级数控制，对角为 \(H_{n+i}\)，所以 \(\|M\|_\infty=O(\log n)\)。沿线段积分常数变易公式即得结论。

此式给出复数逼近。要排除有理数 c，尚需对 \((e^{B_n})_{00}-ne^c\) 给出足以超过上述误差的下界。
