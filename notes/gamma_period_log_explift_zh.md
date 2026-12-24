# 指数精度的整数对数积分构造

沿用[定量逼近](gamma_period_log_lift_zh.md)的 \(A,B,G\) 与系数约束。令 \(m=\lfloor n/2\rfloor,\ K=\lfloor n/100\rfloor\)。对每个素数 \(p\le m\) 令 \(q_p\) 为不超过 \(m\) 的最大 \(p\) 幂，令
\[
 D=\prod_{q_p<K}q_p.
\]
若 \(D\mid B,\ |B|\le e^{0.30n}\)，则对任意整数 \(A\)，有整数阶乘基构造满足
\[
 \int |G|e^{-t}dt\le |A-B\gamma|+O(e^{-0.025n}).
\]
这是待复核的研究推导。特别地，取 \(K=\lfloor\sqrt m\rfloor\) 时 \(D=1\)，可对任意同样大小的 \(B\) 得到附加误差 \(O(\exp(-0.1\sqrt n\log n))\)。

## 用幂级数描述取整条件

将 \(e_j=t^j/j!\) 对应到 \(z^j\)，记 \(y=1-z\)，令 \(\mathcal H z^j=H_j z^j\)。取
\[
 U(z)=B z^m+\sum_{\lfloor m/2\rfloor-K\le j<m} c_j z^j y^K.
\]
记 \(P=\sum u_j e_j\) 对应于 \(U\)。需要使
\[
 \mathcal H U+U\log z \pmod {y^K}
\]
的各项系数为整数。这里对数取 \(z=1\) 附近的展开。因为
\[
 (\mathcal H U)(z)=\int_0^1\frac{U(z)-U(tz)}{1-t}dt ,
\]
故 \(\mathcal H y^\ell=H_\ell y^\ell-\sum_{i<\ell}y^i/(\ell-i)\)，可由把 \(1-tz=y+(1-y)(1-t)\) 展开或直接积分验证。于是 \(z^j y^K\) 对 \(y^{K-r}\) 的贡献为
\[
 -\sum_{a=0}^j(-1)^a\binom ja\frac1{a+r}
 =-\int_0^1 t^{r-1}(1-t)^jdt
 =-\frac{1}{r\binom{j+r}r},\quad 1\le r\le K.
\]

## 分素数解同余

初始项 \(Bz^m(H_m+\log z)\) 截断后的分母整除 \(\operatorname{lcm}(1,\ldots,m)\)。对 \(q=q_p\ge K\)，选 \(s=\lfloor m/q\rfloor q>m/2\)，取 \(K\) 列 \(j=s-h,\ 1\le h\le K\)。在这一列的区间 \([j+1,j+K]\) 内，唯一的 \(q\) 倍数为 \(s\)，其 \(p\) 进阶恰与 \(q\) 相同。

把这 \(K\) 列乘 \(q\) 后在模 \(p\) 下计算。由上式积分换元后的等价展开
\[
 \frac{1}{r\binom{j+r}r}=\sum_{b=0}^{r-1}(-1)^b\binom{r-1}b\frac1{j+1+b},
\]
矩阵在 \(r<h\) 时为零，在 \(r=h\) 时为单位。于是可逆，亦可模 \(q\) 解方程。将初始项同乘 \(q\)，解出这些列的 \(c_j\bmod q\)，其余列在该素数处取零。对 \(q_p<K\) 及 \(p>m\) 的素数直接取零，因为初始项在这些素数处无分母。

每列只需保留模 \(L_j=\operatorname{lcm}(j+1,\ldots,j+K)\) 的信息。上述选中列的 \(L_j\) 在相应素数处恰含 \(q\)，未选中列对该素数取零直至其在 \(L_j\) 中的完整幂次。中国剩余定理给出 \(|c_j|\le L_j\)。由逐素数计数，
\[
 L_j\mid \binom{j+K}{K}\operatorname{lcm}(1,\ldots,K).
\]
事实上从连续 \(K\) 项中删去 \(p\) 进阶最大的一项后，每个 \(p^\ell\le K\) 的倍数仍至少有 \(\lfloor K/p^\ell\rfloor-1\) 个。

## 从同余回到积分

取前文的 \(Q_0=(A-B\gamma)e_m-\sum u_j e_j R_j\)。在对应的系数多项式中
\[
 e_j R_j\longleftrightarrow
 z^j\left(H_j-\gamma-\sum_{k=1}^{n-j}y^k/k\right),
\]
这是广义 Laguerre 展开的直接结果。因此 \(Q_0\) 模 \(y^K\) 为
\(A z^m-\mathcal H U-U\log z\)，使用了 \(U\equiv Bz^m\)。其前 \(K\) 项为整数，转到 \(z^{n-k}y^k\) 基也是如此，因过渡矩阵为整数单位三角阵。另一端 \(Q_0\) 被 \(z^{\lfloor m/2\rfloor-K}\) 整除，故该基最后至少 \(K\) 项全零。

只取整中间系数，积分误差至多 \(n\binom nK^{-1/2}\)，两端同余保持。对 \(K=\lfloor n/100\rfloor\)，该误差为 \(\exp((-0.02800\ldots+o(1))n)\)。利用初等界 \(\operatorname{lcm}(1,\ldots,K)\le 4^{K+o(K)}\)（按二分递推，每次新增素数幂的素因子乘积整除中央二项式，奇数情形另乘中间整数），
\[
 \sum |c_j|2^K\le n( e(m+K)/K)^K 4^{K+o(K)}2^K\le e^{0.08n}.
\]
修正项的支撑在 \(0.23n\le j\le0.52n\)，每项的 Laguerre 投影误差为 \(O(e^{-0.26n})\)。初始项的误差 \(O(|B|2^{-n/2} n^{1/4})\) 也满足要求。改用平方根大小的 \(K\) 时，\(\log\binom nK\sim \sqrt n\log n/(2\sqrt2)\)，且 \(q_p>\sqrt m\) 或 \(q_p\ge p>\sqrt m\)，故得到另一结论。

## 限制

\(D\) 整除 \(\operatorname{lcm}(1,\ldots,K)\)，可以对 \(D\gamma\) 作 Dirichlet 逼近，取 \(1\le B/D\le\lfloor e^{0.27 n}\rfloor\) 得到指数小的绝对值积分。若 \(\gamma\) 有理，这些构造在充分高阶的带符号积分就会恰好为零。

## 去掉 \(D\mid B\) 的限制

以下补充论证允许任意整数 \(B\) 满足 \(|B|\le e^{0.30n}\)，仍取 \(K=\lfloor n/100\rfloor\)。只需处理 \(q=q_p<K\)。置 \(J=\lfloor m/2\rfloor-K\)。在此素数处只使用 \(J\le j\le m-K\)，因而分母的 \(p\) 部分至多为 \(q\)。

证明将矩阵乘 \(q\) 后模 \(p\) 行满秩。若行向量 \((w_i)_{0\le i<K}\) 消去全部选中列，考虑它作用于 \(y^l,\ K\le l\le m\) 的结果，略去负号为
\[
 b_l=\sum_{i<K}w_i\frac{q}{l-i}\pmod p.
\]
选中列 \(y^K(1-y)^j\) 的线性包等于 \(y^K(1-y)^J\) 乘任意次数至多 \(m-K-J\) 的多项式。于是 \(\Delta^J b_l=0\) 在所有有定义处成立，\(\Delta\) 为前向差分。令 \(d=\lceil J/q\rceil\)，因特征为 \(p\)，步长 \(q\) 的差分等于 \(\Delta^q\)，故每个模 \(q\) 的子列的 \(d\) 阶差分为零。

固定余数 \(a\in[0,q-1]\)，令 \(l=a+qt\)。仅有 \(i=a+qu\) 的项贡献，故
\[
 b_{a+qt}=\sum_{0\le a+qu<K}\frac{w_{a+qu}}{t-u}.
\]
所有非负指标对应的 \(t,u\) 在 \(0\) 到 \(p-1\) 内，因为 \(m<pq\)。由差分消失，左边在取值点上是次数小于 \(d\) 的多项式，牛顿插值的分母可逆。设右边有 \(h\) 个可能的极点。取值点数至少 \(\lfloor(m-K+1)/q\rfloor\)，而 \(h+d\le (K+J)/q+2\)，由 \(q<K\) 和 \(K\sim m/50\) 知前者至少为后者。清分母后次数至多 \(h+d-1\)，所以恒等，再逐个取留数得所有 \(w_i=0\)。

因此存在模 \(p\) 可逆的方阵，亦可模 \(q\) 求解。按原来的逐列整合，系数上界保持。[精确程序](../check_gamma_period_log_explift.py)在 76 组数据上分别核验了前 \(K\) 个系数的两组同余，包含 \(B=1\) 和 \(B=-1234567\)。有限计算不代替渐近证明。

## 有理假设的矩后果

由构造有
\[
 \int_0^\infty e^{-t/z}G(t)dt
 \equiv (A-B\gamma) z^{m+1}\pmod{(1-z)^K}.
\]
令 \(z=(1+s)^{-1}\) 比较系数，得到
\[
 \int t^r G(t)e^{-t}dt=(A-B\gamma)(m+r)!/m!,\qquad 0\le r<K.
\]
若 \(\gamma=A/B\)，取此固定整数对并令 \(n\) 增大，便得到指数小的绝对值积分和至少 \(K\) 次变号。后者由低阶矩同时消失得到，若变号次数小于 \(K\)，乘以在各变号点有单根的多项式即可导出矛盾。此变号数与对数多项式的次数界相容。
