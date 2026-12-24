# 端点采样的高度与误差

对 \(0<A<B,\ D\ge2\)，取任意实多项式 \(C\) 次数小于 \(D\)，写
\[
 H=1+D^{-1}\sum_{j<D}|[X^j]C|,\qquad
 J(t)=\log(1-e^{-t/D})+C(e^{-t/D})/D.
\]
假设在 \([A,B]\) 内某个测度至少为 \(\delta>0\) 的集合上有 \(|J-c|\le e^{-S}\)，\(c\) 为固定常数。若 \(S/\log(4eB/\delta)\) 足够大，且 \(D\) 充分大，则
\[
 \log H\ \gg_{A,B}\
 \frac{S}{\log(4eB/\delta)}
 \log\left(\frac{S}{\log(4eB/\delta)}\right).
\]
无需假定 \(c\) 的算术性质。

## 差商估计

取该集合闭包中的 \(k+1\) 个递增点，按长度测度的分位数选取，使相邻间距至少为 \(\delta/k\)。由插值差商显式公式，\(k\) 次差商满足
\[
 |[t_0,\ldots,t_k](J-c)|
 \le e^{-S}(k/\delta)^k 2^k/k!
 \le e^{-S}(2e/\delta)^k .
\]
另一方面，\(\log t\) 的差商绝对值由中值定理至少为 \(1/(kB^k)\)。写
\[
 \log(1-e^{-t/D})=\log t-\log D+g(t/D),
 \quad g(z)=\log((1-e^{-z})/z).
\]
\(g\) 在 \(|z|<2\) 解析，故 \(g(t/D)\) 的差商由 Cauchy 估计至多为 \(C D^{-k}\)。对 \(D\) 充分大，该量对所有 \(k\ge1\) 均不超过 \(1/(4k B^k)\)。至于指数多项式，其 \(k\) 阶导数至多为 \(H\)，故差商绝对值至多为 \(H/k!\)。

取 \(k=\lfloor S/(2\log(4eB/\delta))\rfloor\)。此时第一条上界不超过 \(1/(4kB^k)\)，因而 \(H\ge k!/(2kB^k)\)。取对数得证。

同一证明直接适用于存在 \(k+1\) 个上述间隔的离散样本。只对一个端点或一批重合点的精确逼近不能使用本估计。

## 与比较文献的接口

[OpenAI 周期比较预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)第 2796 至 2806 行的旗标扰动要求误差为 \(\exp(-\omega(K))\)。若用本模型的 \(J-c\) 来提供这一精度，且另要求 \(\delta\ge K^{-a}\)（固定 \(a>0\)），则上式迫使 \(\log H=\omega(K)\)。若 \(C\) 的有理系数向量的对数高度只允许 \(O(K)\)，这两项要求不相容。

这里使用的是实轴上样本的分离条件与系数高度上界。文献里的嵌入质量并不自动给出实轴上的节点间隔，代数点的高度也不自动控制此处的系数向量。因此不能把这个结论扩大到一般的周期比较系统。
