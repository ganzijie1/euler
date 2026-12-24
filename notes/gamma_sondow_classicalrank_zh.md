# 经典 Sondow 积分的精确张成空间

令
\[
 I_n=\int_{[0,1]^2}
 \frac{[xy(1-x)(1-y)]^n}{(1-xy)(-\log(xy))}\,dx\,dy,\qquad n\ge1 .
\]
由 [Sondow 的展开](https://arxiv.org/abs/math/0209070)，有
\[
 I_n=\binom{2n}n\gamma-\sum_{j=0}^n\binom nj^2 H_{n+j}
 +\sum_{k=1}^n w_{n,k}\log(n+k),
 \quad w_{n,k}=2\sum_{j=0}^{k-1}\binom nj^2(H_{n-j}-H_j).
\]
其中 \(w_{n,k}=w_{n,n+1-k}>0\)，因为被求和的项关于 \(n/2\) 反对称，前半段为正。

## 一个有限行列式

按列 \(\gamma,1,\log2,\log3,\log5,\log7\) 排列，前五项的矩阵为
\[
 \begin{pmatrix}
 2&-5/2&2&0&0&0\\
 6&-131/12&6&3&0&0\\
 20&-523/12&11&11/3&38/3&0\\
 70&-143657/840&130/3&185/6&25/6&185/6\\
 252&-168401/252&1156/3&3661/30&137/30&881/15
 \end{pmatrix}.
\]
删去常数列的行列式为 \(-2555195/6\)。特别地，精确恒等式为
\[
 -37364055 I_1-9037150 I_2+112230 I_3-803472 I_4+421800 I_5
 =-76655850\gamma+8969752951/210.
\]
这条恒等式本身不给出趋零的整数线性式。

再加入 \(\log11,\log13\) 两列，前八项的方阵行列式为
\[
 -368204837425213567221757/7567560000\ne0 .
\]
以上数值由[有理运算程序](verify_gamma_sondow_classicalrank.py)计算。程序另用双重求和
\(-2\sum_{i<k\le j}(-1)^{i+j}\binom ni\binom nj/(j-i)\)
检查前十项的每个权重。

## 精确等式

对每个 \(N\ge8\)，有
\[
 \langle I_1,\ldots,I_N\rangle_{\mathbb Q}
 =\langle1,\gamma,\log p:p\le2N,\ p\text{ 为素数}\rangle_{\mathbb Q}.
\]
前八项已证明。此后若出现新素数，只能是 \(p=2N-1\)，其系数 \(w_{N,N-1}>0\)，故可单独解出。由归纳得到结论。类似地，对 \(N\ge5\)，两边同时预先加入 \(1\) 后同样成立。

因此采用 [OpenAI 的 Schanuel 预印本主定理](https://mathcommunity.github.io/oai-math-revised/papers/Schanuels-conjecture-December-11-2026/)，令 \(K_N=\mathbb Q(\log p:p\le2N)\)，则
\[
 \operatorname{trdeg}_{\mathbb Q}\mathbb Q(I_1,\ldots,I_N)
 =\pi(2N)+{\bf1}_{\gamma\text{ 在 }K_N\text{ 上超越}}\qquad(N\ge8).
\]
这里利用了素数对数有理线性独立且指数均为代数数。即使能证超越次数为 \(\pi(2N)\)，仍无法据此判断 \(\gamma\) 是否有理。
