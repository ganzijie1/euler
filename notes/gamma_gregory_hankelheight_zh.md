# 连续 N 个积分为整数时首项系数的下界

令 \(a_j=g_j/j=\int t^{j-1}\,d\nu(t)\)。任取非零整数多项式 \(P(t)=\sum_{j=0}^m c_jt^j\)，次数为 m，若
\[
 \int t^iP(t)d\nu(t)\in\mathbb Z,\qquad 0\le i<N,
\]
则对 \(m\le N^2\) 有绝对常数 C 使
\[
 \log|c_m|\ge N\log N-CN.
\]
对 \(m\le N^A\) 也成立，常数可依赖固定的 A。

## 反转与留数

对 \(p\le N\) 写 \(r=p^{-1/(p-1)},\ E(z)=z^mP(1/z)\)，令 \(M=\|E\|_r\) 为 Gauss 范数，取 \(U\) 为 \(EV\) 至 m 次截断，\(V=\sum a_jz^j\)。设 \(M>r^N\)，否则下界已够。任意 k 次系数有
\[
 |[z^k]U|_p r^k\le kM.
\]
这是因为逐项用 \(|a_j|_p r^j\le j\)，故 \(\|U\|_r\le (m+1)M\)。这里不能再乘 \(r^j\)，因为在估计 \(a_j\) 时已计入这一因子。

置 \(L=-\log(1-z)\)，由[圆环留数](gamma_gregory_movingbranch_zh.md)得
\[
 M^2\le\|R\|_r,\qquad R=(L/z-1)E^2-L(U'E-UE').
\]
另一方面 \(R=L((EV-U)'E-(EV-U)E')\)。因为 \(EV-U\) 从 \(m+1\) 至 \(m+N\) 的系数按假设均为整数，R 截至 \(m+N\) 的加权系数至多为 \(M r^{m+1}\)。

对更高次项，把 R 写成
\[
 R=((L/z-1)E)E-((L/z)E)(zU')+((L/z)zE')U .
\]
每个括号外的因子次数至多 m，故括号至少贡献 \(N+1\) 次。各括号的 h 次系数模长均至多 \(h+1\)，因为 E 与 \(zE'\) 为整数多项式。故高次加权系数至多 \(C N(m+1) r^N M\)。结合留数下界得到
\[
 |c_m|_p\le M\le C N(m+1)r^N .
\]
对 \(p\le N\) 取对数求和即得结论。对靠近首项的非零系数也有 \(\log|c_{m-j}|\ge (N-j)\log N-O(N)\)（\(0\le j<N\)）。

## 矩形矩阵

对 N 行 K 列的 \((a_{i+j+1})\)，全体子式的共同分母 D 等于整数列在矩阵下映到整数列的解格指数。先设 \(K\le N\)，按首项系数投影逐次降次，上述下界给出
\[
 \log D\ge KN\log N-O(KN).
\]
转置后两者可交换。按[子式上界](gamma_gregory_minors_zh.md)的同一计算，每项下标之和至多 KN，误差项用 \(\min(K,N)\) 计，得到
\[
 \log D=KN\log(\max(K,N))+O(KN).
\]
这也给出方阵主项的另一证明。

## 更大的辅助次数

任意 m 都可以取
\[
 Y=\max\left(2,\frac{N\log(2N)}{\log(2N(m+1))}\right).
\]
若 \(Y\le\sqrt N\)，仍可直接按素数求和得
\[
 \log |c_m|\ge N\log Y-O(N)-O(\pi(Y)\log(2N(m+1))).
\]
为得到统一简式，改取 \(Z=N/\log(2N(m+1))\)。对 \(Z\ge2\) 只用 \(p\le Z\)，误差至多 \(O(N)\)。因此对任意 m 均有
\[
 \log|c_m|\ge N\log N-N\log\log(2N(m+1))-O(N).
\]
当 \(\log(m+1)=N^{o(1)}\) 时仍保留相同主项。

## 小范数与连续整矩同时成立的次数

记 \(m_N\) 为存在非零整系数 P，前 N 个积分均为整数且 \(\max_{[0,1]}|P|<1\) 的最小次数。此时积分均为零。则
\[
 \frac{1}{\log4}\le\liminf\frac{m_N}{N\log N}\le
 \limsup\frac{m_N}{N\log N}\le\frac1{\log2}.
\]
下界由首项系数估计及区间 Chebyshev 极值性质得到。上界取 \(m=\lceil c N\log N\rceil,\ c>1/\log2\)。令 K 为 \(m+1\) 列的解格，指数为 D。在整系数多项式基 \(B_j=t^{\lfloor j/2\rfloor}(1-t)^{\lceil j/2\rceil}\) 下取坐标从零至 \(\lfloor 2^j/(8(m+1))\rfloor\) 的整数点，点数的对数至少
\[
 \tfrac12 m^2\log2-O(m\log m).
\]
这个直接计数只给出常数 \(2/\log2\)。要得到所述上界，改取整系数单项式坐标中的实凸体 \(\{\|P\|_\infty\le1/2\}\)。它包含由移位 Chebyshev 多项式 \(T_j(2t-1)\) 在各系数绝对值至多 \(1/(2(m+1))\) 时生成的平行多面体，其体积对数为
\[
 \sum_{j=1}^m(2j-1)\log 2-(m+1)\log(m+1)
 =m^2\log 2-O(m\log m).
\]
而 \(\log D=N(m+1)\log(m+1)+O(Nm)\)。故体积超过 \(2^{m+1}D\)。由 Minkowski 凸体定理即得。
