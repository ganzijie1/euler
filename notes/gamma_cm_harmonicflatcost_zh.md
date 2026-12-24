# 端点导数消失的统一代价

若 \(P(0)=0,\ P(1)=B\ne0,\ \deg P\le N\)，满足对数和为零及
\(P^{(l)}(1)=0\ (1\le l<k)\)，则
\[
 \|P\|\gg |B|\frac{k^2}{N^2}\log(eN/k),\qquad 1\le k\le N.
\]
隐含常数与 k 无关，不要求系数为整数。

记 \(A=\max|P|\ll N^2\|P\|\)，取 \(\delta=k^2/(16e^2 N^2)\)。由[端点 Taylor 估计](gamma_cm_harmonicjets_zh.md)，
\[
 |P(1-u)-B|\le 2A\,16^{-k}(u/\delta)^k,\quad 0\le u\le\delta .
\]
在对数关系
\(\int_0^1(Bx-P(x))dx/(x(-\log x))=0\)
中，区间 \([1-\delta,1]\) 的贡献绝对值至多 \(O(|B|\delta+A16^{-k}/k)\)。补区间上 Bx 项的绝对积分至少为 \(|B|\log(1/(2\delta))/2\) 减去 \(O(|B|\delta)\)，这可在 \([1/2,1-\delta]\) 用 \(-\log x\le2(1-x)\) 直接得到。P 项的绝对积分为 \(O(\|P\|/\delta)\)，因为 \(1-x(-\log x)/(1-x)\gg 1-x\)。

更明确地，端点的 \(B(x-1)\) 项绝对积分至多 \(2|B|\delta\)，而 \(\delta\le1/(16e^2)\)，故可吸收。又 \(A16^{-k}/k\ll\|P\|/\delta\)。整理即证。

于是若固定非零 B 且 \(\|P\|\le C|B|\log N/N^2\)，端点消失阶 k 只能有界。先由上式得 \(k=O_C(\sqrt{\log N})\)，再代回得 \(k=O_C(1)\)。这与[固定阶构造](gamma_cm_harmonicflat_zh.md)相容，因为该构造中的范数常数允许依赖阶数。
