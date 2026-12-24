# 最高阶差分中的调和数

取奇素数 \(q\)，\(P=q^e,\ e\ge1,\ L=P/q,\ \phi=P-L\)，\(1\le b<q-1\)。令 \(\log_q\) 表示 \(q\) 进对数。对非负整数 \(n\) 定义
\[
 W(n)=
 \begin{cases}
 q^{-1}\log_q((n/q^{v_q(n)})^{q-1}) & P\nmid n,\\
 0 & P\mid n .
 \end{cases}
\]
置 \(J=P-1+b\phi\)，则模 \(q^b\) 有
\[
 \Delta^j W(0)=0\quad(j>J),\qquad
 \Delta^J W(0)=(-1)^b q^{b-1}H_b.
\]
这解释了[线性范围分母证明](gamma_ein_scale_linear_zh.md)中单位群同态有时提前消失的现象。

## 差分的生成函数

对 \(0\le r<P\)，只在 \(n=r+Pt\) 上取值 \(\binom tk\)，其他位置取零，所得序列记作 \(U\)。由二项式反演
\[
 \sum_{j\ge0}\Delta^j U(0)X^j
 =\frac1{1+X}\sum_{n\ge0}U(n)(X/(1+X))^n
 =\frac{X^{r+Pk}(1+X)^{P-1-r}}{D(X)^{k+1}},
\quad D=(1+X)^P-X^P.
\]
写 \(D=1+qB\)。模 \(q\) 时 \(B\) 的最高项为 \(X^\phi\)，由 \(v_q\binom Pi=e-v_q(i)\) 及 \(\binom P L/q=\binom{P-1}{L-1}\equiv1\) 得到。

## 哪些项能到达 \(J\)

按 \(r+Pt\) 展开 \(W\)。常数项在模 \(q^b\) 下对生成函数的贡献次数至多 \(bP-1<J\)。若 \(r\ne0\)，关于 \(t\) 的正次项来自
\[
 (q-1)q^{-1}\log_q(1+Pt/r).
\]
只需保留次数至多 \(b\)。在二项式基下，第 \(k\ge1\) 项的系数被 \(q^{k-1}\) 整除。若 \(L\nmid r\)，则被 \(q^k\) 整除。多带一个 \(q\) 的项使 \(D^{-k-1}\) 的展开至多用 \(b-k-1\) 次 \(B\)，生成函数次数至多 \(bP-1\)。

故只需保留 \(r=Lu,\ 1\le u<q\)，以及
\[
 [\tbinom tk]W(Lu+Pt)\equiv
 (q-1)(-1)^{k-1}(k-1)!q^{k-1}u^{-k}\pmod{q^k}.
\]
这里方括号指二项式基坐标。分母展开只需计入 \(B^{b-k}\)，系数为 \((-q)^{b-k}\binom bk\)，更低项次数仍至多 \(bP-1\)。

## 合并各个剩余类

模 \(q\) 考察
\[
 A_k(X)=\sum_{u=1}^{q-1}u^{-k}X^{Lu}(1+X)^{P-1-Lu}.
\]
距最高可能次数 \(P-1\) 向下 \(i\) 格的系数中，二项式 \(\binom{P-1-Lu}i\) 由 Lucas 公式分成
\(\binom{q-1-u}{\lfloor i/L\rfloor}\binom{L-1}{i\bmod L}\)。
故当 \(i<kL\) 时，乘 \(u^{-k}\) 求和为零。当 \(i=kL\) 时，最高次项贡献 \((-1)^{k+1}/k!\)。所以 \(X^{Pk}A_k B^{b-k}\) 的最高次数为 \(Pk+P-1-kL+(b-k)\phi=J\)。

合并系数并除去 \(q^{b-1}\) 得
\[
 -\sum_{k=1}^b(-1)^{b-k}\binom bk/k=(-1)^bH_b\pmod q.
\]
最后的等式可对 \((1-(1-t)^b)/t\) 从零到一积分得到。

[整数复核](verify_gamma_ein_scale_units.py)检验了 1404 组格点参数，以及 56 组差分参数。\(q=11,b=3\) 时 \(H_3=11/6\)，预期的最高项为零。对 \(P=11,121\) 两组，最高非零次数分别为 30 和 350，均小于公式中的 \(J\)。
