# 按最大赋值给全部素数排序

设 \(0<\delta<1/2\)。对无穷多个 \(N\)，有两个[截断](gamma_cm_gregorysmall_zh.md)，共同 \(L=1\)，满足
\[
 S_0\ne S_1,\quad |\gamma+S_i|\le e^{-c_\delta N},\quad
 \log\operatorname{den}(S_i)\le(1-\delta+o(1))N\log N.
\]
这里节省的是通用分母上界中的一部分，剩余量级仍过大。

## 局部规则

写 \(n=N-1,\ W_p=\max_{1\le i\le n}(i+(p-1)v_p(i))\)。若增量 \(E=XC(X)\) 满足 \(E(1-z)=d z^r+\cdots\)，则
\[
 v_p(S)\ge-\lfloor(W_p-r)/(p-1)\rfloor .
\]
事实上 \(v_p(B_l)\ge-\lfloor l/(p-1)\rfloor\)。若最大位置 \(i\) 唯一，\(r=W_p-j(p-1)\le i\)，则
\[
 p^j S\equiv\frac{(-1)^{j-v_p(i)}d}{i/p^{v_p(i)}}\pmod p .
\]
这里使用 \(p^h B_{h(p-1)}\equiv(-1)^h\)，由展开 \(1/A\) 时仅 \(z^{p-1}/p\) 能达到最大斜率即得。

取奇数 \(a\sim(1/2-\delta)N/2\)，增量为
\[
 U_r=H_r(X)-H_r(X^2),\qquad H_r=X^a(1-X)^r,\quad r\ge1 .
\]
因幂矩函数含两个在 0 消失的因子，普通对数和为零。\(d=1-2^r\)。选所有满足以下条件的素数作为处理对象。最大位置唯一且大于 \(\delta N\)，并且 \(2^{W_p}\not\equiv1\bmod p\)，\(p\) 为奇素数。于是所有 \(r=W_p-j(p-1)\) 都不为 0，且对应 \(d\) 非零模 \(p\)。

从 \(L=1\) 的[初值](gamma_cm_gregorythird_zh.md)出发。将所有 \(1\le r\le\delta N\) 的行按 \(r\) 递增，每次加 \(U_r\) 的整数倍。相同 \(r\) 的各素数用中国剩余定理一次处理，使 \(p^jS\) 为零模 \(p\)。每个素数首次的可整性由通用界给出，其后由上一行保证。更高阶修正保持所有旧同余。分离用超过 \(\delta N\) 的最小偶数所对应的 \(U_r\)，它在负半轴严格为负。

## 可处理素数的总权重

在 \(X\le n\le2X\) 上平均，先将素数限制在 \(\log^2 X\le p\le X/\log^2 X\)。因此每次中国剩余定理的模数至多 \(\exp(o(X))\)，[实端估计](gamma_cm_gregorythird_zh.md)仍给出指数小。最大位置必为 \(n-o(X)\)。记 \(b=\lfloor n/p\rfloor\)。若 \(n\bmod p\ne p-1\)，下标 \(bp\) 严格胜过所有非倍数。若有 \(p^e\) 倍数，\(e\ge2\)，其加权值至少为 \(n\)，则 \(n\) 在某个 \(p^e\) 倍数之后的 \(e(p-1)\) 范围内。此类 \(n\) 的比例总计 \(O(1/p)\)，因为 \(p^e\le2X\)，可用 \(2X/p^e\) 计数。余下的最大位置唯一为 \(bp\)，且 \(W_p\equiv b\bmod p-1\)。故遗漏比例至多
\[
 O(1/p+1/\operatorname{ord}_p(2)+p/X)=o(1)
\]
一致成立，因 \(\operatorname{ord}_p(2)\ge\log_2(p+1)\)。

以 \(\log p/(p-1)\) 为权重求和，存在 \(n\) 使处理的素数权重为 \((1+o(1))\log N\)，由素数定理和分部求和即得。每个处理的素数省下 \(\delta N/(p-1)+O(1)\) 层，而通用分母的对数至多
\[
 \sum_{p\le N}\lfloor W_p/(p-1)\rfloor\log p\le (1+o(1))N\log N
\]
（将 \(W_p\) 上界取为 \(n+(p-1)\log_p N\)）。合并即得。
[递推检验](verify_gamma_cm_gregoryhalf.py)取 \(\delta=2/5\)，小规模时直接遍历 \(3\le p<N/3\)。\(N=540\) 处理 128 个不同的 \(r\) 和 215 个局部条件，初值分母 4479 位，修正后 3462 位，误差约为 \(-5.12\cdot10^{-31}\)。脚本还核验分离后的候选保持每条同余。
