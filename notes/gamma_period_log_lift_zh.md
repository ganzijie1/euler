# 同时允许两个阶乘基多项式时的定量整数逼近

采用[积分下界](gamma_period_integer_log_gap_zh.md)的记号，写 \(e_j=t^j/j!\)，\(d\mu=e^{-t}dt\)。对任意整数 \(A,B\)，可取
\[
 G=\sum_{j=0}^n e_j(u_j\log t+v_j),\qquad u_j,v_j\in\mathbb Z,\qquad
 \sum u_j=B,\quad \sum (u_j H_j+v_j)=A,
\]
且有一致上界
\[
 \int |G|d\mu\le |A-B\gamma|+O(n^{-1/2}+ |B|2^{-n/2}n^{1/4}).
\]
这是待复核的推导。它对 \(|B|\le 2^{n/2}/n\) 给出一致趋零的附加误差。

## 先使调和投影为整数

取 \(m=\lfloor n/2\rfloor\)，\(I=\{\lfloor m/2\rfloor+1,\ldots,m\}\)。每个不超过 \(m\) 的正整数都有倍数落入 \(I\)。故 \(1/j,\ j\in I\) 在 \(\mathbb Q/\mathbb Z\) 中生成的群含 \(H_m\)。可取 \(|c_j|\le j\) 使
\[
 P=B e_m+\sum_{j\in I}c_j(e_j-e_{j-1})=\sum u_j e_j,\qquad
 H(P)=B H_m+\sum_{j\in I}c_j/j\in\mathbb Z .
\]

## 在实系数中消去对数

对 \(j\) 在上述支撑内，在概率测度 \(e_j d\mu\) 下用广义 Laguerre 多项式逼近 \(\log t\)。次数 \(n-j\) 的正交投影为
\[
 R_j=H_j-\gamma-\sum_{k=1}^{n-j}
 \frac{L_k^{(j)}(t)}{k\binom{j+k}k}.
\]
由 Rodrigues 公式分部积分 \(k\) 次，\(\log t\) 与 \(L_k^{(j)}\) 的内积为 \(-1/k\)，平方范数为 \(\binom{j+k}k\)。多项式完备性由测度具有指数矩得到。于是
\[
 \|e_j(\log t-R_j)\|_{L^1(\mu)}^2
 \le \sum_{k>n-j}\frac{1}{k^2\binom{j+k}k}
 \ll \binom nj^{-1}.
\]
令 \(Q_0=(A-B\gamma)e_m-\sum u_j e_j R_j\)。其质量为整数 \(A-H(P)\)，常数项为零。中央项的误差为 \(O(|B|2^{-n/2}n^{1/4})\)，其余修正的总误差指数小，因为 \(j/n\) 在 \([1/5,1/2]\) 内且修正系数至多多项式增长。

## 最后整化

将 \(Q_0\) 按[整数基本块](gamma_laguerre_lattice_zh.md) \(U_{n,k}\) 展开，即把 \(e_j\) 对应到 \(z^j\) 后采用 \(z^{n-k}(1-z)^k\) 基。两端系数分别为质量和常数项，已为整数。中间系数取最近整数，\(L^1(\mu)\) 误差至多
\[
 \tfrac12\sum_{k=1}^{n-1}\binom nk^{-1/2}=O(n^{-1/2}).
\]
这就得到所需的 \(Q\) 及 \(G=P\log t+Q\)。
