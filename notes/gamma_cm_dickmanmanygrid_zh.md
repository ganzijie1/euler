# 同时指定调和矩和连续幂矩

记 \(h=1-t,\ A(U)=\int_0^1(U(1)-U(t))/h\,dt,\ C_j(U)=\int_0^1 t^j U(t)dt\)。固定任意非负整数 J、k，设
\[
 n\ge 32(J+k+3)^2,\qquad L_m=\mathrm{lcm}(1,\ldots,m),\qquad m=\lfloor n/2\rfloor .
\]
给定两端直至 J 阶的整系数 Taylor 数据。则存在次数至多 n 的整数多项式使
\[
 A(U), C_0(U),\ldots,C_k(U)
\]
同时取 \(L_m^{-1}\mathbb Z\) 中任意指定的数。

## 各素数下的主元

先取次数至多 \(2J+1\) 的整数端点特解，其矩分母整除 \(L_m\)。余下用 \(t^i h^{J+1}\)，其中 \(J+1\le i\le n-J-1\)。对这些列，把原行改为
\[
 V_{li}=\int_0^1 t^{i+l} h^Jdt
 =\sum_{a=0}^J(-1)^a\binom Ja/(i+l+a+1),\qquad 0\le l\le k+1 .
\]
因为原行是 \(-V_0,V_0-V_1,\ldots,V_k-V_{k+1}\)，这是整可逆的行变换。

对 \(p\le m\)，令 P 为不超过 m 的最大 p 幂。总有 \(P\ge\sqrt m\)，因为 \(Pp>m\)，而 \(P\ge p\)。取列 \(i_j=P-J-j-1,\ 0\le j\le k+1\)。所有分母在 \(0\) 和 \(2P\) 之间，故乘 P 后 p 整。第 l 行第 j 个选定列在 \(l<j\) 时模 p 为零，\(l=j\) 时为 \((-1)^J\)，所以可在 p 处取得任意 \(P^{-1}\mathbb Z_p\) 向量。

对 \(p>m\)，取 \(i=J+1,\ldots,J+k+2\)。这些列构成权重 \(t^{J+1}h^J\) 的 Gram 矩阵。其行列式为
\[
 \prod_{l=0}^{k+1}\frac{l!\,(J+1+l)!\,(J+l)!}{(2J+k+3+l)!}.
\]
可由逐行提取 beta 因子后计算交错多项式行列式得到。具体地，写 \(x_i=J+2+i,\ b=J+1,\ d=k+1\)，提取 \(\mathrm B(x_i,b)/(x_i+b)_d\) 后各列为 \((x_i)_j(x_i+b+j)_{d-j}\)，其中括号表示上升阶乘。所得行列式为 Vandermonde 乘常数，在 \(x_i=-i\) 处按三角矩阵计算即可求出常数。式中所有阶乘参数小于 p，故可在 p 处达到任意整数向量。由整数矩阵初等因子定理得结论。
## 保持多矩的舍入

记 \(d=k+2\)。同时保持端点和所有矩时，零条件空间有实基
\[
 \frac{h}{d!}\left(\frac{d}{dt}\right)^d[t^i h^{n+d-1-i}],
 \qquad J+d+1\le i\le n-J-1.
\]
这些多项式为整数系数，分部积分 d 次后，测试多项式 \(1,t^j h\) 均消失。最低次项不同，且个数恰为维数。由 Leibniz 公式，每个基向量在 n 次未归一化 Bernstein 基中的系数绝对值之和至多 \(\binom{n+d-1}d\)。按此基舍入，函数及 \(\mathcal L\) 像的范数误差均至多
\[
 O(n^3)\binom{n+d-1}{d}\big((J+1)/n\big)^{J+1}.
\]
因为每个单项式都含 \(t^{J+1}h^{J+1}\)，最大值在两端指标处达到最大，导数用 Markov 界。

## 实数调节的代价

在上述 Gram 矩阵取 \(J+1\le i\le J+k+2\)，逆矩阵的范数至多 \(\exp(O(J+k+1))\)。对次数至多 \(k+1\) 的多项式，其在 \([1/4,3/4]\) 上的最大值控制系数范数，代价至多 \(e^{O(k+1)}\)，可在该段做 Chebyshev 展开后逐项用三项递推。由 Markov 界，在该段长度 \(\gg (k+1)^{-2}\) 的一段达到最大模的一半以上，权重至少 \(4^{-2J-1}\)。Rayleigh 商给出断言。故把 A 和 \(C_j\) 的指定实数误差同时校正，像范数只需付出 \(\exp(O(J+k+1))\) 乘最大误差。
[精确计算](verify_gamma_cm_dickmanmanygrid.py) 核对 90 个 Gram 行列式及 1260 个零矩基向量。

## 限制所有幂矩的最优误差

仍假定 \(\gamma=p/q\)，取 \(L>2,\ n=\lfloor k^L\rfloor,\ A=p k!,\ B=q k!\)，令 \(D\mid L_{\lfloor n/2\rfloor}\)。当要求 \(D C_j\) 在 \(0\le j\le k\) 全为整数时，最小像范数记作 \(m_k^*(D)\)。有
\[
 \log m_k^*(D)=
 \log\max\{ k^{-2(L-1)k},\ \Delta_k(D)/D\}+O_L(k),\quad
 \Delta_k(D)=\max_{0\le j\le k}\|(k!/j!)DqG\|_{\mathbb R/\mathbb Z}.
\]
由 \(G_j=C_j(U_*)\) 的递推 \(jG_j=1-G_{j-1},\ G_0=G\)，可知 DB 倍的这些数距整数的最大距离正是 \(\Delta_k\)。故下界由[第二积分笔记](gamma_cm_dickmansecondmoment_zh.md)的一致函数误差和端点整除得到。反过来，把该文 J 改成 \(6k\)，所有矩同时调到最近的格点。用本节的实校正及舍入，代价为 \(e^{O_L(k)}\) 乘最大误差，再加
\(n^3\binom{n+k+1}{k+2}((6k+1)/n)^{6k+1}=\exp(-(5(L-1)+o(1))k\log k)\)，足够得到上界。

当 \(\Delta_k<1/(k+1)\) 时，相邻最近整数都按 j 倍精确转移，故 \(\Delta_k=k!\|DqG\|_{\mathbb R/\mathbb Z}\)。对 \(D=L_{\lfloor c k\log k\rfloor}\)，\(0<c\le1\)，由 E 值度量及 \(k!=k^{k+o(k)}\)，得
\[
 \lim_{k\to\infty}\frac{\log m_k^*(D)}{k\log k}=-c .
\]
这里连下极限也确定了。若 \(c>1\)，则极小值可能受 \(\|DqG\|\) 的异常小值影响。
