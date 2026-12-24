# 中间区间保留截断和的全部分母

令 \(N=p\) 为素数，\(n=p-1,\ I=[\lceil p/8\rceil,\lfloor3p/4\rfloor]\)。对支撑于 I 的整数列要求质量和对数均消失，记截断和模 1 的像阶为 \(D_I\)。设 \(D_1\) 为[相邻分母](gamma_cm_gregoryradix_zh.md)中的第一阶公共分母。对 \(X<p\le2X\)，除至多 \(O(\log^3 X)\) 个素数外，有
\[
 D_I=D_1\quad(p\ne q(q-1)+1\ \text{对所有素数 q}).
\]
下文先证明这个范围。全局的额外因子见[对数条件指数](gamma_cm_gregorylogfull_zh.md)。本结论没有限制实现各剩余类所需的系数大小。

## 从中部关系恢复乘法关系

假设 \(q\mid D_1/D_I\)，置 \(e=v_q(D_1)\)，
\[
 h(a)=q^e(S_a-S_1)\bmod q,\quad 1\le a\le p .
\]
该函数不恒零，由整三角反演即得，且 \(h(1)=0\)。若 h 在 I 上消去全部质量和对数均为零的关系，则在 I 上
\[
 h(a)=c+f(a)
\]
其中 f 为取值于 \(\mathbb F_q\) 的完全加性算术函数。这里要注意整数关系模 q 的饱和性。对基数 q 本身以外的素数也须考虑。区间中每个不超过 \(p/2\) 的素数的对数与单位质量都可由[中部代表](gamma_cm_gregorymuntz_zh.md)整实现。大于 \(p/2\) 的素数只出现在其自身列，可直接指定函数值。故存在所需分解。

以下将证明 h 在全部下标上由一个次数 \(t\le\min(q-1,2\sqrt p)\) 的非零多项式给出。在 I 中同时有 \(a,2a\in I\) 的连续 a 足够多，因此 \(h(2a)-h(a)=f(2)\) 为多项式恒等式。代 0 得 \(f(2)=0\)。将所有更小 a 乘 2 的幂移入 I 得 \(h(a)=c+f(a)\) 对 \(1\le a\le b=\lfloor3p/4\rfloor\) 均成立，故 \(c=0\)。

若 \(q^2\le b\)，则 \(h(qa)=h(q)+h(a)\) 对 \(1\le a\le q\) 成立，而 \(h(qa)=h(q)\)，矛盾。若 \(q^2>b\)，对每个满足 \(m(t+1)\le b\) 的正整数 m，\(h(ma)-h(a)=h(m)\) 是多项式恒等式。代 0 得 \(h(m)=0\)，从首项比较得 \(m^t=1\bmod q\)（此处 t 为实际次数）。若 \(t\le3\)，取 \(m=2\) 得矛盾。若 \(t\ge4\) 且 \(t\le n/q\)，则 \(b/(t+1)>q/2\) 对充分大 p 成立，故 \(X^t-1\) 的根占乘法群一半以上，必有 \(t=q-1\)。此时 h 在所有非零元上为零，因这些 m 生成乘法群。

## 最高层及例外

当 \(q>10\log X\)，由[首行估计](gamma_cm_gregoryfirstsize_zh.md)最大位置 i 唯一且为 q 倍数。令 \(t\in[1,q-1]\) 与 i 模 \(q-1\) 同余。[最高赋值规则](gamma_cm_gregoryhalf_zh.md)给 \(v_q(T_t)=-e\)，之后各项至少高一层，故
\[
 h(a)=\sum_{j=1}^t(-1)^j\binom{a-1}j q^e T_j\bmod q
\]
次数恰为 t。因为 \(i/q\equiv i\bmod(q-1)\)，有 \(t\le i/q\le n/q\)，从而 \(t\le\sqrt n\)。

如果 \(q^2>b,\ t=q-1\)，则 \(i=q(q-1)\)，因 \(n<4q^2/3+O(1)\)。若 \(n\ge q^2\)，位置 \(q^2\) 得分更高，故 \(n=q(q-1)+u,\ 0\le u\le q-2\)（\(p=q^2\) 不为素数）。若 \(u>0\)，由[首层计算](gamma_cm_gregorylogindex_zh.md)，\(q^e T_u\equiv-1/u\ne0\)。而 h 在 \(1,\ldots,q-1\) 上为零会迫使这些低阶系数均为零。只剩已排除的 \(u=0\)。

当 \(q\le10\log X\)，令 \(k=\lfloor\log_q n\rfloor\)。若
\[
 e> k+\lfloor n/(q(q-1))\rfloor ,
\]
由[周期降阶](gamma_cm_gregorylogfull_zh.md)中的恒等式 \(B(z)((1-z)^q-1)=-qz B(1-(1-z)^q)\)，h 有周期 q，故可用次数至多 \(q-1\) 的多项式表示。若反向不等式成立，则[局部极点尾项界](gamma_cm_gregoryfirstsquare_zh.md)给 \(v_q(Y_n(1-\zeta_q))\ge X/(2q)\)。同文的间距证明限制了所有这类 p 的数目，合计 \(O(\log^3 X)\)。

## 固定扩大区间后去掉全部例外

令 \(I'=[\lceil p/32\rceil,\lfloor15p/16\rfloor]\)。对所有充分大的素数 p，\(D_{I'}=D_*\)，即等于[全部下标的像阶](gamma_cm_gregorylogfull_zh.md)。因此单列的实端范数仍有 \(\exp(-(H(1/32)+o(1))p)\) 上界。这里 H 表示二元熵。

### 特殊长度

若 \(p=q(q-1)+1\)，在模 q 下 \(q^e V_a\) 是 \(v_q(a)\) 的倍数。取
\[
 g(a)=q^{e-1}\big(V_a-v_q(a)V_q\big)\bmod q.
\]
由[第二层计算](gamma_cm_gregorylogindex_zh.md)可知 g 有周期 q，且在 \(1,\ldots,q-1\) 上不全为零，因为 \(q^{e-1} T_{q-2}\equiv-1/2\)。若中部还多损失一层，g 在中部有质量与对数表示。它是次数至多 \(q-1\) 的多项式函数，上文的翻倍和乘法群论证迫使其在非零元上为零，矛盾。

### 小素数的周期

对 \(q\le10\log X\)，设 \(q^k\le n<q^{k+1}\)。只须找到 \(P=q^s\) 满足
\[
 P\le 2p/5,\quad qP\le15p/16,\qquad
 e> k-s+\left\lfloor n/(P(q-1))\right\rfloor.
\]
由[周期降阶](gamma_cm_gregorylogfull_zh.md)可知 h 有周期 P。同时 \(a,2a\in I'\) 的区间长度至少 \(7p/16-O(1)>P\)，故 \(h(2a)-h(a)=f(2)\) 处处成立。代 P 得 \(f(2)=0\)。向下翻倍得 \(h(a)=f(a)\) 对 \(1\le a\le15p/16\) 成立。因此 \(h(qa)=h(a)+h(q)\) 对全部模 P 的类成立。代 P 及反复乘 q 得 h 恒为零，矛盾。

对奇 q 取 \(s=k-2\)。为验证严格不等式，使用同篇高位选择法，初取 \(s'=k-3,\ m=\lfloor n/q^{s'}\rfloor\)，所以 \(q^3\le m<q^4\)。最大化 \(l+(q-1)v_q(l)\) 得 W。两个 q 倍数不能并列，因为非零赋值差至多为 2。若末项与赋值为 \(j\ge2\) 的位置并列，则该位置后的第 \(j-1\) 个 q 倍数严格胜出。因此首层抵消只可能在 \(m=tq^2-1\)，由[高位选择公式](gamma_cm_gregorylogfull_zh.md)中两个首项相加即得。若无抵消，则
\[
 e\ge\lfloor(W-1)/(q-1)\rfloor\ge\lfloor(m-1)/(q-1)\rfloor
 >2+\lfloor n/(q^{k-2}(q-1))\rfloor.
\]
若抵消，逐步减小 \(s'\)，直到接入的首个非 \(q-1\) 数字。该数字存在，因为 \(n+1=p\) 是不同于 q 的素数。新 \(m'=tq^u-b,\ u\ge3,\ 2\le b\le q,\ t\le q^2\)。最大位置唯一为 \(tq^u-q\)。事实上对 \(2\le j\le u\) 的赋值，位置至多 \(tq^u-q^j\)，而 \(j>u\) 时位置至多 \(tq^u-q^u\)，赋值至多 \(u+1\)。两种得分均较低。同一下界用更大的 \(m'\) 仍成立。

对 \(q=2\)，若 \(n\ge10\cdot2^{k-3}\)，可取 \(s=k-1\)，严格不等式由[高位选择法](gamma_cm_gregorylogfull_zh.md)直接得到。否则取 \(s=k-2\)，此时 \(\lfloor n/2^{k-3}\rfloor\) 为 8 或 9，最大位置唯一为 8，给出 \(e\ge10>2+\lfloor n/2^{k-2}\rfloor\)。
