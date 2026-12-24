# 同时消去二项式和调和数后的参数变换

取 \(m\ge n\)，记 \(Z(n,m)=(Q(n,m),P(n,m))\)，其中
\[
 Z(n,m)=\sum_{j=0}^n j!\binom nj^2\binom mj
 (1,2H_{n-j}+H_{m-j}-2H_j).
\]
固定 \(x\ge n,\ 0\le d\le n\)。令
\[
 S_{x,d}(t)=\frac{t^{-x}}{d!}\frac{d^d}{dt^d}
 [t^{x+d}(t-1)^d],\qquad
 t^x(1-t)^dS_{x,d}(t)=\sum_{m=x}^{x+2d}\lambda_m t^m.
\]
展开幂次可知 \(\lambda_m\) 都是整数。以下得到精确公式
\[
 \sum_m \lambda_m Z(n,m)
 =(-1)^d d!\binom nd^2 Z(n-d,x+d).
\]

## 两个时刻的消失

引入参数 \(s\)，置
\[
 L_j(s)=\sum_m\lambda_m\binom mj
 \frac{\Gamma(m-j+1)}{\Gamma(m-j+1+s)}.
\]
以 beta 积分代入，对 \(\sum_m\lambda_m t^m\) 的 \(j\) 阶导数分部积分 \(j\) 次，再用 Rodrigues 公式分部积分 \(d\) 次，得
\[
 L_j(s)=\frac{(-1)^d\Gamma(x+d+1)}
 {j!d!\Gamma(x+2d+1-j+s)}
 \left(\prod_{a=0}^{d-1}(s-j+a)\right)^2.
\]
积分先取实部充分大的 \(s\)，在零点处用解析延拓。故 \(j<d\) 时，值和一次导数都为零，分别消去 \(\binom mj\) 与 \(\binom mj H_{m-j}\)。

若 \(j=d+i\)，则
\[
 L_j(0)=(-1)^d\binom{d+i}i\binom{x+d}i,\qquad
 \frac{\sum_m\lambda_m\binom mj H_{m-j}}{L_j(0)}
 =2(H_{d+i}-H_i)+H_{x+d-i}.
\]
代入 \(Z\) 后，第一项中的 \(2H_{d+i}\) 抵消原来的 \(-2H_j\)。再用
\[
 (d+i)!\binom n{d+i}^2\binom{d+i}i
 =d!\binom nd^2 i!\binom{n-d}i^2
\]
即得结论。特别地，全部消去到 \(d=n\) 时，结果除去公共因子后恰为 \((1,H_{x+n})\)。

## 任意长度的解空间

给定 \(x\ge n\)，设整数权重 \(w_m\) 支撑于 \(x,\ldots,x+L\)，对 \(0\le j<d\) 同时消去 \(\binom mj\) 与 \(\binom mj H_{m-j}\)。则若 \(L<2d\) 必为零。若 \(L\ge2d\)，全部解唯一表示为
\[
 \sum_m w_m t^m
 =\sum_{i=0}^{L-2d} b_i t^{x+i}(1-t)^d S_{x+i,d}(t).
\]
特别地长区间上的对应组合在除去 \((-1)^d d!\binom nd^2\) 后恰为
\[
 \sum_{i=0}^{L-2d}b_i Z(n-d,x+d+i).
\]

证明时令左边多项式为 \(A(t)\)。第一组消失给出 \(A=t^x(1-t)^d B(t)\)，其中 \(B\in\mathbb Z[t]\) 且次数至多 \(L-d\)。第二组消失由调和数积分公式等价于
\[
 \int_0^1\frac{A^{(j)}(t)}{1-t}\,dt=0,\qquad j<d.
\]
分部积分没有端点项，得到 \(B\) 对权 \(t^x\) 与所有低于 \(d\) 次的多项式正交。由正定性，维数为 \(\max(0,L-2d+1)\)。所列各解在最低次数上三角独立，故为基。

由 Rodrigues 公式，
\[
 [t^j]B(t)=\binom{x+d+j}d[t^j]\left((t-1)^d\sum_i b_i t^i\right).
\]
因此所有 \(b_i\) 的分母整除 \(\operatorname{lcm}(1,\ldots,x+L)\)，因为每个二项式均整除此数，且整系数首一多项式的整除运算不会增加分母。用 \((1-t)^{-d}\) 的两次有限展开还得
\(\max|b_i|\le\exp(O(L+1))\max|w_m|\)。特别地 \(x,L=O(n)\) 时，归约过程的额外对数高度至多为 \(O(n)\)。

[精确检验](verify_gamma_cmf_jacobi_reduction.py)取 \(1\le n\le18,\ x=n,n+1,2n,\ 0\le d\le n\)，共 567 组，检查每个低次消失条件和变换后的两个坐标。
