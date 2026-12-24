# 节点 \(n=2m\) 上的分母密度

固定 \(h\) 和奇素数 \(p\nmid h\)，令 \(\lambda=2/(p-1),\ d=(p-1)/2\)。则对任意 \(\epsilon>0\)，除去自然密度为零的阶数，
\[
 |v_p(T_{h,m}(2m))+\lambda m|\le \epsilon m .
\]
因此任意 \(B>0\)，主节点的最简分母超过 \(e^{Bm}\) 的阶数具有自然密度一。若按[远处节点](gamma_bernoulli_trianglelog_zh.md)消去对数，校正截断改用 \(\lfloor 3m/4\rfloor\)，结论仍成立。校正节点至少 \(4m\)，其误差指数至少为 \(4.75\log4.75-3.25\log3.25-1.5\log0.75>3\log3\)，校正不会破坏符号。

## 同步平移的精确公式

对[圆分主项](gamma_bernoulli_poles_zh.md)中任意一个 \(\theta\)，记
\[
 F_m(n)=\sum_{k=1}^m\theta^{-k}U_k(n),\qquad
 Sf(n)=f(n+1),\quad Y=S+S^{-1}-2.
\]
由积分有 \(YU_k=U_{k+1}\)，所以
\[
 (Y-\theta)F_m=\theta^{-m}U_{m+1}-U_1 .
\]
若 \(t\) 为正的 \(2p\) 倍数，\(B_t(S)=(S^{2t}-1)/(Y-\theta)\) 是多项式，因为分母对应的二次多项式根为两个 \(p\) 次单位根。于是
\[
 F_{m+t}(n+2t)-F_m(n)
 =\theta^{-m}U_m(n) H_t(\theta)-B_t(S)U_1(n),
\]
\[
 H_t(\theta)=\frac{B_t(S)U_{m+1}(n)+
 \sum_{r=1}^t\theta^{-r}U_{m+r}(n+2t)}{U_m(n)},\qquad n=2m.
\]

## 极限行列式

固定 \(r,s\)，由阶乘比
\[
 U_{m+r}(2m+s)/U_m(2m)\to A^r3^{-s},\qquad A=4/3 .
\]
所以
\[
 H_t(\theta)\to
 \frac{A(9^{-t}-1)}{A-\theta}
 +9^{-t}\sum_{r=1}^t(A/\theta)^r
 =\frac A{A-\theta}\left[\left(\frac4{27\theta}\right)^t-1\right].
\]
对 \(0<t_1<\cdots<t_d\) 为 \(2p\) 倍数，矩阵 \((H_{t_i}(\theta_j))\) 的极限非奇异。去掉列因子后，这是以 \(1,4/(27|\theta_j|)\) 为底、\(0,t_1,\ldots,t_d\) 为指数的广义 Vandermonde 行列式，减去首列后展开。各底互异，因 \(-4/27\) 不是代数整数，不能等于某个 \(\theta_j\)。

## 例外阶数

若在固定长度的窗口中有 \(d+1\) 个同余于 \(m\bmod 2p\) 的例外，取其中最小者为 \(m\)。由局部下界，这些例外都具有比 \(-\lambda m\) 高出线性量的赋值。分别与第一项相减，再用上面的同步平移公式。调和项和 \(B_t(S)U_1\) 的赋值至少为 \(-O(\log m)\)，圆分余项的赋值至少为 \(-\lambda m/p-O(\log m)\)。所以矩阵乘向量 \((c_j\theta_j^{-m})\) 后的每个坐标，赋值均比 \(-\lambda m\) 高出线性量。

固定窗口内偏移模式有限，极限行列式保证充分大时矩阵可逆。各项为 \(m\) 的固定有理函数，系数在圆分域内。按[固定节点证明](gamma_bernoulli_poledensity_zh.md)的范数估计，逆矩阵各项赋值至少为 \(-O(\log m)\)，与向量的赋值矛盾。因此每个固定长度 \(L\) 的窗口最终至多有 \(2pd\) 个例外。让 \(L\to\infty\) 即得结论。
