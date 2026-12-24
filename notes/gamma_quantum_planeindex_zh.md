# 多阶共同约分的量级

沿用[稳定区间](gamma_quantum_stableplane_zh.md)的记号。记
\(d=N-h(N)\sim N\log4/\log N\)，
\(\Lambda_N=\sum_{j\ge N}H_j\mathbb Z^3\)。则三种阶数选择均有
\[
 \log[\mathbb Z^3:\Lambda_N]
 =2\log M_N-2d\log(N/d)+O(d).
\]
这个指数同时控制两组有理见证的交叉行列式。

## 逐素数计算

写 \(m_j=v_p(M_j)\)。单阶指数为 \(M_N^2\)。由稳定区间的对偶条件，若 \(m_i\) 在该区间最小，则多阶指数的 p 进赋值为 \(m_i+r_p\)。这是因为从 \((a,b,c)\) 到 \((a,b-aT_N,c-aC_i)\) 的行列式为 1。

对 \(p\le 4d\)，每一层 \(p^k\) 的贡献
\(2\lfloor j/p^k\rfloor-\lfloor h(j)/p^k\rfloor\)
与 \((2j-h(j))/p^k\) 的差在 \((-2,1)\) 内。因 \(2j-h(j)\) 递增，故 \(m_N-m_i\le3\lfloor\log_p(3N)\rfloor\)。又 \(0\le m_i-r_p\le\lfloor\log_p(3N)\rfloor\)。用素数计数的 Chebyshev 上界，这些小素数合计损失 \(O(d)\)。

取 \(p>4d\)，故 \(p^2>3N\)。在 \(N\le j<3N\) 内有 \(j-h(j)<4d\)。写 \(k=\lfloor N/p\rfloor\)，则 \(m_j\ge\lfloor j/p\rfloor\ge k\)。取 \(i=N+2d\)，有 \(h(i)\ge N\) 对充分大 N 成立。若 \((h(N),N]\) 中有 p 的倍数 kp，则 \(N-kp<d\)，所以 \(i<(k+1)p\)，\(m_i=k\)，而 \(m_N=k+1\)。若无倍数，则直接取 \(i=N\) 得 \(m_i=k\)。这两种情况里，当 \(m_j=k\) 时，均有
\(\lfloor j/p\rfloor=\lfloor h(j)/p\rfloor=k\)，故 \(C_j-C_i\) 为 p 整数。其余 j 有 \(m_j\ge k+1\)，可吸收调和数差的至多一层分母。于是 \(r_p=k\)。所以大素数损失恰为
\[
 2\sum_{p>4d,\ p\mid N!/h(N)!}\log p .
\]

## 汇总

区间乘积 \(N!/h(N)!\) 的对数为 \(d\log N+O(d)\)。小素数贡献为
\[
 \sum_{p\le4d}\left(\frac d{p-1}+O(\log_p N)\right)\log p
 =d\log d+O(d).
\]
后一等式可将相同的阶乘估计用于 \((4d)!\)，再除以 \(4d\)，得到 \(\sum_{p\le4d}\log p/(p-1)=\log d+O(1)\)。相减即得结论。

## 相邻起点

若第一组有理行 \((a,b,c)\) 属于 \(\Lambda_N^\vee\)，第二组 \((a',b',c')\) 属于 \(\Lambda_{N+1}^\vee\)，两者都属于后一格。整数行 \((0,1,0)\) 也在其中，故
\[
 [\mathbb Z^3:\Lambda_{N+1}]\,(ac'-a'c)\in\mathbb Z .
\]
这比只使用相邻两阶的分母节约对数量 \(2d\log(N/d)+O(d)\)。它降低了迫使两个分数一致的长度门槛。

[整数复核](verify_gamma_quantum_planeindex.py)在三种参数和九个起点上独立求平面格的 Hermite 标准形，27 组指数都等于逐素数计算的乘积。

## 临界参数的第三项

沿用[临界长度](gamma_quantum_endpoint_zh.md)的记号，置 \(a=\log4,\ L=\log N\)。若 \(\gamma\) 无理，则
\[
 \liminf_{N\to\infty}
 \frac{K(N)-N^2 L^2/2-(7a/8-1)N^2L}{N^2\log L}
 \le -7a/8 .
\]
事实上 \(d=aN/L+O(N/L^2)\)，由比较区间阶乘的每个因子与 N、2N 得到。于是
\[
 \log[\mathbb Z^3:\Lambda_{N+1}]
 =2NL+2(a-1)N-2aN\log L/L+O(N/L).
\]
令 \(K=N^2(L^2/2+(7a/8-1)L+c\log L)\) 并向上取整。由于
\[
 \Phi(K)=2\sqrt{2K}\big(1+a/(8\log K)+O((\log K)^{-2})\big),
 \qquad\log K=2L+2\log L+O(1),
\]
展开得
\[
 \Phi(K)=2NL+2(a-1)N+(2c-a/4)N\log L/L+O(N/L).
\]
若 \(c>-7a/8\)，相邻两个区间都无解时，前述整数行列式绝对值至多为
\(\exp(\log[\mathbb Z^3:\Lambda_{N+1}]-\Phi(K)+O(\sqrt N+\log K))\)，故必为零。若最终全无解，恢复的分数将恒等于同一有理数，且趋于 \(\gamma\)，矛盾。
