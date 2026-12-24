# 用零和差商单独修正素数分母

设 \(17/30<\theta<1,\ 1/2<\alpha<1\)，并取
\[
 \log(1/\alpha)<\lambda<\frac{1-\theta}{2-\theta}.
\]
令 \(J=\lfloor N^\theta\rfloor\)。对充分大的 \(N\)，存在整数 \(S>0,A,b_p\)，使
\[
 0<S\gamma-A+\sum_{p\le N^\alpha}b_p\log p
 \le \exp\{(-(1-\theta)+(2-\theta)\lambda+o(1))J\log N\}.
\]
可取 \(\theta=0.57,\alpha=0.75,\lambda=0.29\)，右端小于 \(e^{-0.015J\log N}\)。

## 基本列

置 \(d=\lceil\lambda J\rceil\)。取 \(h=(1-\lambda+o(1))J\)，\(h\le J-d\)。在长度为 \(J\) 的整数区间 \([u,u+J]\)，\(u\asymp N\)，选 \(h+1\) 或 \(h+2\) 个 \(N^\alpha\) 光滑节点组成 \(T\)。由 [Younis 定理 1.1](https://arxiv.org/pdf/2409.05761#page=2) 与[前文](gamma_jacobi_younis_zh.md)的密度估计，两种选择都有足够节点。置
\[
 c_s=\frac{J!}{h!}\frac{s(s+1)\cdots(s+h-1)}{\prod_{r\in T,\ r\ne s}(r-s)},\quad s\in T.
\]
各项为整数，因为节点差的乘积整除 \((s-u)!(u+J-s)!\)，分子中的升阶乘含 \(h!\)。记
\(S_T=\sum c_s,\ A_T=\sum c_sH_{s-1}\)。按[差商表示](gamma_positive_density_zh.md)，两种选择依次给出 \(S_T=(-1)^h J!/h!\) 和 0，且
\[
 E_T=S_T\gamma-A_T+\sum c_s\log s>0.
\]
还可直接由 \(\omega_n(y)\le1/(\pi^2(n+1)y)\) 与正 Mellin 变换在零点的值，取 \(n=\max T-1\)，得
\[
 E_T\le\frac{J!}{h!}\frac{(h-1)!}{\pi^2\prod_{s\in T}s}
 \le\exp\{(\theta-1+\lambda+o(1))J\log N\}.
\]
主项取 \(u=N-J+1\)，\(h\) 为不超过 \(J-d\) 的最大偶数，使用 \(h+1\) 个节点。

## 修正单个素数

对 \(2J<p\le N\) 的素数，取 \(t=p\lfloor N/p\rfloor>N/2\)。在 \(J-d-N^\xi\le h\le J-d\) 中选一个整数使 \(u=t-h\) 为 \(N^\alpha\) 光滑数，这里 \(17/30<\xi<\theta\)。再用一次 Younis 定理即可。选 \(h+2\) 个节点，包括最左端 \(u\)。

对任一素数 \(q>2J\)，若区间 \([u,u+J-1]\) 中没有 \(q\) 的倍数，则 \(qA_T\equiv0\bmod q\)，因为全部 \(qH_{s-1}\) 相同且 \(S_T=0\)。否则设唯一倍数为 \(v\)，有
\[
 q A_T\equiv -(v/q)^{-1}\sum_{s\le v}c_s\bmod q .
\]
若 \(v<t\)，则每个参与求和的升阶乘均含 \(v\)，故此式为零。若 \(v=t\)，除 \(s=u\) 外仍含 \(t\)，而 \(c_u\) 是 \(p\) 进单位，故 \(pA_T\not\equiv0\bmod p\)。这里用 \(q^2>N+J\) 且所有节点差均小于 \(q\)。

剩余可能贡献分母的倍数为 \(t+1,\ldots,t+J-h-1\)。令 \(r=J-h\)，将此列乘 \(\binom{t+r}r\)。这同时消去后面全部 \(q>2J\) 的分母，且保持 \(p\) 处非零。乘数对数至多
\[
 (\lambda(1-\theta)+o(1))J\log N .
\]
逐个选 \(0,\ldots,p-1\) 中的倍数加到主项，最终乘全部 \(q\le2J\) 在 \(\operatorname{lcm}(1,\ldots,N+J)\) 中的完整素数幂之积，额外对数成本 \(O(J)\)。每个修正列的权重和为零，所有误差同号，即得结论。

