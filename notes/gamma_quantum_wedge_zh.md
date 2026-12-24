# 反对称组合和整数距离

设 \(u_j,v_j,w_j\) 为[变阶序列](gamma_quantum_stair_zh.md)中 \(F_j\) 的三列，\(A_j,B_j,D_j\) 为伴随矩阵的三行。则
\[
 B_j\times (D_j/M_j)=-u_j,\qquad
 (D_j/M_j)\times A_j=-v_j .
\]
对任意实数 \(\alpha,\beta\)，有
\[
 \|\alpha u_j+\beta v_j\|_{\mathbb Z^3}=o(j^{-10})
 \quad\Longleftrightarrow\quad
 \alpha,\beta\in\mathbb Q,\quad
 \alpha+T_j\beta\in\mathbb Z\text{ 最终成立}.
\]

## 证明

叉积恒等式由取两次伴随得到。右向左由[整数格基](gamma_quantum_exactbasis_zh.md)及 \(M_j\) 最终被任何固定正整数整除得到。反过来，记最近整数列为 \(z_j\)。设 \(H_{j+1}=H_j P_j/d_j\)，记 \(\rho_j=M_{j+1}/M_j\)。则
\[
 F_{j+1}=\frac{\operatorname{adj}P_j}{d_j^2\rho_j}F_j .
\]
在 h 不增加时，\(d_j=1,\ \rho_j=(j+1)^2\)。在 h 增加时，\(d_j=(h+1)^2,\ \rho_j=(j+1)^2/(h+1)\)。所以分母为整数且为 \(O(j^5)\)，分子各项为 \(O(j^{10})\)。因此整数列最终精确遵守同一转移，\(z_j=F_j r\)，其中 r 为固定有理列。

对固定列 \(s=(\alpha,\beta,0)^\top-r\) 有 \(F_js\to0\)。按[三个尺度](gamma_quantum_balancedbasis_zh.md)，它在归一化列中的系数是
\[
 X(s_1+g s_2+\gamma s_3),\qquad Y(s_2-s_3/e),\qquad Z s_3 .
\]
由于归一化矩阵逆至多多项式增长，X、Y 快于任意多项式，得到
\[
 s=s_3(-\operatorname{Ein}(1),1/e,1)^\top .
\]
此时还须使用整数格基。令 \(C_j=2\mathcal H_j+\mathcal H_{h(j)}\)，则 \(F_jr\) 为整数列迫使
\(r_1+T_jr_2+C_j r_3\in\mathbb Z\)。对相邻 j 相减，\(T_{j+1}-T_j\) 最终被 \(r_2\) 的分母整除，而 \(C_{j+1}-C_j>0\) 且趋零。故 \(r_3=0\)，于是 \(s_3=0\)，得证。

## 降阶的代价

若能把一次判据中的快速逼近 \(gB_j\) 传给 \(g u_j\)，则 \(0<g<1\) 立即导致矛盾。但设 \(\gamma\) 有理，已知候选最近整数行是 \(-A_j-\gamma D_j\)。将误差与 \(D_j/M_j\) 作叉积恰得到
\[
 (A_j+g B_j+\gamma D_j)\times (D_j/M_j)=v_j-g u_j .
\]
其模长随 Y 以超过多项式的速度增长。因此这个特定的整数近似在叉积后失去了小误差性质。
