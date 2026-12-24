# 同一倍增区间内的共同因子至多为 2

用[末项余数](gamma_cm_gregorylast_zh.md)的整数 \(B_p\)。对充分大 \(X\)，
\[
 \gcd_{X<p\le2X,\ p\ {\rm prime}} B_p\mid 2.
\]
即使任意删去相对数量为 \(o(1)\) 的素数也成立。

## 局部充分条件

取素数 \(q<p\)，\(n=p-1\)。最大 \(q\) 倍数为 \(i=q\lfloor n/q\rfloor\)，有 \(n-i\le q-2\)。如果 \(i+(q-1)\) 是[最大赋值规则](gamma_cm_gregoryhalf_zh.md)中唯一最大分数，且 \(v_q(i)=1\)，则 \(q\mid b_r\) 对 \(0\le r\le J\) 仅可能在 \(r\equiv i\bmod(q-1)\) 发生。事实上 \(i\ge n/2\)，从 \(r\) 往后到该剩余类的第一个下标不超过 \(i\)，在该处已经达到分母上界。因此对奇素数，
\[
 q\mid B_p\ \Longrightarrow\ \operatorname{ord}_q(2)\mid\lfloor n/q\rfloor.
\]
对 \(q=2\)，由相邻两层精确赋值有 \(v_2(b_0)=1\)，其余乘数皆奇。

保证最大位置条件只需排除具有 \(j\ge2\) 且 \(q^j\le 2X\) 的倍数 \(m\le n\) 满足 \(n-m\le j(q-1)\) 的情形。

## 随 \(X\) 增大的 \(q\)

以下使用[Brun–Titchmarsh 不等式](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/07.0_pp_76_107_Principles_and_first_examples_of_sieve_methods.pdf#page=15)及[固定模数的算术级数素数定理](https://math.mit.edu/classes/18.785/2021fa/LectureNotes18.pdf)。令 \(q\to\infty\)。对于 \(q^j\le\sqrt X\)，上述排除项只占 \(O(jq)\) 个模 \(q^j\) 剩余类，按素数计相对比例总计 \(O(\sum_{j\ge2}jq^{1-j})=o(1)\)。若 \(\sqrt X<q^j\le2X\)，直接计整数，比例至多
\(O(j\log X/q^{j-1})\)，因 \(q^{j-1}\ge q^{j/2}>X^{1/4}\)，总和仍为 \(o(1)\)。

记 \(h=\operatorname{ord}_q(2)\)，则 \(h\to\infty\)。当 \(q\le X^{1/5}\) 时，整除条件允许 \(qh\) 模数下至多 \(q\) 个剩余类。再用 Brun–Titchmarsh，比例至多 \(O(1/\varphi(h))\)。当 \(q>X^{1/5}\) 时，\(\lfloor n/q\rfloor\) 为正的 \(h\) 倍数只允许至多 \(2X/(qh)\) 个长度 \(q\) 的区间。对每个区间用模 1 的同一不等式，比例为 \(O(1/h)\)。因此任何趋于无穷的 \(q\) 都不可能成为共同因子。这里 \(p\le q\) 自然不贡献。

## 固定 \(q\)

取充分大而固定的 \(A\)，限制
\[
 p\equiv-1\pmod{F},\qquad F=(q-1)q^A .
\]
这样 \(i=p+1-q\)，且 \(i\equiv-1\bmod(q-1)\)。对 \(2\le j\le A\)，最近的 \(q^j\) 倍数与 \(n\) 相差 \(q^j-2\)，当 \(q=2,j=2\) 时得分为 \(n\) 仍低于 \(i+q-1=n+1\)。其他情况同样严格低于 \(n+1\)。

若 \(j>A\) 有竞争位置，则距离至少为 \(q^A-2\)，故 \(j\ge(q^A-2)/(q-1)\)。在 \(F q^{j-A}\le\sqrt X\) 时，逐个可能距离用 Brun–Titchmarsh，相对于所选级数的总比例为
\[
 O\left(\sum_{j\ge(q^A-2)/(q-1)} j q\,q^{A-j}\right).
\]
取 \(A\) 足够大可使其小于 \(1/2\)。更大的 \(j\) 用上段整数计数，因 \(F\) 固定仍给出相对比例 \(o(1)\)。所以有正比例的素数在该级数上满足所需最大位置条件。奇 \(q\) 时 \(h>1\) 且 \(h\mid q-1\)，得 \(q\nmid B_p\)。二进时得到 \(v_2(B_p)=1\)。结合两种范围，结论成立。
