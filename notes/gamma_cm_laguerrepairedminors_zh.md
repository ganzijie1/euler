# Laguerre 相邻行的两个子式

采用[正矩公式](gamma_positive_laguerre_zh.md)中的 \(p_n\) 及[阶乘同余](gamma_gompertz_congruence_zh.md)中的 \(Q_n,P_n,R_n\)，注意大小写。置
\[
 N=n+2,\quad D=(N!)^2,\quad
 (W_N,U_N)=\frac{D}{(n!)^2}
 \left[p_n(Q_{n+1},P_{n+1})-p_{n+1}(Q_n,P_n)\right].
\]
这两个数都是整数。取初值 \((W_i,U_i)=(1,1)\) 对 \(i=0,1\)。直接在 n=0 代入，再用 p 的非齐次递推，得到
\[
 (W_N,U_N)=N^2(W_{N-1},U_{N-1})-(N-1)^2(Q_{N-2},P_{N-2}) .
\]

## 同时逼近

记 \(G=eE_1(1)\)。用 \(p_n=\operatorname{Ein}(1)Q_n-P_n/e+C_n\) 及
\(Q_nP_{n+1}-Q_{n+1}P_n=(n!)^2\)，得
\[
 \frac{(W_N,U_N)}D=(e^{-1},\operatorname{Ein}(1))+
 \frac{C_n(Q_{n+1},P_{n+1})-C_{n+1}(Q_n,P_n)}{(n!)^2}.
\]
最大误差为 \(\exp(2\sqrt n+O(\log n))/n!\)。这里 \(C_n\sim n^{-4}\)，且 \(Q_{n+1}/Q_n\sim n\)。再取线性组合得
\[
 \frac{GW_N-U_N}D+\gamma=
 \frac{C_nR_{n+1}-C_{n+1}R_n}{(n!)^2}
 =\frac{\exp(-2\sqrt n+O(\log n))}{n!}
\]
对充分大 n 成立，因 \(R_{n+1}/R_n\sim n\)。该式仍含未知数 G。

## 任意模数的约分判据

取 \(2\le m\le N,\ r=N\bmod m\)，则
\[
 W_N\equiv W_r,\qquad U_N\equiv P_m W_r\pmod m .
\]
证明利用 \(Q_m\equiv1\pmod m\)，这由 \(\binom mk^2 k!\) 在 \(k\ge1\) 时有因子 m 得到。两列在下标 m 的递推给出
\((W_m,U_m)\equiv(Q_m,P_m)\)；在下标 \(m+1\) 仍为该向量。又
\((Q_{m+1},P_{m+1})\equiv2(Q_m,P_m)\)，故从 m 开始的 Q、P 序列模 m 分别是从 0 开始的 Q 及其 \(P_m\) 倍。代回 W、U 递推即得。

因此 \(m\mid\gcd(D,W_N,U_N)\) 等价于 \(m\mid W_r\)。特别地任何整除 \(N(N-1)\) 的素数都不能约掉。这里 m 的上界不能随意省略。例如 \(N=5\) 时 \(9\mid W_5\)，但 \(9\nmid U_5\)。

由[有理系数 E 值的同时逼近界](gamma_cm_projectmeasure_zh.md)，共同约分因子至多 \(D^{2/3+o(1)}\)，因为约分后的分母 B 满足 \(B^{-3/2-\epsilon}\ll D^{-1/2+o(1)}\)。这一限制无条件成立，尚不足以排除 \(\gamma\) 有理。
