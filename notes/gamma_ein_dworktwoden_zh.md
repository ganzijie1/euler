# 二进斜率实逼近的最简分母

记 \(b_m\) 为[修正逼近](gamma_ein_dworktwolog_zh.md) \(R_m+L_m\) 的最简分母。本篇推导
\[
 \tfrac12\le\liminf_{m\to\infty}\frac{\log b_m}{m\log m}
 \le\limsup_{m\to\infty}\frac{\log b_m}{m\log m}=1 .
\]
在密度一的 m 上该比值趋于 1。记 \(d_m=(2m-1)!!,\ d_0=1\)。公分母给出上界 \(\log b_m\le m\log m+O(m)\)。

## 素数同余

取奇素数 \(p>5\)，写 \(m=qp+r,\ 0\le r<p,\ u=(p+1)/2\)。假设
\[
 q\ge1,\quad p\nmid q,\quad v_p(q-i)<i\ (1\le i<q),
 \qquad v_p(d_m)>1+\log_p m .
\]
此处对数为实对数。则 \(d_m(H_m+L_m)\) 在模 p 下为零，理由是其分母的 p 赋值至多 \(\lfloor\log_p m\rfloor\)。考察
\[
 d_m(R_m-H_m)=\sum_{k=1}^m(-1)^k\binom mk\,d_m/(k d_k).
\]
当 \(p\mid k,\ k=(q-i)p,\ i\ge1\)，比 \(d_m/d_k\) 至少有 \(i+\mathbf1_{r\ge u}\) 个 p 因子，除以 k 后赋值至少 \(\mathbf1_{r\ge u}\)。

若 \(r<u\)，则 \(k=qp\) 给出唯一的赋值 \(-1\) 项，因为 \(\binom m{qp}\equiv1\bmod p\)。从而 \(v_p(b_m)=v_p(d_m)+1\)。

若 \(r\ge u\)，则只需保留 \(k=qp\) 和 \(k=qp+j,\ u\le j\le r\)。将和乘以 \((-1)^q\) 后，模 p 得
\[
 (2+1/q)d_r/p+
 \sum_{j=u}^r (-1)^j\binom rj\,d_r/(j d_j).
\]
在第一项中使用了 \(d_m/d_{qp}\equiv(2q+1)d_r\bmod p^2\)，因为从 \(qp+1\) 至 m 的奇因子恰有一个是 p 的倍数。因 \(d_r/p\) 是 p 单位，对固定 r 至多排除一个非零 q 剩余类，其余有 \(v_p(b_m)=v_p(d_m)\)。

## 全部下标

取固定小 \(\epsilon>0\)，留取 \(m^\epsilon\le p\le m^{1-\epsilon}\)，去掉 \(m^{1/2-\epsilon}<p<m^{1/2+\epsilon}\)。则 \(v_p(d_m)=m/p+O_\epsilon(1+m/p^2)\)，最后一项假设自动成立。由[素数相位](gamma_gregory_primephase_zh.md)的单坐标版本，\(\{m/p\}\) 在各二倍区间一致均匀。对较小一段，\(\{m/p^2\}\) 同样均匀，故 \(q\bmod p\) 在 \(0,\ldots,\lceil1/\epsilon\rceil\) 的比例为 \(o(1)\)。较大一段直接有 \(1/\epsilon<q<p\)。因此各段比例 \(1/2+o(1)\) 的素数满足第一种情形及全部假设。

按[原始截断的求和](gamma_gregory_threequarters_zh.md)逐段加权，得到 \(\log b_m\ge(1/2-2\epsilon-o(1))m\log m\)，最后令 \(\epsilon\) 趋于零。

## 密度一

在 \(X/2<m\le X,\ \log^2X\le p\le X/\log^2 X\) 上，对每个固定 r，商 q 的可能范围为长度 \(\asymp X/p\) 的连续区间。除去 \(p\mid q\) 或 \(p^i\mid q-i,\ 1\le i<q\) 的 q，比例为 \(O(1/p+p\log X/X)\)。第二种同余还需除去至多一个模 p 的剩余类。因此各素数只排除 \(o(X)\) 个 m，误差一致。按 \((\log p)/p\) 权平均，同[分母主项](gamma_gregory_factorial_zh.md)的论证得到结论。

[整数和有理数核验](check_gamma_ein_dworktwoden.py)取 \(1\le m\le800\)。第一种情形 12098 组，第二种未抵消 13600 组、发生抵消 287 组，所列同余均成立。\(m=100,200,400,800\) 时 \(\log b_m/\log(m!)\) 依次为 1.35848、1.29074、1.24528、1.22488。
