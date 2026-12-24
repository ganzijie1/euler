# 固定倍长度时的最小次数和模 p 的全部例外

沿用[整格商群](gamma_dwork_logisticpowers_zh.md)，设 \(b\ge2(a+N),\ K=\lfloor b/(N+1)\rfloor\ge10^6\)。记 \(m_p\) 为 b 以内最高 p 幂。在[伯努利权重](gamma_dwork_logisticresidue_zh.md)的矩方程下，忽略高度和实逼近误差，最小代数次数恰为
\[
 d_*=\prod_{m_p\le N+1}m_p .
\]
证明只需判明商群的素因子，无须知道其全部高阶扭元。

## 模 p 秩

从 G 到 \(\mathbb F_p\) 的同态等价于 \(1,\ldots,b\) 上完全可加且能用次数不高于 N 的二项式多项式表示的函数。这里用了[倍增延拓](gamma_dwork_logisticindex_zh.md)。反向由任一此类函数在素数上的值定义同态。若 \(p\le K\)，主分量为零，且 \(m_p>b/p\ge N+1\)。以下 \(p>K\)。

设 \(h\) 为不超过 N 的最大 p 幂，允许 \(h=1\)。由[斜率引理](gamma_dwork_logisticslopes_zh.md)，单位上的值是 \(\lambda q_p\)。又
\[
 U(t)=F(ht)-F(h)
\]
模 p 为次数至多 \(D=\lfloor N/h\rfloor<p\) 的通常多项式，由二项式展开可见。它在 \(1,\ldots,R\) 上为 \(F(t)\)，其中 \(R=\lfloor b/h\rfloor\ge KD\)。

因此 \(1\le t\le R,\ p\nmid t\) 时 \(U(t)=0\)。具体地，若 \(p>20(D+1)\)，用[互素分数插值](gamma_dwork_logisticpolylog_zh.md)归纳到 \(k=D+1\)，分子范围取 \(\lfloor\min(p,R)/k\rfloor\)，每次互素对超过 D 个。故 \(U(1),\ldots,U(D+1)\) 全零。若 \(p\le20(D+1)\)，则 \(R\ge2p\)，普通模 p 多项式在单位上由短周期乘子归纳给出加法同态，故单位上为零。此处不能直接断言 U 在零剩余类上也消失。

当 \(m_p>N+1\) 时，\(R\ge p\)。若 \(D=p-1\)，则 \(N+1\ge(p-1)h+1\)，仍可能 \(N+1<ph\)。此时 F 在所有单位上为零，因为 \(1,\ldots,p-1\) 上的 U 已经为零，且 \(q_p(p-1)=1\)。故 F 在所取区间上等于 \(F(p)v_p\)。由[最后差分](gamma_dwork_logisticpowers_zh.md)，\(m_p-1>N\) 阶的系数是单位乘 \(F(p)\)，故 \(F(p)=0\)。此论证对 \(D<p-1\) 也成立。

当 \(m_p=N+1\) 时，同样 \(R\ge p\)，F 只能是赋值的倍数，且该倍数任意。当 \(m=m_p\le N\) 时 \(h=m,\ R<p\)，U 为零，故可能有非零 \(\lambda\) 的必要条件是
\[
 q_p(t)=0\qquad(1\le t\le\lfloor b/m\rfloor).
\]
在这个条件下，另一个完全可加函数 \(Q(n)=q_p(n/p^{v_p(n)})\) 在 \(1,\ldots,b\) 上的最小二项式次数恰为
\[
 J=2m-m/p-1.
\]
事实上 \(m=p^s\)。对 \(0\le i<s\)，在第 i 位非零、全部更低位为零的数上，令该位和下一位为 x 和 y。此层的 Q 等于 \(q_p(x)-y/x\)，单位以外补零。其数字多项式写作
\[
 \prod_{j<i}(1-x_j^{p-1})\big(B(x)-yx^{p-2}\big)
\]
其中 B 是在模 p 全部点上插值的次数至多 \(p-1\) 的多项式，\(B(0)=0\)。最高加权次数为 \((2p-1)p^i-1\)，由含 y 的项独自达到。数字多项式中各变量次数小于 p，按 \(\binom{x_j}{r}\) 三角展开，由 \((1+T)^{p^j}=1+T^{p^j}\bmod p\) 逐位合并，故加权次数就是二项式次数。更高赋值的数由必要条件知 Q 为零。合并各层得到 J，且 \(J<b\)，所以其最高差分能在给定区间上检测到。

由此，\(m_p\le N+1\) 时模 p 秩至少 1，恰在上述费马商条件成立且 \(N\ge J\) 时为 2。这里没有假定存在满足条件的大素数。

## 最小代数次数

前面证明 G 的素因子恰为 \(m_p\le N+1\) 的 p。令 \(B=2D_N/d_*\)，其中 \(D_N=\operatorname{lcm}(1,\ldots,2N+1)\)。对这些 p，\(v_p(D_N)=v_p(m_p)\)，且 p 为奇数。因此 B 与 \(|G|\) 互素。乘 B 是 G 的自同构，任意初始权重的指数向量在 G 内均可表示为某个向量的 B 倍。两向量之差由整矩核实现，故同时使所有指数被 B 整除，次数整除 \(d_*\)。反向整除由[强制剩余类](gamma_dwork_logisticresidue_zh.md)给出。
