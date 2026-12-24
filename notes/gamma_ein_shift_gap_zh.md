# 指数高度下的支撑空隙与原始权重下界

沿用[局部联立](gamma_ein_shift_height_zh.md)。若 \(\log H\le Cm\)，则存在只依赖 C 的正整数 J 和常数 A，使充分大的 m 有
\[
 c_j=0\quad(J\le j\le m-A m/\log m).
\]
因此 \(T=-\sum_{j=1}^m c_j/j\) 的最简分母对数为
\(O_C(m\log\log m/\log m)\)，由[窗口最小公倍数](gamma_ein_shift_first_zh.md)可见。

## 空隙证明

取第一个 \(j\ge J\) 且 \(c_j\ne0\) 的下标。局部联立只需 j 在其模 \(p-1\) 剩余类里是首个正次非零下标，因为 \(Y+Y^p/p\) 的各幂只占一个剩余类。可略去满足 \(p-1\mid j-i\) 的素数，其中 \(1\le i<J\)。当 \(p>j\) 时没有这样的素数，其他情形至多有 \(O_J(\sqrt m)\) 个，由因子配对计数得到。

若 \(j\le\sqrt m\)，选固定大整数 \(J\ge4\)，取 \(2m/J<p<m/2\)。充分大的 m 有 \(p>j\)，并且 \(h=\lfloor(\lfloor(m-j)/(p-1)\rfloor+1)/2\rfloor\) 满足 \(2h-1\le j\)。故
\[
 \log |c_j|\ge\sum h\log p
 \ge \tfrac12 m\log(J/4)-O(m)
\]
其中 O 的常数可独立于固定的 J 选取（充分大的 m 可依赖 J）。取 J 足够大即矛盾。

若 \(j>\sqrt m\)，设 \(D=m-j+1\ge A m/\log m\)。沿用局部联立求和，取 \(\delta=1/8\)，则 \(j>3m^{1/2-\delta}\)，例外素数的乘积估计仍成立。新略去的剩余类碰撞素数贡献至多 \(O_J(m^{1-\delta}\log m)=o(m)\)。因此
\(\log|c_j|\ge(1/8+o(1))D\log m-o(m)\)，取 \(A>8C+1\) 即矛盾。

## 实区间模长

设 \(S=\{i:c_i\ne0\}\)，包括可能的常数项，\(s=|S|\)。在 \(L^2[0,1]\) 中单项式的 Gram 矩阵是 \((1/(i+j+1))_{i,j\in S}\)。取其逆矩阵的对角元，由 Cauchy 行列式或正交投影可得
\[
 |c_j|\le\|F\|_2\sqrt{2j+1}
 \prod_{i\in S,\ i\ne j}\frac{i+j+1}{|i-j|}.
\]
由于每个距离至多出现两次，乘积至多
\((2m+1)^{s-1}/(\lfloor(s-1)/2\rfloor!\lceil(s-1)/2\rceil!)\)。
不加限制时放大因子为 \(\exp(O(m))\)，有上述空隙时为 \(\exp(o(m))\)。

设 \(N=O(m^2),\ B\ne0,\ E\le e^{-\lambda m}\)。则
\[
 \liminf\frac{\log\|F\|_{L^1[0,1]}}m\ge\min(1,\lambda/8).
\]
否则取违背此界的子列。半高区间估计使 \(\|F\|_2\ll(m+1)^2\|F\|_1\)。先用粗放大因子得到 \(\log H=O(m)\)，再用空隙和精细因子得到
\(\log H\le\log\|F\|_1+o(m)\)，与指数高度下界矛盾。

由 \(\|F\|_1\le\sum|v_j|\) 和
\(\|F\|_1\le E+\int_0^1|P(e^{-t})|dt\le E+\sum_x|u_x|/x\)，两组原始权重各自的绝对值之和也满足相同的指数下界。这里约束了同号余项的代价，允许有大量抵消的带符号积分仍待研究。
