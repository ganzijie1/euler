# 阿贝尔系数域下的维数界

在[最小维数问题](gamma_quantum_mobius_rank_zh.md)中，允许表示、向量和泛函取值于任意有限阿贝尔扩张 \(K/\mathbb Q_p\)。仍按 \(v_p(p)=1\) 取模 \(p\)，要求误差赋值至少为 1。则逐项模 \(p\) 匹配的最小维数仍为 \(\min(N+1,p)\)。允许随 \(p\) 更换阿贝尔扩张也不影响结论。

## 一个局部引理

令 \(B\) 为 \(\mathbb Q_p\) 的最大阿贝尔扩张，\(E/K\) 为次数小于 \(p\) 的有限扩张。若 \(\beta\in1+\mathfrak m_E\) 且 \(\lambda\in\mathbb Z_p^\times\)，则
\[
 v_p(\log\beta-\lambda)<1/(p-1).
\]

先证若 \(c\in E,\ v_p(c)\ge1/(p-1)\)，在 \(EB\) 中可取主单位 \(y\) 满足 \(\log y=c\)。令 \(\pi=\zeta_p-1\)。在 \(E(\zeta_p)\) 上的限制幂级数
\[
 \pi^{-1}\log(1+\pi X)
\]
约化为 \(X-X^p\)。确实，只有第 1 与第 \(p\) 项系数为单位，且 \(\pi^{p-1}/p\equiv-1\) 模极大理想。剩余域的代数闭包中 \(X-X^p=\overline{c/\pi}\) 有单根。取足够大的有限非分歧扩张后 Hensel 提升即得。所需剩余域可通过合成 \(\mathbb Q_p\) 的有限非分歧扩张得到，故没有离开 \(EB\)。

若引理失败，将该构造用于 \(c=\log\beta-\lambda\)。于是 \(w=\beta/y\) 满足 \(\log w=\lambda\)。主单位 \(w^p/\exp(p\lambda)\) 的对数为零，因而是 \(p\) 幂次单位根（取足够高的 \(p\) 幂后对数单射）。在 \(B\) 内再取其 \(p\) 次根，可知 \(EB\) 含有 \(\exp(p\lambda)\) 的一个 \(p\) 次根。

但 \((1+X)^p-\exp(p\lambda)\) 是 Eisenstein 多项式。任一相应根生成的 \(p\) 次扩张都非正规，否则含 \(\zeta_p\)，与 \(p-1\nmid p\) 矛盾。因此 \(B\) 不含该根。因 \(\mu_p\subset B\)，在 \(B\) 上添加该根的扩张是次数 \(p\) 的循环扩张，与 \([EB:B]\le [E:K]<p\) 矛盾。

## 应用于矩阵系数

设 \(d\le N,\ d<p\)，记 \(M=\rho(1)\)，\(A=\rho'(0)\)。每个 \(A\) 的特征值都形如 \(\alpha_i=\log\beta_i\)，其中 \(\beta_i\) 是 \(M\) 的特征值。这由三角化和 \(M^{p^h}\to I\) 得到。每个 \(K(\beta_i)/K\) 的次数至多 \(d\)，且 \(\beta_i\) 为主单位。对 \(P(T)=\det(TI-A)\)，以最大系数绝对值为范数，由多项式 Gauss 范数乘法性，
\[
 \frac{|P(\lambda)|_p}{\|P\|}
 =\prod_{i=1}^d\frac{|\lambda-\alpha_i|_p}{\max(1,|\alpha_i|_p)}
 >p^{-d/(p-1)}\ge p^{-1}.
\]
其中 \(|\alpha_i|_p>1\) 时相应因子为 1。另一方面，对 \(uP(A)v=0\) 逐项使用模 \(p\) 匹配得 \(|P(\lambda)|_p\le p^{-1}\|P\|\)，矛盾。上界沿用有理域的构造。

## 非阿贝尔情形

直接加入 \(a^p=\exp(p\lambda)\) 的一个根，取 \(t\mapsto a^t\)，用二项级数或连续延拓定义。因 \(a\) 为主单位，这是连续的一维表示，在 \(p\mathbb Z_p\) 上等于 \(\exp(\lambda t)\)。这说明任意扩域时下界确会失效。该一维表示也能模 \(p\) 匹配[指数修正后的阶乘样本](gamma_quantum_mobius_twist_zh.md)，取 \(\lambda=(p-1)b\) 即可。
