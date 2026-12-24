# 原递推迫使前三分之一的 Smith 不变量较小

对任意整数 \(x\)、\(n\ge4\)、\(m\ge0\)，定义
\[
 M_{ij}=L(p_{m+i+j}-xq_{m+i+j}),\quad 0\le i,j<n,\qquad
 L=\operatorname{lcm}(1,\ldots,m+2n).
\]
用[欧拉常数矩阵](gamma_gompertz_gamma_spectrum_zh.md)中的两列数。置 \(N=n-2\)，则 \(M\) 的第 \(\lceil N/3\rceil\) 个 Smith 不变量整除
\[
 2L\left(N(N+m+1)-2\right).
\]
因此 \(m=O(n)\) 时，前 \(\lceil N/3\rceil\) 个不变量之积的对数为 \(O(n^2)\)，与代入的整数 \(x\) 无关。

## 三个矩阵的和

令 \(v_j=p_j-xq_j\)。由递推，
\[
 v_{d+1}-2(d+1)v_d+d^2v_{d-1}=-1+2/(d+1).
\]
取 \(d=m+i+j+1\)，其中 \(0\le i,j<N\)。乘 \(L\) 后，右端矩阵为
\(R=L(2C-\mathbf 1\mathbf 1^t)\)，其中 \(C_{ij}=1/(m+2+i+j)\)。左边可写为三个整矩阵乘积 \(U_l M V_l\) 的和。事实上按 \(j^l,\ 0\le l\le2\) 分组，\(V_l\) 截取前 \(N\) 列并按 \(j^l\) 缩放，\(U_l\) 取行号为 \(i,i+1,i+2\) 的线性组合，对应系数是 \(d^2,-2(d+1),1\) 作为 \(j\) 的多项式的第 \(l\) 项。

## 控制逆矩阵

令 \(a=m+2\)。Cauchy 逆矩阵公式给出
\[
 (C^{-1})_{ij}=(-1)^{i+j}(a+i+j)
 \binom{a+i+N-1}{N-1-j}
 \binom{a+j+N-1}{N-1-i}
 \binom{a+i+j-1}{i}
 \binom{a+i+j-1}{j}.
\]
所以逆矩阵整。令 \(u=C^{-1}\mathbf1\)，则
\[
 1-\sum_{j=0}^{N-1}\frac{u_j}{z+a+j}
 =\prod_{i=0}^{N-1}\frac{z-i}{z+a+i}.
\]
由 \(z=\infty\) 处的首项，得 \(\sum u_j=N(N+a-1)\)。于是
\(R^{-1}=(C^{-1}+uu^t/(2-\sum u_j))/(2L)\)。

## 初等因子

记 \(K=2L(N(N+m+1)-2)\)。因 \(KR^{-1}\) 整，乘在上面的三项等式左边，\(KI_N\) 可经三个 \(M\) 的直和作整数矩阵分解。设 \(p^b\) 整除第 \(\lceil N/3\rceil\) 个不变量，模 \(p^b\) 后这个直和的像至多需 \(3(\lceil N/3\rceil-1)<N\) 个生成元。其子模和商模的最少生成元数不增加，这由有限交换 \(p\) 群的分解可知。若 \(p^b\nmid K\)，则 \(KI_N\) 的像恰需 \(N\) 个生成元，矛盾。对所有素数幂得证。

这条约束尚未控制余下的不变量，特别是不能排除末端少数不变量积累主要的公因子。

[整数核验](verify_gamma_gompertz_smith.py)检查了 Cauchy 逆矩阵的逐项公式及 336 组 Smith 不变量整除关系。
