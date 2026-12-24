# 在保留局部标记时逼近同一个实端值

[OpenAI 原文](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 在讨论两条分支时，要求同一标记并使用算术下界把逼近提升为等式。下面只研究有理数模型，检验在这个模型中维持标记的分母代价。

取[半阶](gamma_quantum_digit_zh.md)的 \(D=(p-1)/2,\ M=p^{p-1},\ u\equiv a_p\bmod M,\ h=\lfloor\log_2(p-1)\rfloor\)。记
\[
 S_r=R_{pD+r},\quad T_r=-2(pH_r-H_D)/(p-1),\quad
 A=S_{2^h}-h(S_{2D}-S_D),\quad X=T_{2^h}-h(T_{2D}-T_D)=a/b
\]
并取 \(a/b\) 最简，\(b>0\)。有 \(p\nmid b,\ \log b=O(p)\)。令 \(\epsilon=X-A\)。则
\[
 \epsilon>0,\qquad \log(1/\epsilon)=2p\log p+O(p).
\]
事实上[权重估计](gamma_quantum_hermite_zh.md)对这里的 \(D\) 仍成立。令 \(E_r=T_r-S_r\)，则 \(E_{r+1}<E_r/2\) 对充分大的 \(p\) 成立，故 \(\epsilon\ge h E_D/2\)。\(E_D\) 的第一项含有权重比 \((pD)^2(D!/(p+D)!)^2\)，其调和数差至少 \(p/(p+D)\)，归一化分母至多 2。由此得下界，上界沿用 \(O(p^4(\log p)^2/(p!)^2)\)。

## 最小分母的渐近等价式

置 \(g=\gcd(a-bu,M)\)。在所有满足
\[
 p\nmid q,\quad n\equiv qu\bmod M,\quad
 \left|\frac nq-A\right|\le\epsilon/p,\quad q>0
\]
的整数对中，最小分母满足
\[
 \boxed{\quad q_{\min}\sim\frac{g}{b\epsilon}.\quad}
\]
下界来自 \(aq-bn\) 是正的 \(g\) 倍数，且 \(aq-bn\le bq\epsilon(1+1/p)\)。

为构造上界，取 \(q_*=g/(b\epsilon)\)，求解
\[
 (a-bu)q\equiv g\pmod {bM}.
\]
因为 \(\gcd(a-bu,b)=1\)，解为模 \(bM/g\) 的一个剩余类。当 \(g<M\) 时该类模 \(p\) 非零。当 \(g=M\) 时步长为 \(b\)，跳过 \(p\) 的倍数即可。因此可取 \(q\ge q_*\) 且 \(q-q_*\le 2bM/g\)，令 \(n=(aq-g)/b\)。这给出所需局部同余。又
\[
 0\le \frac nq-A=\epsilon\frac{q-q_*}q
 \le 2b^2 M\epsilon^2/g^2=o(\epsilon/p),
\]
因为 \(b^2 M\epsilon=\exp(-p\log p+O(p))\)。并且 \(\gcd(n,q)\mid g\)，故为最简分数。

## 小素数的核验

[精确分数检验](verify_gamma_quantum_digit.py)也处理小素数。写 \(aq-bn=kg\)，则对每个 \(k\ge1\) 只需检查
\[
 \frac{kq_*}{1+1/p}\le q\le\frac{kq_*}{1-1/p},\qquad
 q\equiv k((a-bu)/g)^{-1}\pmod{bM/g}.
\]
跳过 \(p\) 的倍数，一旦下界超过已找到的最小分母即可停止。对 5 到 53 的 14 个素数分别检验两类，\(p=5\) 的最小分母对应 \(k=34,8\)，\(p=7\) 对应 \(11,16\)，其余所测均对应 1。顺序为修正类、原类。

半阶原式与 \(u\) 相差 \(2p^{p-2}\bmod M\)。上述构造保留 \(A\) 的精细实端近似，同时将局部类改为 \(u\)。若要求保留原类，只需将 \(u\) 换成 \(u+2p^{p-2}\)。两者的 \(g\) 均至少为 1。即使允许在两类之间选择，任何符合实端误差的有理数均有
\[
 \log q\ge2p\log p-O(p).
\]
这里允许 \(A\) 为负，正号只用在 \(X-A\) 与 \(aq-bn\) 上。
又 \(A+2\gamma\sim(2-1/\log2)(\log p)/p\)，所以 \(|n+2q\gamma|/M\to\infty\)。这里的限制针对将 \(A\) 的误差控制在 \(\epsilon/p\) 内的有理替代值。粗到 \(O(1/p)\) 的误差下，前文取整法已给出更小的分母。两条分支的标记可以在数值上匹配，但这个构造还缺少把实端关系转成精确等式所需的误差界。

## 一元多项式的间隙

令 \(P\in\mathbb Z[T]\) 非零，次数 \(1\le e<p\)，系数绝对值之和为 \(H\)。假设对所有整数 \(j\) 有 \(M^e\mid P(u+Mj)\)。若 \(P(X)\ne0\)，则
\[
 |P(X)|\ge(g/b)^e .
\]
事实上，插值给出 \(P(u+Z)=\sum_i c_i M^{e-i}Z^i\)，其中 \(c_i\) 为整数。代入 \(X\) 并乘 \(b^e\) 后每项均被 \(g^e\) 整除。

若 \(P(X)=0\)，设根重数为 \(k\)。则
\[
 H\ge\big(\max(|a|,b)M/g\big)^k .
\]
由 Gauss 引理可写 \(P=(bT-a)^kQ\)，其中 \(Q\) 为整系数多项式。代入 \(T=u+MZ\) 后，第一因子的系数最大公因数的 \(p\) 部分为 \(g^k\)。由多项式内容的乘法性，\(Q(u+MZ)\) 的系数均被 \(M^e/g^k\) 整除。反代 \(Z=(T-u)/M\)，由 \(\deg Q=e-k\) 得 \(Q\) 全部系数被 \((M/g)^k\) 整除。对 \(P\) 取单变量 Mahler 测度即得所述下界。

因此，若 \(H<\max(|a|,b)M/g\)，且 \(e 3^{e-1}H\epsilon\le (g/b)^e/2\)，则
\[
 |P(A)|\ge\tfrac12(g/b)^e .
\]
这里对充分大的 \(p\) 用了 \(|X|,|A|\le3\)。这一推论的前提包含整个同余类的整除性。单凭实端等式 \(P(-2\gamma)=0\) 无法套用该推论。尤其在有理候选点 \(b_0/c_0\ne0\)，线性式 \(c_0T-b_0\) 在 \(u\) 处对充分大的 \(p\) 为单位。
