# 二项式基下的反对称矩阵与未归一化误差

在[单条方向矩阵](gamma_ein_horizontal_single_zh.md)的插值空间内，取基
\[
 v_k(t)=w_k\binom{t-n}{k},\qquad
 w_k=\binom{n+k}{k}^{-1/2},\quad 0\le k<n.
\]
设 B 为节点处乘 \(H_t\) 再减去微分的矩阵。则
\[
 B_{kk}=H_{n+k},\quad B_{k+s,k}=-B_{k,k+s}
 =\frac{(-1)^{s-1}}{s}\frac{w_{k+s}}{w_k}\quad(s>0).
\]
于是 \(\det T_n(c)/\det U_n=\det(B-cI)\)，其任一根 \(\lambda\) 满足
\[
 H_n\le\Re\lambda\le H_{2n-1},\quad
 |\Im\lambda|\le-2\log(1-1/\sqrt2).
\]
这里第一条直接由实对角与实反对称分解得到。第二条用
\(w_{k+s}/w_k=\prod_{j=1}^s\sqrt{(k+j)/(n+k+j)}\le2^{-s/2}\) 控制反对称部分的行列绝对值和。这也使[格的指数证明](gamma_ein_horizontal_single_zh.md)中对固定有理 c 的上界限制可以去掉，取充分大 n 即可。

## 换基证明

未加权的二项式基的导数向下 s 步的系数为 \((-1)^{s-1}/s\)，由 \((1+z)^{t-n}\) 求导可见。乘 \(H_t\) 在未加权基下向上 s 步的系数为
\[
 \binom{k+s}k\Delta^s H_{n+k}
 =\frac{(-1)^{s-1}}s\prod_{j=1}^s\frac{k+j}{n+k+j},
\]
这是对 \(H_t\binom{t-n}k\) 作 Newton 差分的结果。加权后恰给出所述矩阵。

## 全部阶数的一致误差

记 \(L=\log n,\ A=B-(L+c)I\)，\(\mu_j(c)\) 为[全阶展开](gamma_ein_horizontal_symbol_zh.md)的矩。存在仅依赖 c 的常数 C，对所有 \(n\ge2,j\ge1\)，
\[
 |\operatorname{Tr}A^j-n\mu_j(c)|\le C^j.
\]
以下给出闭路估计。对每一步长 \(s\ne0\)，令 \(a_s(u)\) 为上述非对角系数把所有因子 \(\sqrt{(k+j)/(n+k+j)}\) 换成 \(\sqrt{u/(1+u)}\) 后的值，保留上下行符号。令 \(a_0(u)=\gamma-c+\log(1+u)\)。各函数绝对值与总变差均小于 \(b_s=C_0\,2^{-|s|/2}\)。对角系数的误差一致为 \(O(1/n)\)。

固定总位移 0 的 j 步，绝对步长之和为 R。路径越界的起点至多 \(2R\) 个。对其余起点 k，单步原系数与 \(a_s(k/n)\) 之差由后者在 \([(k-R)/n,(k+R)/n]\cap[0,1]\) 的变差控制，另加对角误差。对 k 相加后至多为 \(O((R+1)b_s)\)。逐因子换掉，最后作 Riemann 求和，整条路径的误差至多
\(O(j(R+1)\prod b_s)\)。因 \(\sum_s(1+|s|)b_s<\infty\)，全部误差至多为 \(C^j\)。积分主项除以 n 后独立于 n，故由固定 j 的迹极限恰等于 \(\mu_j(c)\)。

## 应用

由上式对任意复数 z 有
\[
 \left|\operatorname{Tr}e^{zA}-n\sum_{j\ge0}\mu_j(c)z^j/j!\right|
 \le e^{C|z|}-1.
\]
特别地，取 \(c=0,z=1\)，得 \(\operatorname{Tr}e^B=n^2 e^\gamma+O(n)\)。矩阵 B 有有理相似矩阵，该极限仍需定量算术信息才能用于无理性。

因 A 范数有界，L 充分大时可对行列式直接使用收敛的对数级数。记[有界区间积分](gamma_ein_horizontal_resum_zh.md)为 \(J_n(c)\)。前文的一、二阶迹公式给出
\[
 \log\det(B-cI)-nJ_n(c)
 =-\frac{\log2}{2\log^2 n}+O_c(\log^{-3} n).
\]
其中一次项的迹误差由调和数展开为 \(O(1/n)\)，二次项的迹误差为 \(\log2+O_c((\log n)/n)\)，三次及以后由几何级数控制。

## 虚部的改进

令 \(W e_k=\sqrt{(k+1)/(n+k+1)}e_{k+1}\)，末向量映到零。则 B 的反对称部分为 \(\log(I+W)-\log(I+W)^*\)。取 \(\rho=\sqrt{(n-1)/(2n-1)}\)，对 \(n>1\)，\(V=W/\rho\) 为压缩。对任意单位向量 v，正算子
\[
 (I-e^{-it}V^*)^{-1}(I-V^*V)(I-e^{it}V)^{-1}
 =I+\sum_{j\ge1}(e^{ijt}V^j+e^{-ijt}(V^*)^j)
\]
与 v 的配对乘 \(dt/(2\pi)\) 是概率测度。对它积分 \(\log(1+\rho e^{-it})\) 就得到 \(v^*\log(I+W)v\)。圆盘几何给出
\[
 |\Im\lambda|\le2\arcsin\rho<\pi/2.
\]
故 \(\exp B\) 的每个特征值都在右半平面。

[独立计算](check_gamma_ein_horizontal_newton.py)对 \(1\le n\le30\) 在有理数上逐项验证换基。对 \(n=32,\ldots,1024\) 的二次幂，数值计算给出 \(\operatorname{Tr}\exp(B-(L+\gamma)I)-n\) 从 0.533499 到 0.533705，且二倍参数处的迹从 1.652535 到 1.631084。
