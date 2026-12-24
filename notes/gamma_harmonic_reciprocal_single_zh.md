# 单底数的倒数项判据

用[调和数检验](gamma_harmonic_reciprocal_test_zh.md)中的 \(R_2(n,m)\)。任取固定 \(0<\epsilon<1/5\)，则 \(\gamma\) 无理等价于
\[
 \left\|R_2(n,m)-\frac{s}{n}\right\|<n^{-1-\epsilon},
 \quad s=\pm1,\qquad 1\le |m|\le n\lceil\log_2 n\rceil
\]
在无穷多个正整数 \(n\) 上可解。

记 \(\alpha=\log2\)。有理情形仍由前文的曲线周期反幂估计排除，允许的新系数范围只将调和数误差改成 \(O((\log n)^2/n^3)\)。

## 三个数有理线性无关时

假设 \(1,\alpha,\gamma\) 有理线性无关。选 \(A>2\) 使 \(\epsilon<1/(2A+1)\)。取 \(V=2^j,\ U=\lfloor V^A\rfloor\)，由两变量抽屉法取不全为零的整数 \(u,v\) 及整数 \(w\) 满足
\[
 0<|t|=|u\alpha+v\gamma-w|\le1/(UV),\qquad |u|\le U,\quad|v|\le V.
\]
将三元组约成本原并固定符号。由 \(\|h\alpha\|\gg_\eta |h|^{-1-\eta}\) 对任意 \(\eta>0\) 成立，取 \(\eta<1/A\) 即得充分大时 \(v\ne0\)。

若每个充分大尺度都有 \(|u|\le V\)，记下一尺度的三元组为 \((u',v',w')\)。消去 \(\gamma\) 得
\[
 |(uv'-u'v)\alpha-(wv'-w'v)|\ll V^{-A}.
\]
左端第一系数至多 \(4V^2\)，故再用 \(\log2\) 的估计并取 \(2+2\eta<A\)，知两整数系数都为零。于是两个本原三元组相同。若最终恒定，则固定的非零 \(|t|\) 必趋于零，矛盾。

所以有无穷多尺度可取 \(u>V\)，必要时整组换号。取 \(L\) 最接近 \((u|t|)^{-1/2}\)，\(n=Lu,m=Lv\)，\(s=\operatorname{sgn}(t)\)。则 \(L\gg\sqrt V,\ n\ll L^{2A+1}\)，且
\[
 \|n\alpha+m\gamma-s/n\|\ll(nL)^{-1}.
\]
因此得到所需精度，且该情形已经满足 \(|m|\le n\)。

## 仅有两个独立数时

若 \(\gamma\) 无理而上面三数相关，则 \(\gamma=(a\alpha+b)/d\)，其中 \(a,b,d\) 为整数，\(ad\ne0\)。取 \(\alpha\) 的收敛分数 \(p/q\)，令 \(t=q\alpha-p\)。取正整数 \(n\equiv q\bmod |a|\)，使 \(n\ne q\) 且 \(|n-1/|t||\le2|a|\)。因 \(1/|t|>q\)，这样的 \(n\) 存在，且 \(q\le n+O_a(1)\)。令 \(m=d(q-n)/a,\ s=\operatorname{sgn}(t)\)。则 \(0<|m|\ll_{a,d} n\)，并且
\[
 n\alpha+m\gamma=q\alpha+b(q-n)/a,\qquad
 \|n\alpha+m\gamma-s/n\|\ll_a n^{-2}.
\]
这就证明了另一种情形。

## 有限核对和缺口

[精确检验](verify_gamma_harmonic_reciprocal_test.py)以 \(\epsilon=1/10\) 检查 \(8\le n\le128\)，在更窄的 \(1\le|m|\le n\) 中每个下标都找到了可行值，底数 2、3 各 121 组。无穷多次成立仍未知。相邻尺度的论证用到了本原三元组不能永久固定。如果 \(\gamma\) 有理，取 \(u=0\) 就有固定的精确关系。
