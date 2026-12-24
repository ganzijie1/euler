# 截断分母的完整对数主项

沿用[端点截断](gamma_mellin_tail_zh.md)的 \(B_M,T_M\)。设 \(M\to\infty\)，\(y\) 为非零整数，\(u\ne0,v\) 为整数，且 \(|yu|\le M^C\)。设有理数 \(A\) 的分母整除 \(L!\operatorname{lcm}(1,\ldots,L)\)，其中 \(L=o(M)\)。则
\[
 \log\operatorname{den}\big(A+uB_M(y)+vT_M(y)\big)
 =(1+o(1))M\log M.
\]
上界由 \(M!\operatorname{lcm}(1,\ldots,M)\) 得出。下界的要点在于排除少量可能发生抵消的素数。

## 每个素数的最后一个倍数

固定 \(0<\epsilon<1/4\)，取 \(M^\epsilon<p\le M\)，\(p\nmid yu\)。写 \(m=p\lfloor M/p\rfloor\)。\(B_M\) 在指标 \(m\) 的分母指数为 \(v_p(M!)+v_p(m)\)。非 \(p\) 倍数的指标以及全部 \(T_M\) 项的指数至多 \(v_p(M!)\)。对于较早的倍数 \(j=m-lp>0\)，其阶乘部分至少少 \(l\) 层，\(v_p(j)\le1/\epsilon\)。所以只须排除
\[
 p^2\mid m-lp,\quad 1\le l\le 1/\epsilon .
\]
对于 \(A\)，当 \(p>L\) 无贡献，当 \(p\le L\) 时 \(v_p(M!)-v_p(L!)\ge \lfloor M/p\rfloor-\lfloor L/p\rfloor\) 一致趋于无穷，足以吸收额外的最小公倍数。故除例外素数外，约分后至少保留 \(v_p(M!)\) 层。例外要求 \(\|M/p^2\|\le C_\epsilon/p\)，这里双竖线表示到最近整数的距离，且 \(p\le\sqrt M\)。

## 用短区间内的差商控制例外

考虑二进区间 \([P,2P)\)，记 \(\alpha=\log M/\log P-2\)。只需考虑 \(P\ge M^\epsilon/2,\ P\le\sqrt M\)。先固定 \(0<\eta<1/4\)，略去 \(\alpha\) 距整数小于 \(\eta\) 的区间。略去的区间数为 \(O_\epsilon(\eta\log M+1)\)，因为 \(\log P=\log M/(2+\alpha)\)，且整数个数由 \(\epsilon\) 控制。

对剩余区间取 \(k=\lceil\alpha\rceil\)，则 \(k\ge1\) 且 \(k\) 一致有界。函数 \(f(x)=M/x^2\) 的 \(k\) 阶导数绝对值除以 \(k!\) 在区间内介于 \(c_k P^{-1+\eta}\) 与 \(C_k P^{-\eta}\) 之间。若有 \(k+1\) 个不同例外整数点落在长度 \(H=P^{\eta/(k(k+1))}\) 的区间内，用最近整数替代其函数值。由差商公式，分母中节点差的绝对值至少为 1，故 \(k\) 阶差商变化至多 \(O_{\epsilon,k}(1/P)\)。由差商中值定理，新的差商非零，绝对值至多 \(O_k(P^{-\eta})\)。另一方面它的分母整除节点差的乘积，至多 \(H^{k(k+1)/2}=P^{\eta/2}\)，矛盾。

因此本段例外至多 \(O_k(P/H+1)\) 个，它们的 \(\sum (\log p)/p\) 在全部保留区间上为 \(o(1)\)。略去的各段用素数计数上界，每段至多贡献 \(O(1)\)。先令 \(M\to\infty\)，再令 \(\eta\to0\)，得到全部例外的加权和为 \(o_\epsilon(\log M)\)。

## 合计

整除 \(yu\) 的大素数仅有 \(O_{C,\epsilon}(1)\) 个。利用 \(\sum_{p\le X}(\log p)/p=\log X+O(1)\) 以及 \(v_p(M!)\ge M/p-1\)，得到下界
\[
 (1-\epsilon-o_\epsilon(1))M\log M.
\]
最后令 \(\epsilon\downarrow0\)。特别地，[端点截断](gamma_mellin_tail_zh.md)中的 \(Q_h\) 满足
\[
 \log\operatorname{den}(Q_h)\sim 12h^3\log h.
\]
将三次项的截断阶改为任意 \(M\asymp h^3\) 并保留二次项 \(O(h^2)\) 的截断仍有完整的 \(M\log M\) 主项。
