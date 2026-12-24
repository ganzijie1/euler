# 整数伸缩的消失阶与算术代价

记 \(E(z)=\operatorname{Ein}(z)\)，对有限支撑的整数列 \(c_j\) 定义
\[
 F(z)=\sum_{j=1}^M c_j E(jz),\quad
 S_r=\sum_{j=1}^M c_j j^r,\quad \sum_j c_j\log j=0 .
\]
若 \(S_0=1\)，则 \(F(x)-\log x\to\gamma\)。若 \(F\) 在零点的消失阶至少为 \(d\ge2\)，则 \(S_1=\cdots=S_{d-1}=0\)。

## 最大伸缩倍数的尖锐主项

设 \(P\) 为不超过 \(d\) 的最大素数。则
\[
 P^2\le M_{\min}(d)\le d^2.
\]
对每个 \(p\le d\) 用 \(S_{p-1}=0\) 和费马小定理，有
\(\sum_{p\mid j} c_j\equiv1\bmod p\)。又对数抵消给出
\[
 0=\sum_j c_j v_p(j)=\sum_{k\ge1}\sum_{p^k\mid j}c_j.
\]
故至少一个有效下标被 \(p^2\) 整除。

反过来，置 \(v_j=(-1)^{j-1}\binom dj\) 于 \(1\le j\le d\)，其他位置取零，令
\[
 c_j=2v_j-\sum_{uv=j}v_uv_v.
\]
有 \(\sum v_j=1\)，两重和的每个素数赋值贡献恰为单重和的两倍。若 \(V_r=\sum v_j j^r\)，则 \(S_r=2V_r-V_r^2\)。由有限差分 \(V_r=0\) 对 \(1\le r<d\) 成立，\(V_d=(-1)^{d-1}d!\)，故消失阶恰为 \(d\)。并有 \(\sum |c_j|\le 4^d-1\)。素数定理给出 \(M_{\min}(d)\sim d^2\)，当 \(d\) 本身为素数时精确取等。

## 放宽归一化

若 \(S_0=b\ne0\)，则所有 \(\sqrt M<p\le d\) 都整除 \(b\)。因而在 \(M\le(1-\eta)d^2\) 时
\[
 \log |b|\ge (1-\sqrt{1-\eta}-o(1))d .
\]
对和为 1 的有理系数，同一下界适用于它们的最小公分母。

## 固定组合的精确分母增长

设消失阶恰为 \(d\)，则
\[
 \log\operatorname{lcm}_{1\le n\le X}
 \operatorname{den}\big(n![z^n]F(z)\big)=X/d+o(X).
\]
事实上所取系数为 \((-1)^{n-1}S_n/n\)。若 \(p>X/d\) 且 \(p\mid n\le X\)，写 \(n=pr\)，则 \(r<d\)，故 \(S_n\equiv S_r=0\bmod p\)。对固定 \(d\) 和大 \(X\) 这类 \(p\) 的平方超过 \(X\)。反向对任意 \(p\le X/d\) 不整除 \(S_d\)，取 \(n=pd\)，则 \(S_n\not\equiv0\bmod p\)。素数幂的额外贡献为 \(O(\sqrt X\log X)\)。由素数定理即得。

因此固定组合的分母增长率可以任意小，相应实端的最大伸缩倍数须增长。这只控制除去阶乘后的系数，仍需处理 \(\log x\) 和无穷远取值。

