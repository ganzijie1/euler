# 消对数差分的首项系数

设 \(E(X)=\sum_{1\le a\le N}c_aX^a\) 为整数多项式，\(\sum c_a\log a=0\)，且 \((1-X)^r\mid E,\ r\ge1\)。令所有可能的 \([z^r]E(1-z)\) 构成的理想为 \(g_{r,N}\mathbb Z\)，取非负生成元。

## 大素数的强制因子

对任意素数 \(q>\sqrt N\) 有
\[
 (q-1)\mid r\quad\Longrightarrow\quad q\mid g_{r,N}.
\]
事实上由对数消去和质量为零有 \(\sum_{q\mid a}c_a=0\)，于是对原始 q 次单位根 \(\zeta\)，
\[
 \operatorname{Tr}_{\mathbb Q(\zeta)/\mathbb Q} E(\zeta)
 =q\sum_{q\mid a}c_a-E(1)=0 .
\]
写 \(r=b(q-1), E=(1-X)^r G\)。在唯一的 q 上素理想模 \(1-\zeta\) 下，\((1-\zeta^j)^{q-1}/q\) 对 \(1\le j<q\) 都是单位且有相同剩余类，由比值约化为 \(j^{q-1}\) 得到。因此将迹除以 \(q^b\) 并约化，得到 \((q-1)u^bG(1)=0\bmod q\)，其中 u 是非零剩余类。首项系数即 \(G(1)\)。

## 伸缩上界

若 \(T=\lfloor N/(r+1)\rfloor\ge2\)，则
\[
 g_{r,N}\mid\gcd_{2\le t\le T}(t^r-1).
\]
使用 \(X(1-X)^r-X^t(1-X^t)^r\) 即得。若 \(q>\sqrt N\) 为奇素数，\(q-1\mid r\)，且某个 \(2\le t\le T\) 满足 \(q^2\nmid t^{q-1}-1\)，则 \(v_q(g_{r,N})=1\)。因为 \(r/(q-1)<q\) 由 \(r+1\le N/2\) 得到。若某个允许的 t 满足 \(t^r\not\equiv1\bmod q\)，则 q 不出现。

特别地，\(N\ge(r+1)^2\) 时 \(g_{r,N}=1\)，由多项式根数上界直接得到。

## 实际计算

消对数且质量为零的整数关系有基
\[
 X^a-\sum_{q\mid a} v_q(a)X^q+\left(\sum_{q\mid a}v_q(a)-1\right)X
\]
其中 a 遍历合数。按 \(1-X\) 的幂排成矩阵，取行 Hermite 标准形。若第 r 列为主元列，其正主元即 \(g_{r,N}\)，否则生成元为零。强制因子只在同时整除[相邻分母比](gamma_cm_gregoryradix_zh.md)时阻碍逐行自由取值。

## 第二层与 q 的倍数上的对数

取奇素数 \(q>\sqrt N\)，置 \(r=b(q-1)\)，其中 \(1\le b\le q-2\)。写 \(g(E)=[z^r]E(1-z)\)。在 q 进数中有
\[
 \boxed{\displaystyle
  \sum_{q\mid a}c_a\log_q((a/q)^{q-1})
  \equiv \frac{(-1)^b}{b} r!\,g(E)\pmod {q^{b+1}} .}
\]
这里 \(\log_q\) 表示 \(1+q\mathbb Z_q\) 上的 q 进对数。令 \(F_j=\sum_{q\nmid a}c_a(a^{q-1}-1)^j\)。由于 \(\sum_{q\mid a}c_a=0\)，所有倍数在该和中被删去的部分均被 \(q^{q-1}\) 整除。由前 r 阶以下幂矩消失，有 \(F_j\equiv0\bmod q^{b+1}\) 对 \(1\le j<b\)，并有 \(F_b\equiv r!g(E)\bmod q^{b+1}\)，这里 r 为偶数。展开单位部分的对数，其 j 次项在 \(j>b\) 时赋值至少 \(j-v_q(j)\ge b+1\)。最后消去对数意味着所有下标剥去 q 因子后的加权乘积等于 1，故得到公式。

因 \(v_q(r!)=b-1\)，可知 \(q^2\mid g(E)\) 等价于左端被 \(q^{b+1}\) 整除。特别是 \(q>N/2\) 时只可能有下标 q，且 \(c_q=0\)，所以 \(q^2\mid g_{q-1,N}\)。这一特例也可由单位上的费马商 \((a^{q-1}-1)/q\bmod q\) 直接相加得到。
