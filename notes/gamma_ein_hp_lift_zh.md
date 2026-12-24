# 公因子的第一次提升

令 \(k_n=2H_nq_n-p_n\in\mathbb Z\)。[分母估计](gamma_ein_hp_full_den_zh.md)中的损失可以用 \(\gcd(q_n,k_n,(2n)!)\) 代替 \(G_n^*\)，只需额外付出 \(\exp(O(n))\)，因为 \(Ck_n=2CH_n q_n-Cp_n\) 且 \(2CH_n\) 为整数。

对素数 \(p\ge5\) 写 \(n=r+ap,\ 0\le r<p\)。若 \(p\mid q_r\)，则
\[
 q_{r+ap}\equiv q_r+a(q_{r+p}-q_r)\pmod {p^2},
 \quad k_{n+p^2}\equiv k_n\pmod{p^2}.
\]
故每个模 \(p\) 的共同根只需检查下一个数字。

用[整数展开](gamma_ein_hp_den_zh.md)中的下降阶乘 \(f_j(t)=(t)_j\)。在 \(q_n\) 中，\(j<p\) 的项为 \(f_j(n)^2/j!\)，模 \(p^2\) 对 \(a\) 至多一次，\(j\ge2p\) 的项为零。\(j=p+i,\ 0\le i<p\) 的项为
\[
 \binom n{p+i}^2(p+i)!\equiv -pa^2\binom ri^2 i!\pmod {p^2}.
\]
合计的二次项为 \(-pa^2 q_r\)，在所给条件下消失。

在 \(k_n\) 中使用
\[
 2\binom nj f_j'(n)+\binom nj^2 j!H_j.
\]
当 \(j\ge3p\) 时，第一部分中每个乘积至少保留两个 \(p\) 因子，第二部分用 \(v_p(j!)\ge2+\lfloor\log_p j\rfloor\)。当 \(j<3p\) 时，\(n\mapsto n+p^2\) 不改变 \(f_j'(n)\bmod p^2\)，二项式模 \(p\) 也不变。\(j<p\) 时全部模 \(p^2\) 不变，\(2p\le j<3p\) 时两个乘数 \(f_j'(n),j!H_j\) 都已有一个 \(p\) 因子，因此也不变。

剩下 \(j=p+i\)。由 Vandermonde 恒等式和 \(\binom{p^2}p\equiv p\bmod p^2\)，二项式的增量为 \(p\binom ri\bmod p^2\)。利用 \(f_{p+i}'(n)\equiv-f_i(r)\) 及 \((p+i)!H_{p+i}\equiv-i!\bmod p\)，得总增量
\[
 k_{n+p^2}-k_n\equiv-2p(1+a)q_r\pmod {p^2}.
\]

[精确计算](verify_gamma_ein_hp_lift.py)对全部奇素数 \(p<3500\) 枚举模 \(p\) 的根，唯一的共同根为 \(p=233,r=224\)。此时 \(q_r/p\equiv208,\ (q_{r+p}-q_r)/p\equiv110\bmod p\)，故第二位必须为 32。但 \(k_{224+32p}\equiv29358=126p\bmod p^2\)。因此没有共同提升。素数 2 也没有共同根，因 \(q_0=1,k_1=3\) 及[模素数公式](gamma_ein_hp_den_zh.md)。于是对每个 \(n\)，\(\gcd(q_n,k_n)\) 的小于 3500 的素数部分整除 233。该有限范围结论无法限制全部大素数的贡献。
