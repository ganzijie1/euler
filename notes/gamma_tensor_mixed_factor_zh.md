# 联立系统中公共乘数的代价

采用[增长长度的联立系统](gamma_tensor_mixed_growing_zh.md)，固定整数 \(p,q\)，\(q>0\)。记 \(B_{\min}\) 为允许整数解的最小正整数乘数。若 \(r=o(d/k^2)\) 且 \(\log r/\log k\to\infty\)，则
\[
 \log B_{\min}=(1+o(1))r\log r .
\]
特别是当 \(r\) 快于 \(k\) 的任意固定幂增长时，不能直接把 \(B\) 去掉。

## 下界

原始向量及修正向量中，除 \(H_m\) 外的项全都是整数倍的
\[
 \binom mj(-1)^j(j-1)!\binom{N+j-1}j^{k-1}\binom{z-1}j^{-k}.
\]
对 \(m\) 施行 \(r-1\) 阶前向差分，常数和所有 \(j<r-1\) 的项消失。对每个素数 \(\ell\)，剩余各项的赋值至少为
\(v_\ell((r-2)!)-k\lfloor\log_\ell(3n)\rfloor\)。
又
\[
 \Delta^{r-1}H_d=\frac{(-1)^{r-2}}{(r-1)\binom{D}{r-1}}.
\]
故
\[
 v_\ell(Bq)\ge v_\ell((r-2)!)-k\lfloor\log_\ell(3n)\rfloor .
\]
仅对 \(\ell\le r/k^3\) 求和。由 Stirling 公式及
\(\sum_{\ell\le x}(\log\ell)/\ell=\log x+O(1)\)，被舍弃的大素数对阶乘的贡献至多 \(O(r\log k)\)。保留部分的总损失至多 \(k(r/k^3)\log(3n)=O(r/k)\)。得
\(\log B_{\min}\ge r\log r-O_q(r\log k)\)。

## 改进可达性上界

令 \(L=\operatorname{lcm}(1,\ldots,D)\)。对 \(1\le j\le r\)，\(N=n,\ldots,n+r\) 上的 \(\binom{N+j-1}j\) 的最大公因数为一，因为第 \(j\) 阶差分为一。取 \(k-1\) 次幂后最大公因数仍为一。因此可把系数中的分子二项式完全消去。对每个 \(\ell>r\)，仍可选择 \(z\) 使 \(\binom{z-1}j^k\) 的赋值至少为 \(k\lfloor\log_\ell D\rfloor\)。

令 \(U\) 为[固定长度系统](gamma_tensor_mixed_block_zh.md)的前 \(r\) 列矩阵，\(|\det U|=\binom Dr\)。通过逐素数取有理最大公因数，前 \(r\) 列中每列均能乘以有理数 \(B/(L\det U)\)，其中可取
\[
 B=(r-1)!\prod_{\ell\le r,\ \ell\ \mathrm{prime}}
 \ell^{2\lfloor\log_\ell D\rfloor}.
\]
确实在 \(\ell\le r\) 处该乘子已包含 \((j-1)!\) 的所需赋值，因为 \(L\) 与 \(\det U\) 的赋值均不超过 \(\lfloor\log_\ell D\rfloor\)。在 \(\ell>r\) 处最多需要两倍这个指数，而变动 \(z\) 可以提供。伴随矩阵给出对 \(B\mathbb Z^r/L\) 的覆盖，故此 \(B\) 可行。

还需避免 \(\log r\) 小于 \(\sqrt{\log n}\) 时上式多余的损失。若 \(\ell\le r\)，写 \(a=\lfloor\log_\ell D\rfloor,\ b=\lfloor\log_\ell r\rfloor\)。取 \(z-1\) 为 \(\ell^a\) 的倍数，则因
\(\binom{z-1}j=(z-1)\binom{z-2}{j-1}/j\)，可提供 \(k(a-b)\) 的分母赋值。因此仅当 \(k(a-b)<2a\) 才需在上式保留该素数的附加因子。此时 \(a\le 2b\)，所有附加因子的对数和至多 \(4\log\operatorname{lcm}(1,\ldots,r)=O(r)\)。这给出所述匹配上界。
