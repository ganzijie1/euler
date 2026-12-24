# 允许代数修正时的次数与高度

沿用[最小修正高度](gamma_dwork_repair_zh.md)的记号。令 \(K\) 为次数 \(d\) 的数域，\(t\in K^\times\)。对每个 \(p\notin S\) 和每个嵌入 \(\sigma:K\to\overline{\mathbb Q}_p\) 要求
\[
 \ell_{p,b}(\sigma(t)n!)\in p\mathcal O_{\mathbb C_p}.
\]
对数用标准 Iwasawa 对数加上指定的赋值项。以下取 \(h\) 为绝对对数 Weil 高度。

## 取范数与开根

令 \(B_{n,d}\) 是对 \((n!)^d\) 作有理修正的最小高度。则
\[
 h(t)\ge B_{n,d}/d.
\]
事实上对全部嵌入求和，便得 \(\ell_{p,b}(N_{K/\mathbb Q}(t)(n!)^d)\in p\mathbb Z_p\)，而范数高度至多 \(dh(t)\)。

若 \(d\) 的素因子都在 \(S\)，这一界在允许次数整除 \(d\) 时达到。取达到最小高度的有理数 \(z\)，令 \(t^d=z\)。每个局部对数乘以 \(d\) 都等于已满足整性的有理输入的对数，且 \(p\nmid d\)，故 \(t\) 满足全部条件。其高度为 \(h(z)/d\)，次数至多 \(d\)。这里可取正的 \(z\) 和正实根，次数整除 \(d\) 的说明见下段。

若正实根次数为 \(e\)，其全部共轭与它的比值是单位根。因此范数的绝对值是 \(t^e\)，为有理数。\(t^{\gcd(e,d)}\) 也为有理数，由最小次数得到 \(\gcd(e,d)=e\)。反向对次数整除 \(d\) 的任意解，可把该次数的范数取相应整数幂，仍满足局部整性且高度至多 \(dh(t)\)。

## 统一增长律

令 \(R=n/d\)。当 \(R\to\infty\) 时有
\[
 \frac{B_{n,d}}d
 =\frac n2(\log R-\log\log R)+(\gamma-1)n+o(n).
\]
记 \(L=\log R,\ X=\sqrt{dnL},\ w_p=v_p(n!)\)。当 \(x\asymp X\) 或 \(x=2\sqrt{dn}\) 时，\(x=o(n)\) 且 \(x\ge\sqrt n\)。与[普通阶乘](gamma_dwork_repair_zh.md)相同，
\[
 T(x)=\sum_{p>x}w_p\log p=n(\log(n/x)+\gamma-1)+o(n).
\]
估计小素数赋值的总误差为 \(O(x\log n/\log x)=O(x)\)。

上界在 \(p\le cX\) 处取非负修正，\(0<c<1\) 固定。分子对数除以 \(d\) 至多 \((c^2/2+o(1))nL\)。其余处取 \(-dw_p\)，分母对数除以 \(d\) 为 \(T(cX)\)。令 \(c\uparrow1\)。

下界取 \(\rho=1/L\)，在 \(p>2\sqrt{dn}\) 时 \(dw_p<p\)。由加权分子与分母对数得
\[
 B_{n,d}/d\ge
 \sum_{2\sqrt{dn}<p\le n}
 \left(\min(\rho p/d,w_p)-\rho w_p\right)\log p .
\]
在 \(p>X\) 时最小值为 \(w_p\)，在 \(p\le X\) 的求和区间内与 \(\rho p/d\) 相差至多 1。故下界为
\[
 T(X)+\frac1{dL}\sum_{2\sqrt{dn}<p\le X}p\log p
 -\frac{T(2\sqrt{dn})}{L}+o(n)=T(X)+o(n).
\]

特别地，次数 \(d=o(n)\) 的修正必有 \(h(t)/n\to\infty\)。另一方面取 \(n\le d<2n\) 的二次幂，对每个 \(p\le n\) 选 \(-dw_p\bmod p\) 的绝对值最小代表为 \(v_p(z)\)，其余取零。开根即得次数至多 \(2n\) 且高度 \(O(n)\) 的修正。

这表明仅从局部整性和线性高度界寻求矛盾时，控制数域次数十分重要。若比较允许次数随样本线性增长，上面的构造能对每个非零有理候选值完成这些局部修正。此处没有证明实际周期比较会产生满足这些条件的 \(t\)。
