# 匹配截断的可行阶数至少按几何速度增长

采用[间距笔记](gamma_cotangent_spacing_zh.md)中的条件。充分大时，两个不同的可行阶数 \(D<D'\) 必满足 \(D'/D>1.02\)。因此至多有 \(O(\log X)\) 个不超过 \(X\) 的可行阶数。

反设存在任意大的反例。写 \(C=2A,C'=2A'\)，取 \(s=D'/D-1\le0.02\)。由[三次项比较](gamma_cotangent_cubic_zh.md)，归一化后的一次、三次系数均相同。

## 共同的短有理和

对 \(2D'/3<p\le D\) 中的素数及 \(2D\le n\le2D'\)，写
\[
 X_n=2^{-n}S(n,p),\qquad Y_n=2^{-n}S(n,2p)
\]
其中 \(S\) 为[二项式尾和](gamma_cotangent_tailgcd_zh.md)。模 \(p\) 时它们分别为 \(3/4,1/4\)。对 \(2D\le n<2D'\)，
\[
 \binom n{p-1}\equiv\binom n{2p-1}\equiv\frac{2p}{n+1}\pmod {p^2}.
\]
因为 \(\binom n{jp-1}=\binom n{jp}jp/(n+1-jp)\)，且 \(\binom n{jp}\equiv\binom2j\bmod p\)。故由 Pascal 递推，
\[
 X_{2D'}-X_{2D}\equiv Y_{2D'}-Y_{2D}
 \equiv 2pT\pmod {p^2},\qquad
 T=\sum_{i=2D+1}^{2D'}\frac{2^{-i}}i.
\]
[整数核验](../check_gamma_cotangent_gap.py)覆盖 2238 次递推。

若 \(v_p(C)+v_p(C')\le2\)，则必有 \(T\equiv0\bmod p\)。为证此点，写 \(a\le b\) 为两赋值，按赋值从小到大给两个多项式编号 1、2，各自的尾和为 \(X_i^*,Y_i^*\)，主系数为 \(C_i\)。令
\(U_i=P_i(p)-C_i,\ V_i=P_i(2p)-C_i\)。
对数条件给出 \(X_i^*U_i=Y_i^*V_i\)。每个多项式分母在 \(p\) 处至多一次，故
\[
 (X_1^*-2Y_1^*)p b_{1,1}\equiv(X_1^*-Y_1^*)C_1\pmod {p^2}.
\]
其中 \(b_{1,1}\) 为第一个多项式的一次系数。因 \(a\le1\)，得 \(v_p(U_1)=a\)。又因归一化到三次相同，\(C_2U_1-C_1U_2,\ C_2V_1-C_1V_2\) 均被 \(p^{4+a}\) 整除。代入第二个对数条件得
\[
 v_p(X_2^*Y_1^*-Y_2^*X_1^*)\ge4-b\ge2 .
\]
利用增量公式和 \(X_1^*-Y_1^*\) 是单位，即得所述整除性。

## 比较分子大小

两主系数在各自强制素数区间以外的对数预算合计至多 \((2+s)(\log3-1)D+o(D)\)。[三次项比较](gamma_cotangent_cubic_zh.md)中的两组额外素数已用去至少 \(3sD+o(D)\)，它们都大于 \(D\)。每个未给出 \(p\mid\operatorname{num}T\) 的素数要用去至少 \(3\log p\)。故
\[
 \frac{\log\operatorname{num}T}{D}\ge
 1-\frac{2(1+s)}3-\frac{(2+s)(\log3-1)-3s}3+o(1)>0.267+o(1).
\]
另一方面，令 \(k=2D'-2D\)。这些连续整数的最小公倍数整除 \(\binom{2D'}k\operatorname{lcm}(1,\ldots,k)\)，可由每个素数幂在连续整数中的出现次数得到。因 \(0<T<2^{-2D}\)，
\[
 \frac{\log\operatorname{num}T}{D}\le
 2((1+s)\log(1+s)-s\log s+s(1+\log2))+o(1)
 \le0.26461+o(1).
\]
矛盾。该结果仍允许无限稀疏序列，也保留了对不同次数误差相互抵消的可能。

## 单个截断阶的二次同余

设 \(T_n=\sum_{i=1}^n2^{-i}/i,\ Q_p=(2^{p-1}-1)/p\)。对 \(2p\le n<3p\)，
\[
 \frac{X_n-Y_n}{X_n-2Y_n}\equiv16pT_n-8-16pQ_p\pmod{p^2}.
\]
于是 \(2D/3<p\le D\) 时
\(p b_1\equiv C(16pT_{2D}-8-16pQ_p)\bmod p^2\)。
这里 \(Q_p\) 仍随素数改变。

先取 \(n=2p\)。由 \(\binom{2p}p=2\prod_{i=1}^{p-1}(1+p/i)\equiv2\bmod p^2\)，左边为 \(2-4pQ_p\) 模 \(p^2\)。又
\(T_{p-1}\equiv Q_p\bmod p\)，可由
\(1-x^p-(1-x)^p\equiv p\sum_{j=1}^{p-1}x^j/j\bmod p^2\)
代入 \(x=1/2\) 得到。将 \(pT_{2p}\) 按两个长度 \(p\) 的区间分开，抽出下标 \(p,2p\) 的两项，得
\(pT_{2p}\equiv5/8+3pQ_p/4\bmod p^2\)。
故初值相符。此后每一步两尾和的增量皆为 \(2p(T_{n+1}-T_n)\) 模 \(p^2\)，代入商式即得。上面的[检验](../check_gamma_cotangent_gap.py)也验证了这条同余。
