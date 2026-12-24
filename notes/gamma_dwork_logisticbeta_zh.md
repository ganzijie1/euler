# 将对数矩化成单位区间上的正积分

采用[多项式等距](gamma_dwork_logisticstability_zh.md)的变换 \(P\leftrightarrow p\)。设
\[
 C_n=\int_0^1\frac{t^n}{-\log(1-t)}\,dt\quad(n\ge1),\qquad
 F(x)=\sum_{n\ge1} C_n x^n.
\]
则
\[
 -\mathbb E[P(Z)\log Z]=\int_0^1 p(x)F(x)\,dx .
\]
事实上 \(e^{-sZ}\) 对应 \(1/(1+(e^s-1)x)\)。可由二项式生成函数在小 s 上得到，再对正实 s 解析延拓。计算不带共轭的乘积时应将 x 换成 \(1-x\)，因为 \(Z\mapsto1-Z\) 对应此变换。于是用 Frullani 积分，\(-\log Z\) 的配对核为
\[
 \int_0^\infty\left(\frac{e^{-s}}{1-(1-e^{-s})x}-e^{-s}\right)\frac{ds}{s}=F(x).
\]
正项展开和单调收敛适用于常数 p，其他 p 由有界性控制。特别地 \(\int_0^1 F=\gamma\)。

当 P 是奇多项式时，p 恰为 \(x Q(x(1-x))\)。这是因为 \((-Z)_j/j!\) 对应 \(-x(1-x)^{j-1}\) 对 \(j\ge1\) 成立。更具体地，
\[
 P_k(Z)=\frac{Z\prod_{j=1}^k(j^2-Z^2)}{(2k+1)!}
 \longleftrightarrow x^{k+1}(1-x)^k .
\]
由 Beta 积分直接核对。于是
\[
 -\mathbb E[P_k(Z)\log Z]
 =\sum_{n\ge1}\frac{(n+k+1)!\,k!}{(n+2k+2)!}C_n>0.
\]
结合[奇数阶公式](gamma_dwork_logisticodd_zh.md)，左端是 \(\log(2\pi)-1\) 和归一化奇数 zeta 值的正有理组合，符号可直接由展开检查。从 Beta 分布集中于 \(1/2\)，并在远离该点时利用 F 的可积性，得到
\[
 \lim_{k\to\infty}\frac{-\mathbb E[P_k(Z)\log Z]}
 {\operatorname{Beta}(k+2,k+1)}=F(1/2)=\log(\pi/2).
\]
末式在积分中展开 \(2/(1+e^s)-e^{-s}\)，也可以将 \(P_k\) 除以同一 Beta 因子后用正弦乘积公式及[奇数阶生成函数](gamma_dwork_logisticodd_zh.md)在 \(u=1/2\) 的值验证，支配函数可取常数乘 \((1+|Z|)e^{\pi|Z|}|\log Z|\)。

## 对非负核的约束

若 \(1-xQ(x(1-x))\) 在单位区间始终非负，则在 \(0<x<1/2\) 上用另一个点 \(1-x\) 的约束可得
\[
 1-xQ(x(1-x))\ge 1-x/(1-x).
\]
故这种正核的积分误差至少为
\(\int_0^{1/2}(1-2x)F(x)/(1-x)\,dx>0\)，与次数无关。只有允许改变符号，才可能用该表示逼近零。
