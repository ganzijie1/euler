# 齐次投影下实数与 2 进两处的逼近界

令 \(D\to\infty,\ W=D\log D,\ m=2^k=D^{\beta+o(1)}\)，其中 \(k\ge2,\ 0\le\beta<1\)。用相同幂级数 \(G_k\) 在实数与 2 进数中取值，分别记为 \(g,\xi\)。若整数 \(u,v\) 满足 \(v>0,\ \max(|u|,v)\le\exp((h+o(1))W)\)，并且
\[
 |g-u/v|\le\exp((-a+o(1))W),\quad
 |\xi-u/v|_2\le\exp((-b+o(1))W),\qquad a,b\ge0,
\]
则
\[
 \min(a,2-2\beta)+\min(b,2\beta)\le 1+h.
\]

用[齐次投影](gamma_floor_ein_project_zh.md)，固定充分大的 \(r\) 与充分小的 \(\eta\)，记 \(\kappa=(w-\eta)/t\)。取整数行 \((A,B)\) 满足 \(vA+uB\ne0\)。实数估计给出
\[
 \log |vA+uB|\le
 (h+1+2\eta-\min(a,\kappa(1-\beta))+o(1))W .
\]
在 2 处，投影前的阶乘基系数是整数，投影向量也是整数。由[阶乘基的局部估计](gamma_floor_ein_pade_local_zh.md)，
\[
 \log|A+B\xi|_2\le(-\kappa\beta+o(1))W.
\]
故 \(\log|vA+uB|_2\le(-\min(b,\kappa\beta)+o(1))W\)。非零整数在两处绝对值之积至少为 1，先令 \(D\) 趋于无穷，再令 \(\eta\) 趋于 0 和 \(r\) 趋于无穷，即得结论。

在 \(\beta=1/2\) 时，两个截断指数都是 1。若在两个地方采用同一个固定非零有理数 \(u/v\)，则随着 \(k\to\infty\)，2 进的 \(\xi\to0\)，所以这一处只能取 \(b=0\)。此外当 \(\gamma=u/v\) 时，实误差是 \((k+1)E_1(m)-kE_1(2m)\)，它的负对数为 \(m+O(\log m)\)，仍为 \(o(W)\)。此估计本身无法产生矛盾。
