# Sondow 对数和在相邻下标处的整数检验

取 \(D_n=\operatorname{lcm}(1,\ldots,n)\)，\(C_n=\binom{2n}n\)，
\[
 Z_n=D_{2n}\sum_p a_{n,p}\log p,\qquad Q_n=D_{2n}C_n .
\]
由 [Sondow 的经典展开](https://arxiv.org/abs/math/0209070)，
\[
 Z_n\equiv D_{2n} I_n-Q_n\gamma\bmod1,\qquad
 D_{2n}I_n=\exp(-(\log16-2+o(1))n).
\]
后一式由正积分的指数率及素数定理得到。下述推导待独立复核。

若 \(\gamma\) 有理，则 \(\|Z_n\|=D_{2n}I_n\) 最终成立。若 \(\gamma\) 无理，则
\[
 \limsup n^2\|Z_n\|\ge 1/8 .
\]
事实上对任意无理数 \(x\) 都有 \(\limsup n^2\|Q_n x\|\ge 1/8\)。写既约比
\[
 \frac{Q_{n+1}}{Q_n}=\frac{A_n}{B_n}
 =\frac{2(2n+1)}{n+1}\frac{D_{2n+2}}{D_{2n}}.
\]
始终 \(B_n\le n+1\)。若 \(2n+2\) 是素数幂，则它是二的幂，新增因子 2 可与 \(n+1\) 消去。\(2n+1\) 至多带来一个不超过 \(2n+1\) 的因子。因此 \(A_n\le2(2n+1)^2\)。

令 \(y_n\) 为 \(Q_nx\) 的最近整数。若上极限严格小于 \(1/8\)，则
\[
 |A_ny_n-B_ny_{n+1}|
 \le A_n\|Q_nx\|+B_n\|Q_{n+1}x\|<1
\]
最终成立。故 \(y_n/Q_n\) 最终恒定，而它趋于 \(x\)，矛盾。

## 逐个素因子检验

将 \(D_{2n+2}/D_{2n}\) 的素因子按升序取两遍，每重复一次都算一步。令 \(\mathcal P_n\) 为从 \(D_{2n}^2\) 开始，依次乘这些因子直到 \(D_{2n+2}^2\) 的所有部分积，包括两端。每个窗口至多五个数。定义
\[
 T_n=\max_{P\in\mathcal P_n}\left\|\frac{P}{D_{2n} C_n}Z_n\right\|.
\]
倍率均为整数，因为勒让德公式给出 \(C_n\mid D_{2n}\)。并且
\[
 \frac{P}{C_n}I_n=\exp(-(\log64-4+o(1))n).
\]
这里 \(\log64-4>0\) 正是允许平方最小公倍数的余量。故 \(T_n\) 与 \(\max_{P\in\mathcal P_n}\|P\gamma\|\) 之差为指数小量。

若 \(\gamma\) 有理，\(T_n\) 指数小。若 \(\gamma\) 无理，
\[
 \limsup nT_n\ge\tfrac12.
\]
确实，顺次考察 \(P\to pP\)，被乘素数 \(p\le 2n+2\)。若上极限严格小于 \(1/2\)，则两个最近整数 \(z(P),z(pP)\) 的差 \(z(pP)-pz(P)\) 绝对值至多 \((p+1)\max_{P'\in\mathcal P_n}\|P'\gamma\|<1\)，必为零。相邻窗口有公共端点，因此 \(z(P)/P\) 最终固定，推出 \(\gamma\) 有理。这一检验改动了对数和的整数倍率，并未把原 \(Z_n\) 自身的平方级下界提升到一次。

## 单个确定倍率给出的常数量级判据

取整数 \(b=55\)。将每个素数幂 \(m=p^k\) 按自然次序排列。对每个 \(m\)，依次列出
\[
 P=D_{m-1}^2 b^j,\qquad 0\le j\le\left\lceil\log_b(p^2)\right\rceil .
\]
所得序列从 1 编号为 \(P_n\)。可用整数比较确定每个终止指标。定义 \(u_n=P_n/(D_{2n}C_n)\) 若商为整数，否则取 \(u_n=1\)。

截至 \(m\) 的项数为
\[
 \frac{2}{\log b}\sum_{p^k\le m}\log p+O(\#\{p^k\le m\})
 \sim\frac{2m}{\log b}.
\]
故第 \(n\) 项所对应的 \(m\sim n\log b/2\)。因 \(\log55>4\)，充分大时 \(m-1\ge2n\)，商必为整数。又因 \(\log55<\log64\)，
\[
 u_nZ_n\equiv -P_n\gamma+\delta_n\bmod1,\qquad
 \delta_n=\frac{P_n I_n}{C_n}
 =\exp(-(\log(64/55)+o(1))n).
\]
因此 \(\gamma\) 有理时 \(\|u_nZ_n\|=\delta_n\) 最终成立。

若 \(\gamma\) 无理，则
\[
 \limsup_{n\to\infty}\|u_n Z_n\|\ge1/56 .
\]
否则取 \(\epsilon<1/56\) 使 \(\|P_n\gamma\|\le\epsilon\) 最终恒成立。同一素数幂对应的连续项倍率是 55，因为 \(56\epsilon<1\)，最近整数也必须每步乘 55。于是
\[
 \|D_{m-1}^2\gamma\|\le\epsilon\,55^{-\lceil\log_{55}(p^2)\rceil}
 \le\epsilon/p^2.
\]
这保证 \(D_m^2\gamma\) 的最近整数等于 \(D_{m-1}^2\gamma\) 的最近整数乘 \(p^2\)。在其他下标 \(D_m\) 不变。最近整数除以 \(D_m^2\) 的比最终固定，其极限即 \(\gamma\)，矛盾。

注意 \(u_n\) 只依赖整数参数。该判据没有证明所需的大偏差在无穷多个下标发生。
