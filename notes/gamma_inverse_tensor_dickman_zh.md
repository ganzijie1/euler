# 固定线性区间上同时消失的矩数

取固定的 \(0\le A<B\)，令 \(C=B-A>1\)，支撑为 \([Ad,Bd]\) 内的正整数。令 \(s_d\) 为存在非零整数解的最大 \(s\)，条件为
\[
 \sum_i w_i i^h=0\quad(-d\le h\le s),\qquad
 \sum_i w_i i^h\log i=\sum_i w_i i^h h_i=0\quad(0\le h\le s).
\]
令 \(\rho\) 为 Dickman 函数，\(u>1\) 为唯一满足 \(C\rho(u)=1\) 的实数。则
\[
 s_d\asymp_{A,B} d^{1-1/u}.
\]
对 \(1<C\le1/(1-\log2)\)，有 \(u=\exp(1-1/C)\)。

## 光滑数估计

记 \(\Psi(x,y)\) 为不超过 \(x\) 且素因子都不超过 \(y\) 的正整数个数。对 \(1\le v=\log x/\log y\le V\) 一致有
\[
 \Psi(x,y)=x\rho(v)+O_V(x/\log y).
\]
Dickman 函数的定义及经典背景见 [Granville 的光滑数综述](https://math.utoledo.edu/~codenth/Spring_13/3200/NT-books/Smooth_Numbers-Computational_Number_Theory_and_Beyond-Granville.pdf)。这里给出固定范围的推导。对 \(v\le1\) 直接用取整。按最大素因子分组，
\[
 \Psi(x,y)=\lfloor x\rfloor-\sum_{y<p\le x}\Psi(x/p,p).
\]
按 \(v\) 的整数上界归纳，子问题的参数为 \(\log x/\log p-1\le v-1\)。误差之和为 \(O_V(\pi(x)+x\sum_{p>y}1/(p\log p))=O_V(x/\log y)\)。由素数倒数和的 Mertens 估计及分部求和，主项中以 \(dt/(t\log t)\) 的积分代替素数上 \(1/p\) 的和，归一化误差为 \(O_V(1/\log y)\)，因为所乘函数单调有界。得到
\[
 1-\int_y^x \rho(\log x/\log t-1)\frac{dt}{t\log t}
 =1-\int_1^v \rho(r-1)\frac{dr}r=\rho(v).
\]

令 \(\delta=1/u\)。对固定 \(K>0\)，支撑区间中 \(Kd^\delta\) 光滑数的个数为
\[
 d+\left(Cu\rho(u-1)\log K+O_{A,B}(1)+o_K(1)\right)\frac{d}{\log d}.
\]
这是把两端点代入并用 \(\rho'(u)=-\rho(u-1)/u\) 展开所得，\(A=0\) 时下端计数取零。估计里的有界误差可以独立于固定的 \(K\)，因为参数最终都落在 \(u\) 的同一个固定邻域中。

## 上界

对数矩等价于每个素数分别满足 \(\sum_i w_i i^h v_p(i)=0\)，这是由素分解唯一性得到的。若某素数在支撑中出现，至少有 \(s+2\) 个非零权重的下标被它整除，否则 Vandermonde 插值迫使相应权重为零。因此 \(p\le Cd/(s+1)\)。另一方面，取 \(w_i/i^d\) 为权重，普通幂矩从 0 到 \(d+s\) 全为零，故支撑至少有 \(d+s+2\) 个点。

取固定充分小的 \(K\)，上述光滑数个数小于 \(d\)。因而 \(Cd/(s+1)>Kd^\delta\)，得到所需上界。

## 下界

先取固定充分大的 \(K\)，使光滑数个数至少为 \(d+d/\log d\)。只用这些点，令 \(s=\lfloor c d^{1-\delta}\rfloor\)。有理系数方程个数至多
\[
 d+s+1+(s+1)(1+\pi(Kd^\delta)).
\]
取固定充分小的 \(c>0\)，方程数小于未知数个数。实质上都是有理方程，故有非零整数解。

若固定 \(\eta>0\) 并只要求 \(s\le d^{1-\delta-\eta}\)，可以把光滑数阈值换为 \(d^{\delta+\eta/2}\)，此时未知数比 \(d\) 多固定正比例。套用[二项式基计数](gamma_inverse_tensor_many_zh.md)，可取总变差 \(d^d e^{O_{A,B,\eta}(d)}\)。在达到临界幂次常数倍的情形，这个计数只直接给出 \(e^{O_{A,B}(d\log d)}\)。

这个结果量化的是质量为零的齐次约束。它并未证明单位质量的误差不能为零。
