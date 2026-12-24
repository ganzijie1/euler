# 几乎所有阶的分母下界

设 \(q_n\) 是[正矩上界](gamma_bt_binetedge_zh.md)的最简分母。令 \(L=\log N,\ H=\lfloor\sqrt N/L\rfloor\)。下文给出一个推导，对 \(N<n\le2N\) 中除去 \(o(N)\) 个下标，有
\[
 \log q_n\gg H/L .
\]
结合已知误差量级，分母乘误差在一个自然密度为 1 的集合上趋于无穷大。零密度子列尚未排除。

## 一个短加数的表示

写 \(\theta(j)=\log j\) 当 \(j\) 为素数，否则为零。对 \(2N+8<m\le4N+8\) 中几乎所有偶数，证明
\[
 \sum_{H<r\le2H}\theta(r)\theta(m-r)\gg H .
\]
以下给出具体用到的圆法估计，以明确两个加数的长度不同。

取 \(Q=L^{100}\)，\(c_q\) 为 Ramanujan 和，置 \(w(j)=\sum_{q\le Q}\mu(q)c_q(j)/\varphi(q)\)。在 \(I=(H,2H]\) 上有
\[
 \sup_\alpha\left|\sum_{j\in I}(\theta(j)-w(j))e^{2\pi i j\alpha}\right|\ll HL^{-5}.
\]
由 Dirichlet 逼近取互素 \(a,b\)，使 \(b\le H/Q^2,\ |\alpha-a/b|\le Q^2/(bH)\le1/b^2\)。若 \(b>Q\)，Vaughan 估计给出素数和上界
\(\ll(H/\sqrt b+H^{4/5}+\sqrt{Hb})L^4\)，素数幂误差为 \(O(\sqrt H L^2)\)。此时 \(w\) 的每个既约频率与 \(\alpha\) 的圆周距离至少 \(1/(2bQ)\)，因为它与 \(a/b\) 的距离至少 \(1/(bQ)\)。最近一项的几何和至多 \(O(bQ)=O(H/Q)\)，其余频率之间的距离至少 \(Q^{-2}\)，故其余项合计 \(O(Q^2\log Q)\)。

当 \(b\le Q\)，由 [Siegel–Walfisz 定理和分部求和](https://carleton.ca/math/wp-content/uploads/M.-Cayanan_The-Circle-Method-Applied-to-Goldbachs-Weak-Conjecture-1.pdf) 得素数和为
\[
 \frac{\mu(b)}{\varphi(b)}\sum_{j\in I}e^{2\pi i j(\alpha-a/b)}+O(HL^{-5}).
\]
这里直接用完整 \(w\)，频率 \(a/b\) 精确给出主项，其余频率总计 \(O(Q^2\log Q)\)。这证明一致估计。

由 Parseval，将短加数权重替换为 \(w\)，长加数权重截在 \([N,5N]\)，卷积误差的平方和为 \(O(H^2L^{-10}NL^2)\)，故除去 \(o(N)\) 个整数外误差为 \(o(H)\)。

## 长加数的分布

对每个 \(q\le Q\) 按 \(p=m-r\) 的既约剩余类求和。用 [Koukoulopoulos，定理 1.1 及其后说明](https://arxiv.org/pdf/1405.6592#page=2)，在长度 \(H\) 上有
\[
 \sum_m\sum_{q\le Q}\max_{(a,q)=1}
 \left|\sum_{\substack{m-2H\le p<m-H\\p\equiv a\bmod q}}\theta(p)
 -\frac H{\varphi(q)}\right|\ll_A NH L^{-A}
\]
对任意固定 \(A\) 成立。该定理允许 \(Q^2\le H/N^{1/6+\epsilon}\)，这里可取 \(\epsilon=1/12\)。用有限个二倍区间覆盖平移后的起点，整数长度使积分在每个单位区间上对应同一组整数。

因 \(|c_q|\le\varphi(q)\)，取 \(A=300\) 即可吸收对剩余类的求和。利用
\(\sum_{(a,q)=1}c_q(m-a)=\mu(q)c_q(m)\)（和取模 \(q\)），得到几乎处处的卷积值为
\[
 H\sum_{q\le Q}\frac{\mu(q)^2c_q(m)}{\varphi(q)^2}+o(H).
\]
该级数的尾部在所考察整数上的平均绝对值为 \(o(1)\)。事实上对平方自由 \(q\)，\(|c_q(m)|\le(q,m)\)，其平均值至多常数倍的 \(\tau(q)\)，由 \((q,m)=\sum_{d\mid q,d\mid m}\varphi(d)\) 得到。而 \(\sum_q\mu(q)^2\tau(q)/\varphi(q)^2\) 的欧拉乘积收敛。完整级数在偶数上至少为
\(2\prod_{\ell>2,\ \ell\ \mathrm{prime}}(1-(\ell-1)^{-2})>0\)，从而得到表示下界。

## 回到分母

令 \(m=2n+8,\ r=2d+9,\ p=m-r=2n-1-2d\)。按[通用行列式的赋值和高度](gamma_bt_binetmean_zh.md)，每个素数 \(r\in I\) 对应的 \(D_d\ne0\)，且需舍去的素数 \(p\) 的对数和至多 \(O(H^2L)\)。因此在全部下标上损失的加权表示总量为
\[
 O(H^2L)\sum_{r\in I}\theta(r)=O(H^3L)=o(NH).
\]
故几乎所有下标仍保留 \(\gg H\) 的权重。每个保留的 \(p\) 在分母中恰出现一次，且 \(\log r\le L\)，所以 \(\log q_n\gg H/L\)，如所求。
