# 小误差的对偶关系

在[统一取整](gamma_cubic_uniform_zh.md)的下标区间内，设 \(f\) 是取值于 \(\mathbb R/\mathbb Z\) 的完全加性函数，\(b,\lambda\) 为实数，且
\[
 \|b+f(n)+\lambda U(n)\|_{\mathbb R/\mathbb Z}
 \le \eta,\qquad 0<\eta\le R^{-1.95}.
\]
记 \(D=2L_{2R}\)。则存在实数 \(t\equiv\lambda\bmod D\)，满足
\[
 |t|\ll R^2\eta,\quad
 \|b+t\gamma\|\ll\eta\log R,\quad
 \|f(n)+t\log n\|\ll \eta\log R\quad(1\le n\le2R).
\]

## 证明

任意 \(r\in D^{-1}\mathbb Z\) 可由总和与对数均为零的整数向量实现 \(U\) 投影，系数绝对值之和为 \(O(R^2|r|+R^{1.94})\)。事实上先取 \(e_N-2e_{2N}+e_{4N}\) 的整数倍，其中 \(N=\lceil R/4\rceil\)，使余量为 \(O(R^{-2})\)，再用统一取整。故
\[
 \|\lambda r\|\le C\eta(R^2|r|+R^{1.94}).
\]
对 \(1\le j\le K=\lfloor D/(8C\eta R^2)\rfloor\)，取 \(r=j/D\) 得 \(\|j\lambda/D\|\le1/4\)。若取 \(\lambda/D\) 的中心代表 \(\theta\)，则 \(|\theta|\le1/(4K)\)。否则存在首个绝对值超过 \(1/4\) 的倍数，其绝对值至多 \(1/2\)，矛盾。令 \(t=D\theta\) 即得第一项。

在 \(R/4\le n\le2R\) 内，\(\lambda\) 可换为 \(t\)。由 \(U(n)=\log n+\gamma+O(R^{-2})\)，得到 \(\|b+t\gamma+g(n)\|\ll\eta\)，其中 \(g(n)=f(n)+t\log n\)。取 \(n,2n\) 同在区间内得 \(\|g(2)\|\ll\eta\)。区间中一个二次幂给出 \(\|b+t\gamma\|\ll\eta\log R\)。将每个较小正整数乘以二次幂移入区间即得最后一项。

## 含义

对固定 \(s,a\)，这种对偶关系检验目标值的相位满足
\[
 \|bs+\lambda a-t(a-s\gamma)\|\ll_s\eta\log R .
\]
若 \(s\gamma=a\)，相位必趋于零。若 \(s\gamma\ne a\)，直接取 \(t=1/(2(a-s\gamma))\)，\(b=-t\gamma,\ f(n)=-t\log n,\lambda=t\) 就得到相位 \(1/2\) 且误差 \(O_t(R^{-2})\) 的关系。因此用这种线性对偶关系作分离证书，仍需独立排除相位消失。
