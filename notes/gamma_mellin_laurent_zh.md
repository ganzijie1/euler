# 让伸缩参数在实区间中连续变化

取 \(N=p-1,\ p\ge5\) 为奇素数，\(D=N!\)，\(c=3+X+X^{-1}\)。在单位圆上 \(1\le c\le5\)。用 \(E(z)=\operatorname{Ein}(z)\)，定义
\[
 V_c(t)=(1+\theta)(E(t^2)+2E(ct^2)-2E(ct^3)),\qquad
 A(X)=D[z^N]\frac{V_c(-\log(1-z))}{1-z}.
\]
括号内在正无穷处的对数项完全抵消，极限为 \(\gamma\)。写 \(A(X)=\sum_{j=-M}^M A_jX^j\)，其中 \(M=N/2\)。由[素数前一阶](gamma_mellin_prime_end_zh.md)的计算逐系数得到 \(p\mid A_j\)，\(A_j=A_{-j}\)。

## 实误差

存在常数 \(\sigma>0\) 使
\[
 |A_j/D-\gamma\,{\bf1}_{j=0}|
 \ll \exp(-c_0\log^2 N-\sigma |j|).
\]
事实上取 \(X\) 在足够窄的闭圆环 \(e^{-\sigma}\le |X|\le e^\sigma\)。参数 \(c\) 的实部一致为正，虚部一致有界。取 \(t=y+i\alpha,\ |\alpha|\le\pi\)，当 \(y\) 充分大时 \(\Re(ct^d)\gg y^d\)，故 \(V_c(t)-\gamma=O(e^{-c_1 y^2})\)。[割线积分](gamma_mellin_saddle_zh.md)在 \(y=(\log N)/2\) 分段即得一致上界，最后用 Laurent 系数估计。

## 用整数最大公因数逐层消元

取 \(G_{M+1}=D,\ G_j=\gcd(A_j,G_{j+1})\)，令 \(r_j=G_{j+1}/G_j\)。取正整数 \(u\) 满足 \(G_1\mid uA_0\)。按 \(j=1,\ldots,M\) 加入 \(z_j A_j\) 使当前和被 \(G_{j+1}\) 整除，且 \(|z_j|\le r_j/2\)。这由一元同余方程得到。令最后的整数商为 \(K\)，则
\[
 p\mid K,\qquad
 |K-u\gamma|\le u|A_0/D-\gamma|+\frac1{2D}\sum_{j=1}^M r_j|A_j|.
\]
若 \(p\nmid u\) 且右侧趋零，即能排除固定非零有理候选。但最后一层的最坏界不会趋零，因为
\[
 A_M/D=2p(-1)^{M-1}/(M\,M!),\qquad
 r_M=M\,M!/2 .
\]
其乘积的绝对值正好是 \(p\)。此处 \(M\ge2\)，\(p>M\)。该阻碍是最终取最近的 \(p\) 倍数造成的。要继续须控制最终同余解本身。

[整数实验](check_gamma_mellin_laurent.py)还验证了 \(G_j=\gcd(D,C_j,\ldots,C_M)\)，其中 \(C_j\) 是把 \(A\) 写成参数 \(c\) 的多项式后第 \(j\) 项的系数。等式来自变换的整数上三角矩阵对角为 1。
## 加入显式修正后只剩一个同余

对任意 \(1\le j\le N\)，取零极限修正
\[
 B_j(t)=(1+\theta)t^N e^{-t}/j!.
\]
还可取 \(j=0\)。每个 \(B_j\) 都有整导数、零极限，在第 \(N\) 个部分和的贡献恰为 \(p/j!\)，因为只有最低项进入。更一般地对每个 \(d\mid D\)，可用 \((1+\theta)t^N e^{-t}/d\)，贡献 \(p/d\)。

取任意 \(Q\mid D\)。令 \(A=A_0/p\) 为整数。用中心剩余将 \(A\) 模 \(D/Q\) 的余数 \(r\) 取在 \([-D/(2Q),D/(2Q)]\) 内。减掉 \(r B_N\) 后，部分和恰为 \(pK/Q\)，其中
\[
 K=\frac{A-r}{D/Q},\qquad
 |pK/Q-\gamma|\le |A_0/D-\gamma|+p/(2Q).
\]
也可把 \(r\) 写成 \(D/Q\) 的混合进位展开，每一步只用小于相应素因子的数字，使用上述 \(d\mid D\) 的修正实现。这给出对原来逐层消元的一种替代。取 \(Q\) 使 \(Q|A_0/D-\gamma|\to0\)，剩余要求精确为
\[
 p\left\|\frac{Q A}{D}\right\|_{\mathbb R/\mathbb Z}\longrightarrow0 .
\]
由于 \(p\nmid Q\)，最终的非零近似值的分子仍被 \(p\) 整除。这里难点已转到选择 \(Q\) 时能否改善最坏余数。

## 十素数条件的逆向审查

设 \(Q\) 限于 \([p/2,p)\) 内十个不同素数的乘积。存在无穷多组使 \(p\|QA/D\|\to0\) 与 \(\gamma\) 无理等价。因此若没有额外算术信息，上述修正只得到等价转写。

必要的无理性已由同余及 \(Q\,|A_0/D-\gamma|\to0\) 给出。反过来设 \(\gamma\) 无理。取无穷多个既约 \(a/q\) 满足 \(|\gamma-a/q|<q^{-2}\)，取 \(p\asymp q^{1/5}\) 为不整除 \(a\) 的素数，由素数定理可行。令 \(\xi=\gamma/p\)。当 \(0<n<q/2\) 时
\[
 \|\xi n\|\ge 1/(2pq).
\]
因为 \(a/(pq)\) 已约分且逼近误差乘 \(n\) 小于 \(1/(2pq)\)。

将 \([p/2,p)\) 分成十个等长区间，前五段各选一个素数的乘积组成 \(U\)，余者组成 \(V\)。两集大小均为 \(\asymp p^5/\log^5 p\)。令 \(H=\lceil p^{6/5}\rceil\)，对 \(1\le h\le 6H\) 使用 Cauchy 不等式扩展外变量的平方和，按内变量差分，得
\[
 \left|\sum_{u\in U,v\in V} e^{2\pi i h\xi uv}\right|^2
 \ll |U||V|\left(p^5+\sum_{n\le 6Hp^5}\min(p^5,\|\xi n\|^{-1})\right).
\]
把 \(n\) 分成 \(O(H)\) 个长至多 \(q/2\) 的区间，由间距估计每段和至多 \(O(pq\log(pq))\)。归一化指数和因而为 \(O(p^{-7/5}\log^6 p)=o(1/H)\)。对
\[
 K(t)=\left|H^{-1}\sum_{j=0}^{H-1}e^{2\pi i jt}\right|^{12}
\]
取平均，由 Fourier 系数非负、和为 1、常数项 \(\gg1/H\)，可得某个 \(Q=uv\) 使 \(K(\xi Q)\gg1/H\)。几何和估计给 \(\|\xi Q\|\ll H^{-11/12}\)，故 \(p\|\xi Q\|\ll p^{-1/10}\)。实误差界允许把 \(\xi\) 换为 \(A/D\)，得到所需。此方向从无理性出发，不能用作无条件证明。
## 单个最近整数的版本

仍令 \(A=A_0/p,\ D=(p-1)!\)。定义 \(\rho_p=\|D/(2A)\|\)，只取充分大素数使 \(A>0\)。则
\[
 \gamma\notin\mathbb Q\quad\Longleftrightarrow\quad
 \liminf_{p\to\infty}\rho_p=0 .
\]
由 \(A_0/D\) 的快速收敛，对任意固定 \(C>0\) 有
\[
 D/(2A)=p/(2\gamma)+O_C(p^{-C}).
\]
若 \(\gamma=a/b\)，则 \(1/(2\gamma)\) 的既约分母 \(d\) 大于 1，因为 \(1/2<\gamma<1\)。于是 \(p>d\) 时到最近整数的距离至少为 \(1/d\) 减去上述误差。反之若 \(\gamma\) 无理，[Matomäki 的定理 1](https://users.utu.fi/ksmato/wp-content/uploads/sites/1432/2025/04/alphapmod1.pdf#page=1)用于 \(1/(2\gamma)\)，给出无穷多素数使 \(\rho_p<p^{-1/3+\epsilon}\)，对每个固定 \(\epsilon>0\) 成立。

设 \(m\) 为此处最近整数，\(Q=2m\)。由 \(m/p\to1/(2\gamma)\in(1/2,1)\)，对充分大素数有 \(2<m<p\)，故 \(Q\mid D\)。且
\[
 p\|QA/D\|=(2A_0/D)\rho_p.
\]
这将选择十个素数换成了取一次最近整数。无理性假设仅用于必要性方向。
