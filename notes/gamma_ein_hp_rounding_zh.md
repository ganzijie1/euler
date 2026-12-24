# 归一化递推的整数段与最近整数检验

令
\[
 Y_n(Z)=\frac{q_n Z-s_n}{n!},\quad
 G=eE_1(1),\quad Z_c=e(\operatorname{Ein}(1)-c),
\]
其中 \(q_0=1,q_1=2,s_0=0,s_1=1\)，两个序列都满足 \(a_{n+1}=2(n+1)a_n-n^2a_{n-1}\)。由[原文定理 2](https://arxiv.org/pdf/1010.1420#page=12)及其渐近式，
\[
 Y_n(Z)=(Z-G)q_n/n!+Y_n(G),\qquad
 q_n/n!=\exp(2\sqrt n+O(\log n)),\quad
 Y_n(G)=\exp(-2\sqrt n+O(\log n)).
\]
且 \(Z_c-G=e(\gamma-c)\)。

## 有限段的整性

记 \(\Delta a_n=a_{n+1}-a_n\)。归一化递推恰为
\[
 (n+2)\Delta^2Y_n=Y_n .
\]
设整数 \(a_N,\ldots,a_{N+k}\) 满足同一递推。令 \(b_j=\Delta^j a_N\)。取差分得
\[
 (N+j+2)b_{j+2}+jb_{j+1}=b_j,\qquad 0\le j\le k-2.
\]
若 \(2\le k\le\sqrt N\)，写 \(H=\max(|a_N|,|a_{N+1}|)\)，则
\[
 |b_j|\le 2H\sqrt N(2/\sqrt N)^j.
\]
确实初始两项满足，归纳步两个贡献相对于目标分别至多 \(1/4,1/2\)。若 \(N>4\) 且右端在 \(j=k-1\) 时小于 1，则 \(b_{k-1}=b_k=0\)，反向递推得整段全零。

主项也可从另一边验证。任取末端整数对 \(b_{k-1},b_k\) 反推至 \(b_0,b_1\)，再以 \(a_{N+i}=\sum_{j=0}^i\binom ij b_j\) 重建整数段，全部差分条件保证原递推成立。初始值对组成的格在 \(\mathbb Z^2\) 中的指数为
\[
 I=\prod_{j=0}^{k-2}(N+j+2).
\]
这是逐步取行列式得到的。正方形抽屉原理给出非零段 \(H\le\lfloor\sqrt I\rfloor\)。故当 \(k\to\infty,\ k\le\sqrt N\) 时最小非零初始高度的对数为 \((1/2+o(1))k\log N\)。

## 距离到整数的分界

固定 \(\varepsilon>0\)，取 \(k=\lceil(4+\varepsilon)\sqrt N/\log N\rceil\)。若 \(Z\ne G\) 为固定实数，则每个充分大的区间 \([N,N+k]\) 内都有某个 \(n\) 满足
\[
 \|Y_n(Z)\|\ge 1/(4(N+k)).
\]
否则取全部最近整数 \(a_n\)，则 \((n+2)\Delta^2 a_n-a_n\) 为绝对值小于 1 的整数，因为对应三项系数绝对值和为 \(4(n+2)-1\)。于是整段满足递推，而 \(H\le\exp(2\sqrt N+O(\log N))\)。代入上界得到 \(b_{k-1}=b_k=0\)，与 \(Y_N(Z)\) 发散矛盾。

若 \(Z=G\)，距离在整段内均为 \(\exp(-2\sqrt N+O(\log N))\)。故 \(\gamma\) 无理等价于对每个固定有理 \(c\in[0,1]\)，以上最近整数下界在无穷多个区间内成立。还需要排除使最近整数一直为零的那个方向。

## 去除指数积分和有理候选的预选

令 \(B=2^{\lfloor\sqrt N\rfloor}\)，对 \(0\le a\le b\le B\) 取 \(c=a/b\)。写
\[
 Z_{c,m}=\sum_{j=0}^m(H_j-c)/j!,\qquad
 Y_{n,m}(c)=(q_n Z_{c,m}-s_n)/n!.
\]
生成函数恒等式 \(e^z\operatorname{Ein}(z)=\sum H_jz^j/j!\) 由求导后比较系数可见。因为 \(|H_j-c|\le j\) 对 \(j\ge1\) 成立，故余项至多 \(2/m!\)。另有
\[
 Q_n=q_n/n!=\sum_{j=0}^n\binom nj/j!\le\sum_{j\ge0}n^j/(j!)^2\le e^{2\sqrt n}.
\]
可取 \(k=m\) 为满足
\[
 m!>64(N+m)Q_{N+m},\qquad
 4(Q_{N+1}+1)\sqrt N(2/\sqrt N)^{m-1}<1
\]
的最小整数 \(m\ge2\)，并要求 \(m\le\sqrt N\)。两式均可用有理数比较，第二式可平方。对充分大的 \(N\)，存在这样的 \(m\)，并且 \(m\sim4\sqrt N/\log N\)，由 Stirling 估计及 \(Q_n\) 的渐近式立即得到。于是窗口内截断误差小于 \(1/(32(N+m))\)。

记
\[
 R_N=\min_{0\le a\le b\le B}
 \max_{N\le n\le N+m}\|Y_{n,m}(a/b)\|.
\]
若 \(\gamma\) 有理，取 \(c=\gamma\)，对充分大的 \(N\) 有 \(R_N<1/(16(N+m))\)。若 \(\gamma\) 无理，[分母首次改进](gamma_ein_hp_candidate_free_zh.md)给出无穷多平方数 \(N\)，所有候选都有 \(|\gamma-c|\ge1/(4B^2)\)，故
\[
 |Y_N(Z_c)|\ge eQ_N/(4B^2)-|Y_N(G)|\longrightarrow\infty
\]
一致成立。又 \(0<Z_c<1\) 未必成立，所需的初始界可直接由 \(Y_n(Z_c)=e(\gamma-c)Q_n+Y_n(G)\) 得到 \(|Y_n(Z_c)|+1/2\le 2(Q_{N+1}+1)\) 对 \(n=N,N+1\) 成立，因为 \(e\max(\gamma,1-\gamma)<2\)。最近整数段论证于是适用，给出 \(R_N\ge7/(32(N+m))\)。因此
\[
 \gamma\notin\mathbb Q\quad\Longleftrightarrow\quad
 8(N+m)R_N\ge1\ \text{对无穷多个平方数 }N\text{ 成立}.
\]

[整数段核对](verify_gamma_ein_hp_rounding.py)验证 3031 组指数、差分及高度估计，并核对 500 步递推。

## 逐次检验只需找一个区间中的分数

截断时 \(m\) 在整段固定，所以 \(Y_{n,m}(c)\) 本身就满足齐次递推。记 \(A_m=\sum_{j=0}^m H_j/j!,\ B_m'=\sum_{j=0}^m1/j!\)。有
\[
 |A_m-cB_m'|\le\max(A_m,B_m'-A_m)\le
 \max(e\operatorname{Ein}(1),1)< 5/2
\]
对 \(m\ge1\) 成立，其中 \(B_m'-A_m\le1\) 用 \(H_j\ge1\)。为了直接保证前两项界，可使用 \(s_n/q_n\in[0,1]\) 和 \(A_m<5/2,\ B_m'-A_m\le1\)，并把选取 \(m\) 的第二式中的常数 4 加大到 8。该加强不改变渐近长度和前面的等价结论。

此时 \(8(N+m)R_N<1\) 等价于存在分母不超过 \(B\) 的分数落在
\[
 [0,1]\ \cap\
 \bigcap_{n=N}^{N+m}
 \left(\frac{A_m-s_n/q_n-1/(8(N+m)Q_n)}{B_m'},
       \frac{A_m-s_n/q_n+1/(8(N+m)Q_n)}{B_m'}\right).
\]
因为最近整数段的初始高度至多 \(4(Q_{N+1}+1)\)，必为零段。反向直接代入即可。该交集长度至多 \(1/(4(N+m)Q_N)\)，对充分大 \(N\) 小于 \(1/B^2\)，至多有一个候选。若区间落在 \((0,1)\) 内，只需计算中点在给定分母范围的最佳逼近并与半径比较。若连续平方数 \(N=l^2,(l+1)^2\) 均有候选，则两分数在充分大时相同，因为二者离 \(\gamma\) 分别为 \(O(\exp(-2l+O(\log l)))\)，而不同分数的间距至少为 \(2^{-2l-1}\)。

## 区间嵌套

令 \(T=N+m\)。上节开区间的中心从第 \(n\) 项到第 \(n+1\) 项的位移绝对值为
\[
 \frac{(n!)^2}{B_m' q_nq_{n+1}}=\frac{1}{B_m'(n+1)Q_n Q_{n+1}},
\]
半径的下降量为 \((Q_{n+1}-Q_n)/(8TB_m'Q_n Q_{n+1})\)。由二项式展开
\[
 Q_{n+1}-Q_n=\sum_{j=0}^{n}\binom nj/(j+1)!\ge1+n/2 .
\]
故当 \(N\ge32,\ m\le\sqrt N\) 时，\((n+1)(Q_{n+1}-Q_n)>8T\)。所以各区间逐次嵌套，最后一个就是交集。等价检验为
\[
 \min_{0\le a\le b\le B}
 \left|\frac{A_m-s_T/q_T}{B_m'}-\frac ab\right|
 \ \ge\ \frac1{8TB_m'Q_T}.
\]
这条单点检验使用绝对值。若用最近整数距离，则仍需要整段以排除非零整数。

[有理区间计算](verify_gamma_ein_hp_interval.py)取 \(N=2500,4096,6400,10000,16384\)，采用常数 8，分别得到 \(m=40,48,56,66,79\)。五个区间均不含分母至多 \(2^{\sqrt N}\) 的有理数。
