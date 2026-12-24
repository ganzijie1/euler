# 随素数个数增长的线性消失阶

取 \(q_1,\ldots,q_s\) 为互异正整数，\(L\) 是其公倍数。置 \(f_i(T)=h(T/q_i)\)，\(h\) 如[正测度表示](gamma_floor_ein_project_zero_zh.md)。对不全为零的多项式 \(R_0,\ldots,R_s\)，次数至多 \(D\)，有
\[
 \operatorname{ord}_{1/T}\left(R_0+\sum_i R_i\widehat f_i\right)
 \le 20(s+1)^2(D+L+1).
\]

## 使用平移行列式

记括号内为 \(G\)，只须考虑正消失阶的情形。取 \(R_1,\ldots,R_s\) 在常数域上的一组基 \(A_1,\ldots,A_t\)。以 \(A_1,\ldots,A_t,G\) 为列，用 \(T+jL\) 处的值形成方阵，\(0\le j\le t\)，记行列式为 \(W\)。这些 Laurent 级数在常数域上线性无关，因为 \(G\) 非零且只含负次项。形式非零性来自[互异半径](gamma_orbit_harmonic_poly_zh.md)。

因此 \(W\ne0\)。确实通过常数列变换使最高幂指数两两不同，再作行差分把平移换成各阶前向差分。若某列最高次为 \(aT^m\)，则第 \(j\) 阶差分中 \(T^{m-j}\) 的系数为 \(a L^j m(m-1)\cdots(m-j+1)\)。取行列式后最高项系数包含非零的 Vandermonde 因子。同时由原式有 \(\operatorname{ord}W\ge\operatorname{ord}G-tD\)。

## 化成有限个对数

从末列减去其余各列的线性组合，系数允许用 \(\widehat f_i(T)\)。这一步将移位后的每个 \(\widehat f_i(T+jL)\) 换成它与 \(\widehat f_i(T)\) 的差。由[平移公式](gamma_orbit_harmonic_zero_zh.md)，差为 \(\log(1+jL/T)\) 加上只有单极点的真有理函数，极点在 \(0,-1,\ldots,-tL\) 内。乘以 \(\prod_{a=0}^{tL}(T+a)\)，所得
\[
 U=B_0+\sum_{j=1}^t B_j\log(1+jL/T),\qquad
 \deg B_j\le M=(t+1)D+tL+1 .
\]
若 \(U\) 有正消失阶，求 \(M+1\) 次导数得到非零有理函数，只可能在 \(0,-L,\ldots,-tL\) 处有至多 \(M+1\) 阶的极点。故 \(\operatorname{ord}U\le(t+1)(M+1)\)。若其消失阶非正，该界也成立。加上 \(tL+1+tD\) 即得所述上界。
