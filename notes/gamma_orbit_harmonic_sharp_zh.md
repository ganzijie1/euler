# 整数值 Padé 对的普通系数分母

固定[标量级数](gamma_orbit_harmonic_block_zh.md)的基素数，允许整数权重变化。令 \(0\le h\le n\)，考察
\[
 Q,P\in\mathbb Q[T],\quad Q\ne0,\quad\deg Q\le n,\quad Qf-P=O(T^{-h-1}).
\]
要求 \(Q\) 在所有整数上取整数值。记 \(\delta(Q)\) 为 \(Q\) 普通幂基系数的最小正公分母。若再要求 \(P\) 在所有整数上取整数值，则
\[
 \max_{Q,P}\log\delta(Q)=\frac{n-h}{2}\log n+O(n).
\]
若去掉对 \(P\) 的要求，或者仅要求它在一个给定整数 \(m\) 取整数值，则
\[
 \max_{Q,P}\log\delta(Q)=(n-h)\log n+O(n).
\]
第二个断言的下界需使用以下单独构造。

## 两个上界

沿用[留数计算](gamma_orbit_harmonic_residue_zh.md)，\(v_p(\delta(Q))=s\)。两个多项式均为整数值时已经证明 \(s\le(n-h)/(2(p-1))+O(1+\log_p n)\)。仅要求 \(Q\) 时，\(p^LV\) 仍有整系数。由于 \(U\) 仍带 \(G^u\) 因子，有
\[
 p^L C\in(G^u,p^{L+1}).
\]
留数矛盾给出 \(up\le n-h+p-2\)，所以 \(s\le(n-h)/(p-1)+O(1+\log_p n)\)。对小于等于最大基素数的素数用 \(\delta(Q)\mid n!\)。求和即得两个上界。

## 全部整数点的构造

取 \(k=\lfloor(n-h)/2\rfloor\)。选一个本原整系数多项式 \(A\ne0\)，次数至多 \(n-k\)，使
\[
 Af-B=O(T^{-h-k-1}),\qquad B=[Af]_{\ge0}.
\]
这是至多 \(h+k\le n-k\) 条齐次有理线性条件。由 Bernoulli 数分母公式，\(D=\operatorname{lcm}(1,\ldots,n+1)^2\) 可清掉 \(B\) 的分母。取
\[
 Q=D\binom Tk A,\qquad P=D\binom Tk B .
\]
因 \(T^{\underline k}A\) 本原，\(\delta(Q)=k!/\gcd(k!,D)\)。配合 \(\log D=O(n)\) 即得第一式的下界。

## 单点构造

取 \(k=\max(0,n-h-1)\)。选本原整系数多项式 \(A\ne0\)，次数至多 \(n-k\)，满足
\[
 [T^{-j}]T^{\underline k}Af=0\quad(1\le j\le h),\qquad
 ([T^{\underline k}Af]_{\ge0})(m)=0 .
\]
当 \(n>h\) 时未知数至少为 \(h+2\)，故解存在。此处方括号内的 \(T^{\underline k}\) 表示下降阶乘。取 \(Q=\binom Tk A\) 及 \(P=[Qf]_{\ge0}\)，则 \(P(m)=0\)，且 \(\delta(Q)=k!\)。当 \(n=h\) 时只需取满足余项条件的整系数解，再清掉分子分母即可。

## 连续指定点

更一般地，要求 \(P\) 在任意给定的 \(t\) 个连续整数上取整数值时，
\[
 \max\log\delta(Q)=\max((n-h)/2,n-h-t)\log n+O(n).
\]
下界由前面两个构造给出。第二个构造将 \(k\) 换为 \(n-h-t\ge0\)，并令分子在这 \(t\) 点为零。上界可设 \(t\le n\)，因为更多连续点已保证整性。以首个指定点为原点展开 \(p^LV\) 的下降阶乘基，前 \(t\) 个系数仍满足留数证明中的整除条件，其余各项至少含 \(t\) 个连续因子。故模 \(p^{L+1}\) 后 \(p^LV\) 至少含
\[
 v=\min(u,\max(0,\lfloor t/p\rfloor-L))
\]
个 \(G\) 因子。用 \(u+v\) 替换原来的 \(2u\)，得
\[
 s(p-1)+\min(s(p-1),t)\le n-h+O(p(1+\log_p n)).
\]
分两种情况求和即得所述上界。

## 结论的范围

单点构造允许 \(P(m)=0\)，没有控制 \(Q(m)\) 和实数误差。上述等式只给出普通系数公分母的极值。普通系数的分子可很大，不能据此得到趋于零的非零整数线性形式。
