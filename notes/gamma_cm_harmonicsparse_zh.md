# 稀疏下标的同号积分下界

设有理权重 \(w_a\) 的支撑 S 有 s 个正整数，最大 N，次大 M，假设
\[
 \sum w_a/a=0,\quad \sum w_a\log a=0,\quad
 B=\sum w_a,\quad T=\sum w_a H_a\in\mathbb Z .
\]
令 \(Qw_a\) 均为整数，\(Q\in\mathbb Z_{>0}\)。沿用[原函数判据](gamma_cm_harmoniccone_zh.md)，令
\[
 R(y)=\sum_{a\in S}w_a/(y+a^2),\qquad U(t)=\int_0^t R(v^2)\,dv.
\]
若 U 不变号，则存在绝对常数 C 使
\[
 \log(Q|T-B\gamma|)
 \ge\sum_{\max(M,N/2)<p\le N}\log p-C s\log(eN/s).
\]
特别地，当 \(s=o(N)\) 且 \(M\le(1-\epsilon)N\) 对固定正数 \(\epsilon\) 成立时，若 \(\log Q=o(N)\)，则误差至少按指数增长。此结论包含所有二的幂下标，无需固定消去的矩数。Q 是权重公分母，可能远大于 T、B 的公分母。

## 从积分控制留数

记 \(E=|T-B\gamma|\)。由分部积分和同号条件，
\(E=2\int_0^\infty |f'|\,|U|\)，其中 \(f(t)=t/(e^{2\pi t}-1)\)。
在 \([0,s]\) 上 \(|f'|\ge e^{-O(s)}\)，所以 \(\int_0^s|U|\le e^{O(s)} E\)。

取 \(P(t)=R(t^2)\prod_{a\in S}(1+t^2/a^2)\)，是次数至多 \(2s-2\) 的多项式。在上述区间乘积至多
\(\prod_{j=1}^s(2s^2/j^2)\le e^{O(s)}\)。
若 \(H=\|P\|_{[0,s]}\)，Markov 多项式导数不等式给出
\(\|P'\|\le 8sH\)。因此存在长度 \(1/(16s)\) 的子区间，使 P 同号且绝对值至少 \(H/2\)。其上 \(U'\) 同号且绝对值至少 \(H e^{-O(s)}\)。把子区间的前半段与后半段对应点配对，由两点函数值之差的下界知 \(\int_0^s |U|\ge H e^{-O(s)}\)。所以 \(H\le e^{O(s)}E\)。

在 \([0,s]\) 取 \(2s-1\) 个等距点插值。令 \(d=2s-2\)，各基多项式在 \(iN\) 的绝对值之和至多
\[
 (2Nd/s)^d\sum_{j=0}^d\frac1{j!(d-j)!}\le (4eN/s)^d.
\]
另一方面
\[
 |P(iN)|=\frac{|w_N|}{N^2}\prod_{a<N,\ a\in S}(N^2/a^2-1)
 \ge\frac{|w_N|}{N^2}\frac{(s-1)!}{N^{s-1}}.
\]
合并即得 \(|w_N|\le E\exp(O(s\log(eN/s)))\)。

## 整除性

对求和中的每个素数 p，\(QT=\sum Qw_aH_a\) 右边只有 \(Qw_N/p\) 可能带 p 分母。故 \(p\mid Qw_N\)。因该整数非零，乘起全部素数即得所述界。渐近结论使用素数定理。

若 U 变号，同一证明仍给出 \(2\int |f'U|\) 的下界。故此类稀疏下标若能以小公分母实现小误差，就必须依赖正负积分之间的抵消。

