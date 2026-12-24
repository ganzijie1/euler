# 费马商强制的差分位置

沿用[最高素数幂](gamma_cm_gregoryjetpowers_zh.md)记号，令 q 为奇素数。记
\[
 f(a)=\frac{u^{q-1}-1}q\bmod q,\quad u=a/q^{v_q(a)},\qquad
 h(a)=\begin{cases}f(a)&q\nmid a\\0&q\mid a.\end{cases}
\]
令 \(A_j=\Delta^j h(1)\bmod q\)。则 \(f\) 完全加性，且
\[
 \sum_{i\ge0}\Delta^i f(1)Z^i
 =\sum_{l\ge0} Z^{q^l-1}\sum_{j=0}^{2q-2} A_j Z^{jq^l}
 \quad\text{在 }\mathbb F_q[[Z]]\text{ 中}.
\]
事实上 \(f(a)=\sum_{q^l\mid a}h(a/q^l)\)。对每项作二项变换并用特征 q 的 Frobenius 公式即得。又 \(\Delta^q h(a)=h(a+q)-h(a)=-a^{q-2}\) 模 q，给出次数界与 \(A_{2q-2}\ne0\)。有
\[
 A_{q-2}=-\sum_{a=1}^{q-1}a h(a)=-1/2\bmod q,
\]
第一步用 \(\binom{q-2}{a-1}\equiv(-1)^{a-1}a\)，第二步配对 \(h(q-a)=h(a)+1/a\)。

任取 \(c\in\mathbb F_q\)，将上式减去 \(c\sum_{l\ge1}Z^{q^l-1}\) 并只保留次数小于 N 的部分。若所得次数为 \(r>0\)，则 \(q\mid g_{r,N}\)。因为 \(f-cv_q\) 完全加性，应用 Newton 展开即可。

特别地若 \(Q\le N<Q+Q/q\)，取 \(c=A_{q-1}\)，则
\[
 r=(q-1)Q/q-1 .
\]
这是因为 \(A_0=0\)，低层的最大次数至多 \((2q-1)Q/q^2-1\)，最高层由 \(A_{q-2}\) 给出。比如 \(N=100,\ q=3\) 强制第 53 阶被 3 整除。

## 大素数的分母跳跃

设 \(N=p\ge11\) 为素数，\(\sqrt p<q<p\)，\(q\ge5\)。取 \(c=A_{q-1}\)。则上述最高非零次数 r 永远与 q 的分母跳跃错开。事实上写 \(b=\lfloor(p-1)/q\rfloor\)。若 \(b=1\)，则 \(q+1\le p<2q\)。对 \(0\le j\le q-2\)，\(A_{q+j}=(-1)^{j+1}/(j+1)\ne0\)，由 \(\Delta^j(1/a)|_{a=1}=(-1)^j/(j+1)\) 得到。故 \(r=p-1>q\) 已越过最后一个跳跃。若 \(b\ge2\)，且存在 \(1\le j\le b-1\) 使 \(A_j\ne0\)，取最大者，则 \(r=(j+1)q-1\equiv j\not\equiv b\bmod(q-1)\)。若不存在，则 \(r=2q-2\)，且 \(b<q-1\)，因为 \(A_{q-2}\ne0\)。再用[跳跃位置公式](gamma_cm_gregoryjetpowers_zh.md)即得。
