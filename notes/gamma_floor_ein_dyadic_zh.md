# 在二次幂上移动取值点

固定 \(0<\beta<1/4\)。令 \(m=2^k,\ k\ge1\)，取
\[
 y_m=kE_1(2m)-(k+1)E_1(m),\qquad
 G_k(z)=(k+1)F(z)-kF(2z).
\]
有 \(G_k(m)=\gamma-y_m\)。若 \(m\le N^\beta\)，则对任意固定 \(0<c<(1-4\beta)/(8-8\beta)\)，当 \(N\) 充分大时，\(y_m\) 和 \(\gamma\) 无法各自在 \([N,N+cN/\log N]\) 内命中两次。

## 移动取值的估计

沿用[辅助行论证](gamma_floor_ein_uniform_zh.md)，取 \(Y=(1,e^{-z},e^{-2z},G_k)^t\)。固定 \(0<\lambda<1/3\)，取 \(D=\lfloor\lambda N/\log N\rfloor,\ W=D\log D\)。把消失阶改为 \(K=\lfloor(4-\epsilon)D\rfloor\)。清分母后各矩阵项至多 \(e^{O(D)}\)，因为 \(k=O(\log N)\) 且指数底数只有 1 和 2。鸽巢解可取高度 \(e^{O_\epsilon(D)}\)。此前的行列式非退化证明保持成立，在 \(m\ne0\) 处可取四个独立行，所用导数阶 \(j\le\epsilon D+O(1)\)。

在 \(m\) 处取值的整数行 \(L_j=D!P_j(m)\) 满足
\[
 \log\|L_j\|_\infty\le(1+O(\epsilon)+o(1))W.
\]
确实原多项式的绝对系数按 \(m\) 加权求和至多 \(e^{O_\epsilon(D)+m}\)，每次 \(\theta\) 及右乘系统矩阵共增加因子 \(O(D+m+k)\)。在 \(|z|=D\) 上，原来的余项 \(R\) 绝对值至多 \(e^{O_\epsilon(D)}\)，故
\[
 |L_jY(m)|\le D!e^{O_\epsilon(D)}
 \sum_{s\ge K}s^j(m/D)^s
 \le\exp((-3+4\beta+O(\epsilon)+o(1))W).
\]
两对命中会给出分数 \(u/v\) 逼近 \(G_k(m)\)，分母和分子绝对值至多 \(e^{(2c+o(1))N}\)，且 \(|vG_k(m)-u|\le e^{(-1+2c+o(1))N}\)。用整数行列式展开时，须注意目标项也带有分母。因此实际需要
\[
 2c<(1-4\beta)\lambda,\qquad 3\lambda<1-2c.
\]
两式同时成立的充分必要条件为 \(c<(1-4\beta)/(8-8\beta)\)。在此范围内固定合适的 \(\lambda\)，再取 \(\epsilon\) 足够小，行列式绝对值小于 1 而非零，矛盾。
