# 加入固定常数的全部有理次幂后的精确次数

继续采用[固定权重论证](gamma_cm_dickmanweighttower_zh.md)的周期轨道假设 (O) 和记号。设
\[
 K=L(c_i^{1/m}:1\le i\le s,\ m\ge1).
\]
存在一个固定正整数 N，使每个最简正有理数 \(a/n\) 均满足
\[
 [K(\Gamma(a/n)):K]=n/\gcd(n,N).
\]
因此对 \(n=2^k\) 至多损失固定层数。

## 有界分母

由 Beta 乘积和递推，\(r\bmod 1\mapsto \Gamma(r)\bmod K^\times\) 是从 \(\mathbb Q/\mathbb Z\) 出发的同态，这里取正代表。若核中含阶 n 的元素，则含 \(1/n\)。设 \(n\ge2\)，取 n 的某个倍数 m，使
\(\Gamma(1/n)\in L(c_1^{1/m},\ldots,c_s^{1/m})\)。
对这一有限扩张使用前节特征向量论证，得
\[
 \Gamma(1/n)=x\prod_i c_i^{b_i/m},\qquad x\in L^\times.
\]
取 m 次幂，再取范数及特化，
\[
 A_n^{dm/n}=X^m\prod_i C_i^{b_i},
 \qquad A_n=\Gamma(1/n)^n.
\]
其中 d 及各 \(C_i\) 与 m、n 无关。任意 \(h\in(\mathbb Z/n)^\times\) 取最小正代表，乘 h 仍置换所有非零剩余类，故前节计算仍给出 \(v_h(A_n)=n-h\)。两边取阶再除以 m 得
\[
 -dh/n\equiv\sum_i (b_i/m)v_h(C_i)\pmod{\mathbb Z}.
\]
左边恰有 \(\varphi(n/\gcd(n,d))\) 个值，因为单位群向约数模的单位群满射。右边仍只有有界多种可能，至多 \(B=\prod_i(2B_{C_i}+1)\) 个。由 \(\varphi(u)^2\ge u/2\) 得 \(n\le 2dB^2\)。该初等不等式逐素数幂相乘即可，唯一小于 1 的局部比值 \(\varphi(p^k)^2/p^k\) 来自 \(2^1\)。

于是核为有限群，设阶为 N，必为 \((\frac1N\mathbb Z)/\mathbb Z\)。像中对应元素的阶即 \(n/\gcd(n,N)\)。由于 K 含所有单位根，Gamma 值的共轭均为其单位根倍数，Galois 群阶就是使其幂落回 K 的最小正指数，结论成立。

## 对多变量函数的推论

在[有限生成系数域的证明](gamma_cm_dickmanfinitebase_zh.md)中，允许每个系数芽在有理点取值于某个如上 K。有限组合仍可统一选 K。原来证明中的阈值 D 可替换为 N，故任意有理函数参数 Gamma 族的超越次数公式仍成立。这类系数允许任意有限个 \(\exp(b f(\mathbf t))\)，其中 b 为复常数，f 为在原点正则的有理系数有理函数。

特别地，去掉一次项的 \(D(t)\) 与原 \(R(t)\) 相差的因子已经落在扩大后的系数域，两者具有完全相同的独立性表现。
