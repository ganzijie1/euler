# 高阶差分的分母与系数代价

在[两组权重](gamma_dilation_rounding_zh.md)中将 \(W\) 增加 \(X^n(1-X)^r\)，\(V\) 保持不变。所有约束保留，而 \(A\) 的变化量为
\[
 -\mathrm B(n,r)=-1/d_n,\quad d_n=r\binom{n+r-1}{r}.
\]
这由调和数积分逐项相加得到。

取 \(M\ge 2N+2r\)。有确切公式
\[
 \operatorname{lcm}_{N\le n\le M-r+1}d_n=\operatorname{lcm}(1,\ldots,M).
\]
一方面 \(d_n=n(n+1)\cdots(n+r-1)/(r-1)!\)，逐个素数幂计数，相减后每层至多剩一个。另一方面对任意 \(p^k\le M\)，有一个长度 \(r\) 的窗口在每一层 \(p^j,\ 1\le j\le k\) 上达到上限。若 \(p^k\le M-N-r+2\)，可取首项为 \(p^k\) 倍数。另一些情形应取末项为 \(p^k\) 自身，因为 \(p^k>M-N-r+2\ge N+r\)。这两种情况下每层都恰有 \(1+\lfloor(r-1)/p^j\rfloor\) 个倍数。

令 \(T=\sum 1/d_n\)。任意分母整除此最小公倍数的有理数 \(\delta\) 都可写成 \(\sum c_n/d_n\)，其中
\[
 |c_n-\delta/T|\le M .
\]
从最大下标起逆序取整。令 \(D_n\) 是前缀最小公倍数，余量为 \(R_n\in D_n^{-1}\mathbb Z\)。要使 \(R_n-c_n/d_n\) 的分母整除 \(D_{n-1}\)，只限制 \(c_n\) 在模 \(D_n/D_{n-1}\) 的一个剩余类。因 \(d_n/d_{n-1}=(n+r-1)/(n-1)\)，模数至多 \(M\)。取最接近 \(d_n(R_n-(\delta/T)\sum_{i=N}^{n-1}1/d_i)\) 的允许整数。所得前缀误差至多 \(M/(2d_n)\)，逐步代回即得结论，最后一项直接由余量确定。

反向有 \(\max|c_n|\ge |\delta|/T\)。且
\[
 T=\frac{N+r-1}{r-1}\mathrm B(N,r)
  -\frac{M+1}{r-1}\mathrm B(M-r+2,r)
\]
由 \(\mathrm B(n,r-1)-\mathrm B(n+1,r-1)=\mathrm B(n,r)\) 得到。

因此调到预先指定的整数 \(A'\) 时，代价由 \(|A'-A|/T\) 控制。若 \(A\) 正趋近于 \(\gamma\)，取最近整数也需常数除以 \(T\) 的权重。若同时放大 \(S\)，则需控制 \(\operatorname{dist}(S\gamma,\mathbb Z)\) 并保留非零性。
