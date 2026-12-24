# 相邻短区间的公因子与有理点的伽马值

固定 \(m\ge1\)。对 \(j=0,\ldots,m-1\)，以 \(a_j=N^2+jN\) 为起点，写
\[
 R_{j,N}=\frac{\operatorname{den}(H_{a_j+N}-H_{a_j})}{\binom{a_j+N}N}
 =\frac{A_{j,N}}{B_{j,N}}
\]
为既约分数。则有
\[
 L_m=\lim_{N\to\infty}\frac1N\log\gcd_{0\le j<m} A_{j,N}
 =\gamma+m\log\Gamma(1+1/m).
\]

## 相邻区间的重合

固定 \(\rho>0\)，对 \(\rho N\le p\le N\)，除[约分损失](gamma_interval_loss_zh.md)涉及的总对数 \(o(N)\) 的素数外，令 \(\theta=\{N^2/p\},\ y=\{N/p\}\)。由[素数幂计数](gamma_interval_radical_zh.md)，\(p\) 在第 \(j\) 个分子中出现，当且仅当
\(\lfloor\theta+(j+1)y\rfloor=\lfloor\theta+jy\rfloor\)。
故全部出现等价于 \(\theta+my<1\)。由[倒数相位分布](gamma_interval_diagonal_zh.md)，按 \(p/N\) 分段并令 \(\rho\downarrow0\)，得
\[
 L_m=\int_0^1(1-m\{1/t\})_+\,dt
 =\sum_{k=1}^\infty\int_0^{1/m}\frac{1-mx}{(k+x)^2}\,dx.
\]
内积分为 \(1/k-m\log(1+1/(mk))\)。由 Weierstrass 乘积得到开头的式子。特别是
\[
 L_1=\gamma,\qquad L_2=\gamma+\log(\pi/4),\qquad
 L_m=\frac{\pi^2}{12m}+O(m^{-2}).
\]

## 同时缺失

若统计全部 \(m\) 次都没有出现的素数对数权重除以 \(N\)，对应积分为
\[
 K_m=\int_0^1(1-m(1-\{1/t\}))_+\,dt
 =m\log\Gamma(2-1/m)+1-\gamma .
\]
事实上在 \(1/t=k-x,\ k\ge2,\ 0\le x\le1/m\) 上积分得到 \(-1/k-m\log(1-1/(mk))\)，再用 Weierstrass 乘积。于是对 \(m\ge2\)，由反射公式
\[
 L_m+K_m=1+m\log\left(\frac{\pi(m-1)}{m^2\sin(\pi/m)}\right).
\]
这些公式给出公因数中 \(\gamma\) 项和伽马函数项的精确系数。

## 允许部分缺失

记 \(0\le k\le m\)，让 \(v_p\) 是第 \(p\) 个素数位置在上述 \(m\) 个分子中出现的次数。将每个 \(p\le N\) 的权重改成 \((v_p-m+k)_+\)。由于不发生进位的次数为 \(m-\lfloor\theta+my\rfloor\)，对 \(\theta\) 取平均后得到 \((k-my)_+\)。于是
\[
 \lim_{N\to\infty}\frac1N\sum_{p\le N}(v_p-m+k)_+\log p
 = k\gamma+m\log\Gamma(1+k/m).
\]
证明与单次计数完全相同。上文的全部缺失也只统计 \(p\le N\)。例如 \(L_2-K_2=2\gamma-1\)，这一组合消去了伽马函数。

[整数核算](../check_gamma_interval_chain.py)逐项计算 24 个归一化分子，检查它们在每个素数幂上的支持限制。对 \(N=20000\)，前 \(1,2,3,4\) 个分子的公因数对数除以 \(N\) 依次约为 0.585467、0.347705、0.241823、0.187366。对应的极限依次约为 0.577216、0.335651、0.237641、0.184128。
