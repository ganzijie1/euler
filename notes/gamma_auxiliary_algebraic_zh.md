# 代数斜率的最小局部分母和截断指数

记 \(E_N(X)=\sum_{k=0}^N X^k/k!=\prod_{i=1}^N(1+a_i X)\)。比较形式对数即得
\(\sum a_i=1,\ \sum a_i^j=0\ (2\le j\le N)\)。
于是 \(Q_N(T)=\prod_i\Gamma(1+a_iT)\) 可取代[有理斜率构造](gamma_auxiliary_product_zh.md)中的 \(P_N\)。每个因子的指数都为一。

## 各素数的最优界

固定 \(v_p(p)=1\)。任意满足相同矩条件的代数斜率 \(b_i\) 和整数幂 \(m_i\) 对每个 \(p\) 进嵌入都满足
\[
 \max_i\{0,-v_p(b_i)\}\ge
 \max_{1\le k\le N}\frac{v_p(k!)}k
 =\frac{1-p^{-\lfloor\log_p N\rfloor}}{p-1}.
\]
左边为 \(s\) 时，\(\prod(1+b_iX)^{m_i}\) 的第 \(k\) 项系数赋值至少为 \(-ks\)，但至第 \(N\) 项系数恰为 \(1/k!\)。最后一个等号来自 Legendre 公式和 \(k\) 的数位和至少为 \(\lfloor k/p^{\lfloor\log_p N\rfloor}\rfloor\)，取最高位的位值可达等号。

对截断指数每一处都取等。事实上 \(a_i\) 满足首一方程，系数依次是 \((-1)^k/k!\)，若某根的负赋值更大，首项将严格支配其余项。特别地，设 \(p^r\le N<p^{r+1}\)，右边既约分母为 \(p^r\)。同时取得全部最优值的斜率域在每个 \(p\le N\) 上的所有分歧指数都被 \(p^r\) 整除，故其次数被 \(\operatorname{lcm}(1,\ldots,N)\) 整除。这里指包含所有斜率的域。

## 实端公式

对 \(T\ge0\)，Weierstrass 乘积给出
\[
 \log Q_N(T)+\gamma T
 =\sum_{r\ge1}\left(\frac Tr-\log E_N(T/r)\right).
\]
由 \(E_N'=E_{N-1}\)，右端导数等于
\[
 \frac{T^N}{N!}\sum_{r\ge1}\frac1{r^{N+1} E_N(T/r)} .
\]
从 \(1\le E_N(t)\le e^t\) 可知实端误差在
\(e^{-T}\zeta(N+1)T^{N+1}/(N+1)!\)
与 \(\zeta(N+1)T^{N+1}/(N+1)!\) 之间。

此乘积在每个有限阶都消去了多余的 ζ 项，仍会在 \(p\le N\) 遇到非整斜率。分裂域次数的下界不妨碍对称表达式下降到有理数域。
