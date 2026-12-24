# 把全部对数移到远处的一个素数区间

固定 \(a>1,\ d>0\)。对任何 \(|x|\le1\)，充分大 \(m\) 时存在整数 \(c_p\) 使
\[
 \left|x-\sum_{m^a<p\le 2m^a}c_p\log p\right|\le e^{-dm},
 \qquad\sum |c_p|\le \exp((d/(a-1)+o(1))m).
\]
用到的不同素数只有 \(O_{a,d}(m\log\log m/\log m)\) 个，且这些素数可以独立于 \(x\) 预先选好。

## 分层选取对数差

在上述区间内有 \(s\asymp m^a/\log m\) 个素数。对 \(1\le h\le H\)，考虑 \(h\) 个不同素数的乘积。唯一分解给出 \(\binom sh\) 个不同整数。它们的对数落在长 \(h\log2\) 的区间，最近两项间距 \(\delta_h\) 满足
\[
 (2m^a)^{-h}\le\delta_h\le \frac{h\log2}{\binom sh-1}.
\]
下界由积分 \(dt/t\) 得到。取
\[
 H=\left\lceil\frac{dm+3\log m}{(a-1)\log m-C}\right\rceil
\]
且 \(C=C(a,d)\) 足够大，则 \(s/H\ge e^{-C}m^{a-1}\)。由 \(\binom sh\ge(s/h)^h\)，最终 \(\delta_H\le e^{-dm}\)。

从 1 开始每次增加 \(\lceil H/\log\log m\rceil\)，最后一步截在 \(H\)。对相邻 \(h<h'\)，
\[
 \log(\delta_h/\delta_{h'})\le
 h\log m+O(h+H(\log m)/(\log\log m)+\log m)
 \le(d/(a-1)+o(1))m .
\]
令当前余量除以对应间距并四舍五入，每步余量至多当前间距的一半。第一步用 \(\delta_1\ge(2m^a)^{-1}\)，后续用相邻比，故系数总大小满足所述上界。

级数为 \(O(\log\log m)\)，每级至多使用 \(2H\) 个素数。若允许系数指数增加任意固定 \(\epsilon>0\)，可将步长改为 \(\lceil cH\rceil\)，其中 \(c>0\) 充分小，此时只需 \(O_{a,d,\epsilon}(m/\log m)\) 个素数。

## 对欧拉常数问题的限制

在[固定质量式](gamma_bernoulli_oddgap_zh.md)中，将原对数和减去最近整数，整数并入常数项，再取 \(d=2\) 作上述替换，误差变化为 \(o(E_m)\)。例如用 \(a=5\)，即可将全部对数换成 \(m^5<p\le2m^5\) 内的对数，系数绝对值之和至多 \(e^{(1/2+o(1))m}\)。

同一组预选素数对每个实数 \(\alpha\) 都可以在 \(S_m\alpha\) 上制造同等规模的正误差。只需把 \(E_m-S_m\alpha\) 减去最近整数后作替换。由此可见，仅保留质量、误差大小、支撑和系数上界会丢失区分有理与无理数的能力。
