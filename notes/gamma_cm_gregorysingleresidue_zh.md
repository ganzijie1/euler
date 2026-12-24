# 每个素数长度只取一个起始余数

沿用[多项式判据](gamma_cm_gregorypolysample_zh.md)的 \(\mathcal P_X,V,K\)。取[最小初段](gamma_cm_gregoryminimalearly_zh.md)在 \(k=1\) 时的值 S，记 \(D=D_{J+1}, B=B(p)\)。定义
\[
 R=\frac{D(B-S)}p\bmod D,\qquad 0\le R<D.
\]
由首行同余 \(D(S-B)\equiv0\bmod p\)，R 为整数。对任意 \(1\le k\le K\)，初段直接取 kS。因 K 是 X 的多项式，误差仍为 \(\exp(-\Omega(\sqrt p\log p))\)。

以 \([x]=\lfloor x+1/2\rfloor\) 统一取整，则可取最终校正余数
\[
 c'(k)=[MkR/D]\bmod M,\qquad M=2(p-1)(p-2).
\]
事实上设 \(S_*\) 是初段 kS 按[逐行进位](gamma_cm_gregorycarry_zh.md)后的值。取 \(C=M(kB-S_*)/p\in\mathbb Z\)，则
\[
 C+[M(S_*-kS)/p]=[Mk(B-S)/p].
\]
这在半整数处仍精确成立。逐行进位不必实际执行。若另行对每个 k 构造初段，舍入可能在临界点处相差一格，以上采用统一倍乘的约定。

## 一个整数距离的必要充分条件

对每个固定正整数 j，定义
\[
 U_{p,j}=\min_{a\in\mathbb Z}|j(pR-BD)-apD|.
\]
则 \(\gamma\) 无理当且仅当对每个固定 j，
\[
 \frac{\#\{p\in\mathcal P_X: X^3V^2\,U_{p,j}\le pD\}}
 {\#\mathcal P_X}\longrightarrow0 .
\]
确实 \(U_{p,j}/(pD)=\|jS/p\|\)，它与 \(\|jB\gamma\|\) 相差超多项式小量。若 \(\gamma\) 有理，取其分母 j 则所有充分大的长度均被计入。若无理，用[同一既约分数的间距证明](gamma_cm_gregorypolysample_zh.md)，阈值放大到 \(2X^{-3}V^{-2}\) 不影响结论。

这也表明压缩判据的限制。取模 p 有 \(j(pR-BD)\equiv-jBD\ne0\)，故 \(U_{p,j}\ge1\)，但所需下界还含很大的 D。单独利用这一条模 p 的非零性不足以证明无理性。

## 能任意调整的模数

固定 \(0<\varepsilon<1/2\)。允许在末段用整数线性组合改变 S，要求 \(D|\Delta S|\le p H\)，其中 \(H=\lfloor D\varepsilon\rfloor\)。由[进位步长](gamma_cm_gregorycarry_zh.md)，所有可用偏移恰为 \(ip/D,\ -H\le i\le H\)。因此 R 恰平移 \(-i\bmod D\)，而 \(S/p\) 的实误差只增加至多 \(\varepsilon\)。

设 \(m\mid D\)。其中任意给定的 R 模 m 剩余类，恰好能在所有初值上保证取到，当且仅当 \(m\le2H+1\)。这是连续整数区间覆盖全部剩余类的充要条件。若再有 \(\gcd(j,m)=1\)，则 \(j(pR-BD)\) 模 m 也能任意调整。可取 \(\varepsilon=\exp(-c'\sqrt p\log p)\)，其中 \(c'\) 小于初段误差指数的常数。于是即使模数接近 D，只要在该范围内，指定其全部局部剩余类仍与原有超多项式精度相容。

这里的自由度允许使用任意高度的末段修正。要由特定初值的同余获得整数距离下界，还须利用具体构造给出的额外约束。
