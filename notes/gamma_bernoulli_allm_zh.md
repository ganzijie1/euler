# 对角线全部充分大阶数的分母下界

固定 \(h\)。取[三角形逆差分](gamma_bernoulli_triangle_zh.md)的主节点 \(2m\)，同时考虑[对数消元](gamma_bernoulli_trianglelog_zh.md)中把校正截断改为 \(\lfloor3m/4\rfloor\) 的 \(A_m\)。则
\[
 \lim_{m\to\infty}\frac{\log\operatorname{den}T_{h,m}(2m)}m
 =\lim_{m\to\infty}\frac{\log\operatorname{den}A_m}m=+\infty.
\]
这里覆盖全部充分大阶数。故该族的严格非零误差在清最简分母后趋于无穷。

## 一个同余式

令 \(p\) 为奇素数，\(m=kp+r,\ k\ge1,\ h\le r,\ 3r+h<p,\ k+r<(p-1)/2,\ 3m+h<p^2\)。则
\[
 p^{2k+1}T_{h,m}(2m)
 \equiv-\frac{k!}{2k(3k)!}\sum_{j=1-h}^{h-1}(h-|j|)(2m+j)^{2k}\pmod p .
\]
这些条件保证 \(3k<p\)。[精确检验](verify_gamma_bernoulli_allm.py)核对了 1849 组参数。

先取 \(M=m-i,\ 0\le i<h,\ N=2m+j,\ |j|\le i\)，考察未加权的 \(T_M(N)\)。由[尺度公式](gamma_bernoulli_scalebinet_zh.md)取 \(v=1\)，有
\[
 T_M(N)=f_N-\int_0^\infty
 \frac{P(t)-D}{(t+N^2)D}w(t)\,dt,
 \qquad P(t)=\prod_{a=1}^M(t+a^2),\quad D=P(-N^2).
\]
模 \(p\) 写 \(s=(p-1)/2,\ \epsilon=(-1)^s\)，则
\[
 P=(t^s-\epsilon)^{2k}U,\qquad U=t^k\prod_{a=1}^{r-i}(t+a^2).
\]
因 \(r-i<2r+j<p-(r-i)\)，有 \(U(-N^2)\ne0\)。又 \(\deg U<s\)，故[多段矩公式](gamma_bernoulli_centralblocks_zh.md)给出
\[
 p\int_0^\infty \frac{P(t)-D}{t+N^2}w(t)\,dt
 \equiv U(-N^2)/(2k)\pmod p .
\]
这里用单一密度 \(w\)，同一计算中矩乘 \(p\) 后仍为 \(-\epsilon^l/l\)。

前 \(kp\) 个因子在 \(D\) 中贡献 \(2k\) 个 \(p\)，因为 \(N-a,N+a\) 分别连续经过商为 \(k+1,\ldots,2k\) 与 \(2k+1,\ldots,3k\) 的倍数。去掉这些因子后，每个完整剩余系的非零乘积为 \(-1\)，成对抵消。故
\[
 D/p^{2k}\equiv(-1)^k(3k)!/k!\prod_{a=1}^{r-i}(a^2-N^2)\pmod p.
\]
于是 \(p^{2k+1}T_M(N)\equiv-N^{2k}k!/(2k(3k)!)\)。

写 \(W_h(Y)=\sum_{i=0}^{h-1}w_iY^i\)，并让 \(Y\) 作用为中心二阶差分。由截断卷积及 \(Y^if_N=-U_i(N)\) 对 \(i\ge1\) 成立，有
\[
 T_{h,m}(N)=\sum_i w_iY^i T_{m-i}(N).
\]
上述同余式与 \(i\) 无关，代入 \(W_h\) 的 Laurent 系数即得结论。

## 求和

取充分大的固定 \(k\)，限制 \(1/10<r/p<1/5\)。相应素数在 \(m/(k+1/5)<p<m/(k+1/10)\)，最终满足全部条件。右边的正整数和为 \(O_{h,k}(m^{2k})\)，排除其素因子只损失 \(O_{h,k}(\log m)\) 的对数和。其余素数赋值均恰为 \(-2k-1\)。

对校正项，各中心 \(O_h(m)\)，因此 \(U_i\) 的赋值损失有绝对常数界（充分大时有关整数都小于 \(p^2\)）。系数赋值至少 \(-2\lfloor3m/4\rfloor/(p-1)\)。故固定的 \(k\) 取得充分大后，校正项赋值严格更高，不能抵消主项。由素数定理，对所有 \(k_0\le k\le K\) 的不交区间求和，分母对数除以 \(m\) 的下极限至少为
\[
 \sum_{k=k_0}^K (2k+1)\left(\frac1{k+1/10}-\frac1{k+1/5}\right).
\]
令 \(K\to\infty\) 即得结论。
