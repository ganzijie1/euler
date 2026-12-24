# 整除条件下的临界值可以取到吗

以下始终假设 \(b\ne0,\ a+b\gamma=0\)。沿用[整除性与半阶增长](gamma_quantum_adeltau_zh.md)中的 \(m_n,r,\delta_p,R,M_n\)。记
\[
 \lambda_n=\log(R^n/M_n)=\sum_p\{n\delta_p\}\log p .
\]
即使 \(R\) 相同，能否取到 \(\tau=4\sqrt{rR}\) 也取决于整除条件在各素数之间的分配。

## 所有斜率均为整数

这时 \(R\) 为正整数，\(M_n=R^n\)。令 \(\widetilde H(x)=H(x/R)\)，其 Taylor 矩除以 \((2^n-1)^{r-1}\) 后均为整数，增长常数为 \(\tau/\sqrt R\)。把 G 和 F 的自变量也换为 \(x/R\)，F 的对数周期和只发生平移，仍实解析、非恒定且 Fourier 系数指数衰减。[严格分界证明](gamma_quantum_type_zh.md)逐字适用。因此等号不成立。

## 取整损失超过任意对数尺度

若 \(\lambda_n/\log(n+1)\to\infty\)，则等号成立。甚至可同时要求 w 光滑，在两个端点各阶导数均为零。这里容许支撑接触端点。

取 \(T=4rR,\ D=T/2\)。用[区间构造](gamma_quantum_interval_zh.md)的初始权重及调整式
\[
 w(t)=w_0(t)+q(t/2)/2-q(t).
\]
构造第 n 个调整函数时，取 \(\epsilon_n=D/(8n)\)，在 \([2\epsilon_n,D-2\epsilon_n]\) 上用同一余弦测度，并与固定光滑概率密度按 \(\epsilon_n\) 缩放至 \((-\epsilon_n,\epsilon_n)\) 后卷积。所得 \(Q_n\) 的 k 阶导数一致范数为 \(O_{D,k}(n^{k+1})\)。低于 n 的矩为零，n 次矩为
\[
 2(D/4)^n(1-1/(2n))^n\ge(D/4)^n .
\]
逐次舍入 \(m_n\) 至 \(M_n\mathbb Z\)，所需系数满足
\[
 |c_n|\le \frac{M_n(2^n-1)^{r-2}}{2(D/4)^n}
 \le e^{-\lambda_n}.
\]
因此 \(\sum c_n Q_n\) 连同任意固定阶导数都一致收敛，向区间外延拓为零仍光滑。伸缩差保持质量和全部所需 Mellin 值。反复使用贝塞尔微分方程可得 H 在正无穷远快于任何负幂衰减。于是 \(\tau\le 2\sqrt T\)，原行列式下界给出等号。

## 相同 R 的两组数据

固定 \(R=2\)。先取 \(\delta_2=1\)，其他为零，等号不成立。再按递增次序列出奇素数 \(p_j\)，取
\[
 \delta_{p_j}=\frac{\log2}{4j^2\log p_j},\qquad
 \delta_2=1-\sum_{j\ge1}\frac1{4j^2}>0 .
\]
仍有 \(R=2\)。对 \(j>\sqrt n\) 有 \(n\delta_{p_j}<1\)，故
\[
 \lambda_n\ge\frac{n\log2}{4}\sum_{j>\sqrt n}j^{-2}\gg\sqrt n .
\]
第二组在所有素数处均要求正斜率，等号成立。

这个结果说明，若要由极限整除速率和临界增长推出矛盾，还需要控制逐项的取整损失。上述构造以零积分为前提，没有断定 \(\gamma\) 有理或无理。
