# 固定对数路径的单组整数判据

在 \([N,12N]\) 中寻找整数权重 \(w\)，只要求
\[
 \prod j^{w_j}=3,\qquad B=\sum w_j h_j\in\mathbb Z .
\]
令 \(K_N=N^{-2}\min\sum |w_j|\)，令 \(A=\sum w_j\) 自由变化。则
\[
 \lim K_N=
 \begin{cases}
 0&\gamma\notin\mathbb Q,\\
 \dfrac{24\|q\log 3\|_{\mathbb R/\mathbb Z}}{q(1-12^{-2})}
 &\gamma=p/q,\quad(p,q)=1 .
 \end{cases}
\]
故存在无穷多个 \(N\) 满足两条纯有理数条件及 \((\sum |w_j|)\lfloor\log_2 N\rfloor\le C N^2\)（某个统一常数 \(C\)），当且仅当 \(\gamma\) 无理。

## 证明

在[最优成本](gamma_tree_rotation_optimal_zh.md)的起始权重上加 \(e_{3N}-e_N\)，即可把目标误差改为 \(B-A\gamma-\log 3\)，其余修正的对数贡献均为零。若 \(\gamma\) 无理，取其收敛分数 \(P/Q\)，在 \(0\le A<Q\) 中可使 \(\|AP/Q+\log 3\|\le 1/(2Q)\)，故 \(\|A\gamma+\log3\|\le 3/(2Q)\)。先固定 \(Q\) 令 \(N\) 趋于无穷，再令 \(Q\) 增大即得极限。取 \(N=2^Q\) 由一致估计还得到上面的纯整数判据。

有理时取 \(l\) 为最接近 \(q\log3\) 的整数，\(d=l/q-\log3\ne0\)，非零性由 \(\log3\) 无理得到。在所有输出中 \(|B-A\gamma-\log3|\ge |d|\)。对代价有界的向量，\(|A|\ll N^2/\log N\)，减去常数中点的 Binet 下界给出所需下极限。上界使用前文的 \(v=e_x+m(e_N-e_{12N})+r(e_N-e_{2N})\)，解 \(qB-pA=l\)，在允许的剩余类中选最接近 \(d/(h(v)-\gamma)\) 的 \(A\)。初始向量 \(Av+e_{3N}-e_N\) 只需 \(O_q(\log N/N^2)\) 的调和值修正，仍能以 \(o(N^2)\) 总成本完成。

## 轨道含义

使用正实相容根时，乘积条件保证对每一级二次幂根，路径的 Kummer 坐标和精确等于 \(\kappa_3\)，见[固定惯性作用](gamma_kummer_limit_zh.md)。它保留了一个非零的普通对数平移。尚缺独立于 \(\gamma\) 算术性质的权重成本上界。
