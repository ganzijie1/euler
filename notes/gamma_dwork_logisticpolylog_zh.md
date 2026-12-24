# 商群公式的对数幂门槛

[陪集证明](gamma_dwork_logisticcosets_zh.md)中的同构及最小次数结论只需固定 \(\eta>0\)，b 充分大，\(b\ge 2(a+N)\) 且
\[
 K=\lfloor b/(N+1)\rfloor\ge(\log b)^{2+\eta}.
\]
以下仍记 P 为 p 主分量，\(K<p\le b\)。

## 大素数用互素分数插值

设 \(p>20(N+1)\)。将 P 模 p 约化为通常多项式 F，次数至多 N。归纳证 \(F(kx)=F(x)\) 对 \(k\le\lceil\sqrt p\rceil\) 恒成立。假定已知所有较小正整数的结论。对 \(1\le j<k,\ 1\le v\le\lfloor p/k\rfloor\)，取 \(x=v/j\bmod p\)。由归纳假设和 \(kv\le b\)，
\[
 F(kx)-F(x)=F(kv)-F(v)=F(k).
\]
互素对的 x 互异，因为交叉乘积均小于 p。这样的点至少有
\[
 (2-\pi^2/6)(k-1)\lfloor p/k\rfloor>N.
\]
因此是多项式恒等式，代入零即得 \(F(k)=0\)。归纳完成后，小整数生成全部单位群，由[比值论证](gamma_dwork_logisticpowers_zh.md)即知。所以 F 在单位上为零，次数界使它恒零，主分量为零。

## 其余素数先消去主单位

以下 \(K<p\le20(N+1)\)。若 \(p\le K^2\)，直接用比值论证生成全部单位即可。故设 \(p>K^2\)。对于 \(x=p,p^2\)，令 \(r=\lceil\log x/\log K\rceil,\ y=x^{1/r}\)。前篇乘积计数下界为
\[
 x(2\log x)^{-r}\ge x^{1/2+\delta}
\]
其中 \(\delta>0\) 只依赖 \(\eta\)。这里要注意上取整。若 \(\log K\ge(\log\log b)^2\)，则 \(r\log(2\log x)=o(\log x)\)，用 \(\log x\ge2\log K\) 即得。否则用
\[
 \frac{r\log(2\log x)}{\log x}
 \le \frac{\log(2\log x)}{\log K}+
 \frac{\log(2\log x)}{\log x}
 \le\frac1{2+\eta}+o(1).
\]
于是模 \(p^2\) 的子群大小超过 p，P 在单位上的值只依赖模 p 的剩余类。其不变子群
\[
 H=\{h\in\mathbb F_p^\times:P(hx)=P(x)\text{ 对一切单位 }x\}
\]
至少有 \(p^{1/2+\delta}\) 个元素。

## 两次扩大已知的乘子范围

前篇 Fourier 估计给出每个 H 陪集都有不超过 \(R=\lfloor p^{1-\delta/2}\rfloor\) 的代表。对 \(k\le p^{\delta/2}\) 和任一单位 x，取其陪集代表 u。有 \(ku\le p\)，所以 \(P(kx)=P(x)+P(k)\)。迭代 \(p-1\) 次得 \(P(k)=0\)，因为目标为 p 群。故这些 k 全在 H 中。

取固定整数 \(r>2/\delta\)。取 r 个至多 \(p^{1/r}\) 的素数相乘，得到 \(|H|\ge p/(2\log p)^r\)。再用 Fourier 估计，每个陪集均有不超过 \(p^{0.55}\) 的代表。重复上一步得到所有 \(k\le p^{0.45}\) 均在 H 中。

最后，在 \(1\le n\le p^{0.55}\) 中有大于 \(p^{0.45}\) 的素因子的整数至多
\[
 p^{0.55}\sum_{p^{0.45}<q\le p^{0.55},\,q\ {\rm prime}}1/q
 =(\log(11/9)+o(1))p^{0.55},
\]
由素数定理部分求和得到。其余全在 H 中，占比超过 \(1/2\) 一个固定正常数。若 H 为真子群，Fourier 估计给出的占比至多为 \(1/2+o(1)\)，矛盾。故 P 在单位上为零。此后按前篇取最后一次差分得到所需的精确指数。
