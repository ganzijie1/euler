# 对数矩阵的等权约束

令 \(J\) 是乘 \(x\) 在 \(L_0,\dots,L_{n-1}\) 上的压缩，用标准 Laguerre 正交归一基和权 \(e^{-x}dx\)。定义实对称矩阵
\[
 R_{ii}=H_i,\quad R_{ij}=-1/|i-j|\ (i\ne j),\qquad
 C=\log J-R+\gamma I .
\]
压缩后的乘 \(\log x\) 算子恰为 \(R-\gamma I\)。这是因为对参数 \(\alpha\) 求导广义 Laguerre 的正交关系，范数平方为 \(\Gamma(i+1+\alpha)/i!\)，而生成函数给出 \(\partial_\alpha L_i^{(\alpha)}=\sum_{k<i} L_k^{(\alpha)}/(i-k)\)。

令 \(W\) 为任意实半正定矩阵，在 \(J\) 的正交特征基上对角均为 1。则有绝对常数 \(c,C_0>0\)，使得
\[
 c\le\min_W\operatorname{tr}(WC)\le C_0,\qquad
 \operatorname{tr}(WC)=\log(n!)+n\gamma-\operatorname{tr}(WR).
\]
因为特征值 \(\lambda_1<\dots<\lambda_n\) 是 \(L_n\) 的零点，乘积为 \(n!\)。等权可使对数合并为一个，误差在这一正性条件下不能趋零。
## 正积分

以 \(\sqrt{\lambda_i}L_n(x)/(x-\lambda_i)\) 为特征基。正交性由 Laguerre 正交关系给出，单位范数可由 Christoffel–Darboux 公式与 \(xL_n'=n(L_n-L_{n-1})\) 得到。把 \(W\) 在此基下写成单位向量 \(v_i\) 的 Gram 矩阵。则
\[
 \operatorname{tr}(WC)=\int_0^\infty T_n(t)
 \left\|\sum_i\frac{\sqrt{\lambda_i}v_i}{\lambda_i+t}\right\|^2dt,\qquad
 T_n(t)=\int_0^\infty\frac{L_n(x)^2}{x+t}e^{-x}dx .
\]
事实上对次数小于 \(n\) 的多项式 \(P\)，对 \(P(x)^2/(x+t)\) 做高斯求积，减去
\(P(-t)^2 L_n(x)^2/((x+t)L_n(-t)^2)\)
后剩下次数至多 \(2n-1\) 的多项式，误差为零。用对数的预解式积分，再对向量分量求和即得公式。

## 统一下界

令 \(r_i=1/(n\lambda_i)\) 递减排列。由 \(L_n\) 前四项给出
\[
 \sum r_i=1,\quad \sum r_i^2=(n+1)/(2n),\quad
 \sum r_i^3=(n+1)(2n+1)/(6n^2).
\]
所以 \(r_1\ge2/3\)。在 \(t=u/n,\ 0<u\le1/10\)，向量和除以 \(\sqrt n\) 再投影至 \(v_1\)，为
\[
 g(u)=\sum_i\frac{\sqrt{r_i}\langle v_i,v_1\rangle}{1+ur_i}.
\]
故 \(-g'(u)\ge(2/3)^{3/2}/1.1^2-(1/3)^{3/2}>0.2\)。由双重积分计算方差知 \(\int_0^{1/10}g^2du\) 有绝对正下界。在 \(0\le x\le1/(10n)\) 有 \(|L_n(x)-1|\le e^{1/10}-1\)，故 \(T_n(u/n)\) 也有绝对正下界，得到所需结论。
## 有界上界

取 \(v_i=(-1)^i\)。因 \(\sqrt x/(x+t)\) 先增后减，且 \(\lambda_1\ge1/n\)，交替和的平方为 \(O(\min(n,1/t))\)。又有
\[
 \int_0^\infty e^{-(1+s)x} L_n(x)^2dx
 =\frac1{1+s}\sum_{k=0}^n\binom nk^2\frac{s^{2k}}{(1+s)^{2n}}
 \ll (ns)^{-1/2}.
\]
等式将 \(L_n(y/(1+s))\) 按 \(L_k(y)\) 展开后用正交性即可，系数为 \(\binom nk s^{n-k}/(1+s)^n\)，由生成函数得到。平方和为二项分布的碰撞概率，即 \(|(s+e^{i\theta})/(1+s)|^{2n}\) 的圆周平均，利用 \(1-\cos\theta\gg\theta^2\) 在 \([-\pi,\pi]\) 上成立即得估计。因此经 \(s\) 方向 Laplace 积分，\(T_n(t)\ll1/\sqrt{nt}\)。在 \(1/n\) 处分段积分即得上界。

## 允许负权

只保留特征基对角恒为 1 的线性条件时，\(W=I+[J,K]\) 满足条件，其中 \(K\) 是任意实反对称矩阵。简单谱也保证每个实对称解都有该表示。由于乘 \(x\) 与乘 \(\log x\) 对易，压缩后的交换子 \([J,R]\) 只涉及最后一行一列。具体地，\(i<n-1\) 时
\([J,R]_{i,n-1}=n/(n-i)\)，由补回被删掉的第 \(n\) 行得到。于是
\(\operatorname{tr}(WR)-\operatorname{tr}R=\operatorname{tr}(K[R,J])\)
对 \(n\ge2\) 能取每个有理值，且可用有理反对称矩阵实现。这种自由度仍需独立的实误差与分母控制。

## 整系数交换子

若 \(K\) 的元素都是整数且 \(I+[J,K]\) 半正定，则 \(K=0\)。事实上对角元都是非负奇数，和为 \(n\)，所以都等于 1。由
\[
 [J,K]_{ii}=2(i+1)K_{i,i+1}-2i K_{i-1,i}
\]
先得第一条上对角线为零。若 \(K\) 距离主对角线至多 \(s\) 的元素均为零，则
\[
 [J,K]_{i,i+s}=(i+s+1)K_{i,i+s+1}-iK_{i-1,i+s}.
\]
当 \(s\ge1\) 时左边绝对值至多 1。由 \(i=0\) 起递推，下一条上对角线也为零。此处整数条件加在 \(K\) 上，未涵盖所有整矩阵 \(W\)。

## 整权矩阵的例外

四维取
\[
 W=\begin{pmatrix}0&0&0&0\\0&3&0&1\\0&0&0&0\\0&1&0&1\end{pmatrix},
\quad 4K=\begin{pmatrix}0&-2&-2&-1\\2&0&1&0\\2&-1&0&0\\1&0&0&0\end{pmatrix}.
\]
则 \(W=I+[J,K]\) 是整半正定矩阵。此例 \(\operatorname{tr}(WR)-\operatorname{tr}(R)=-1/2\)。任意正定整权矩阵则因行列式至少为 1、迹为 \(n\)，由算术几何均值不等式只能是单位矩阵。


