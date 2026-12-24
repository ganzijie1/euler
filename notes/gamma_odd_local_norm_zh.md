# 保持全部矩时尾部对数的最小代价

沿用[逐项清分母](gamma_odd_local_zh.md)的坐标 \(c_i\)。对 \(i\ge2\) 写
\[
 h_i=(2i-1)\log(i/(i-1))-2
 =2\sum_{k\ge1}\frac{(2i-1)^{-2k}}{2k+1}>0 .
\]
有 \(h_i\sim1/(6i^2)\)。对有限支撑的整数序列 \(v\) 仅使用 \(i>J\ge1\) 的坐标，记
\[
 L(v)=\sum_i(2+h_i)v_i,\qquad H(v)=\sum_i h_i|v_i|.
\]

**尾部公式。** 固定正整数 \(m,J\)、正有理数 \(r\)，给定整数 \(b_0,\ldots,b_{m-1}\)。在满足
\[
 L(v)=\log r,\qquad \sum_i v_i\binom{i-1}j=b_j\quad(0\le j<m)
\]
的整序列中，
\[
 \inf H(v)=|\log r-2b_0|.
\]
下界由三角不等式给出。下面分开实现各类约束。支撑上限可随目标精度变化。

## 任意对数的零矩表示

先证对每个正有理数 \(u\)，都能使全部指定阶数的矩为零，且 \(L(v)=\log u,\ H(v)\le C_m|\log u|\)。取[直接公式](gamma_odd_local_lift_zh.md)中的 \(D_n\)，有 \(H(D_n)\ll1/n\)，\(L(D_n)=\log(n/(n-1))\)。设 \(u=a/b>1\)，取整数 \(T>J\)，令
\[
 V(t)=\sum_{n=bt+1}^{at}D_n,\qquad
 v=\sum_{s=1}^{m+2}(-1)^{s-1}\binom{m+2}s V(sT).
\]
每个 \(V(t)\) 都有同一对数，且 \(H(V(t))\ll\log(a/b)\)。其第 \(j\) 个矩为 \(t\) 的次数至多 \(j+2\) 的多项式，在零处取零，故差分组合把矩全部消去。对 \(u<1\) 反号即可，\(u=1\) 用零向量。

## 固定高阶矩的代价趋于零

若所需第零矩为零，先在 \(1,\ldots,m\) 上用单位三角矩阵取整向量 \(z\) 实现所有所需的矩。将其向右平移 \(sT\)，按 \((-1)^{s-1}\binom ms\) 对 \(1\le s\le m\) 作组合。由于平移后各矩为次数低于 \(m\) 的平移量多项式，该组合 \(z_T\) 保持各矩，且 \(H(z_T)=O_{z,m}(T^{-2})\)。其对数因第零矩为零而绝对值不超过 \(H(z_T)\)。用上节消掉该对数，可在全部指定矩不变时令对数为零且代价任意小。

## 匹配实数差额

置 \(\rho=\log r-2b_0\)，取大整数 \(n>J\)，取最接近 \(\rho/h_n\) 的整数 \(k\)。再取 \(M>n\) 充分大使 \(|b_0-k|h_M\le h_n\)。用
\[
 v_0=k e_n+(b_0-k)e_M
\]
得到第零矩 \(b_0\)，且 \(H(v_0)\le|\rho|+2h_n\)，\(|\log r-L(v_0)|\le2h_n\)。后一个差仍是正有理数的对数。用第一步校正该对数，再用第二步校正全部剩余矩。固定 \(m\) 令 \(n\to\infty\)，得证。

## 对欧拉常数的含义

由伸缩求和
\[
 \sum_{i=2}^\infty \frac{h_i}{2i-1}=2-\log4-\gamma,
 \qquad
 E=A-S\gamma=\sum_{i=2}^\infty h_i\left(\frac{S}{2i-1}-c_i\right)
\]
其中第二式要求对数消去，且 \(c_1=S,\ A=2\sum c_i\)。设 \(\mathcal C\) 为满足这些条件和所有指定插值条件的有限整序列，\(A\in 2^{b_m}\mathbb Z\)。写
\[
 \mathcal N(c)=\sum_{i=2}^\infty h_i\left|\frac{S}{2i-1}-c_i\right|.
\]
令 \(d_i\) 是 \(S/(2i-1)\) 的最近整数，\(R=\sum_{i\ge2}h_i|S/(2i-1)-d_i|\)。则
\[
 |E|\le\inf_{\mathcal C}\mathcal N(c)\le |E|+2R.
\]
确实固定前 \(J\) 项为 \(S,d_2,\ldots,d_J\)，尾部各矩目标均为整数，且对数目标仍是正有理数的对数。由尾部公式，尾部 \(\sum h_i|c_i|\) 可任意接近
\[
 \left|(2-\log4)S-A-\sum_{i=2}^J h_i d_i\right|.
\]
上式至多为 \(|E|+R+|S|\sum_{i>J} h_i/(2i-1)\)。再补上尾部的理想系数并令 \(J\to\infty\) 即得上界。若 \(S\) 被前 \(k\) 个正奇数全部整除，则 \(R=O(1/k)\)。

因此仅凭高阶矩条件无法推出这类绝对和必然很大。尾部公式的最优代价仍取决于实数差额。它没有提供使 \(A-S\gamma\) 足够小的整数对。

## 在总权重的一个剩余类上取下确界

置 \(Q=2^{b_m}\)。令 \(\lambda_m\) 是 \(S\equiv1\bmod Q,\ A\in Q\mathbb Z\) 时所有可行序列的 \(\mathcal N(c)\) 的下确界。其定义只用整数、实对数及收敛级数。则
\[
 \lambda_m=
 \begin{cases}
 0\quad\text{对每个 }m,&\gamma\notin\mathbb Q,\\
 \gamma\quad\text{对充分大的 }m,&\gamma\in\mathbb Q .
 \end{cases}
\]
若 \(\gamma\) 无理，固定任意 \(k\)，令 \(D\) 为前 \(k\) 个奇数的最小公倍数。选择 \(S\equiv0\bmod D,\ S\equiv1\bmod Q\)，在这一等差数列上 \(S\gamma/Q\) 的小数部分稠密，故可使 \(|E|<1/k\)。由上界令 \(k\) 趋于无穷得零。

若 \(\gamma=a/b\) 为既约分数且 \(Q>2a\)，则 \(bE\equiv-a\bmod Q\)，故 \(|E|\ge\gamma\)。另一方面取 \(S=1,\ A=0\)，有 \(E=-\gamma\)。对 \(2\le i\le J\) 选 \(c_i=\lceil S/(2i-1)\rceil\)。每项带符号误差均非正，部分绝对和 \(R_J\le\sum_{i\ge2} h_i<\gamma\)。最后一个严格界由
\(h_i\le 2/[3((2i-1)^2-1)]=1/[6i(i-1)]\) 得到。尾部公式给其余代价至多 \(\gamma-R_J+2|S|\sum_{i>J}h_i/(2i-1)\) 加任意小量。令 \(J\to\infty\) 即得。

