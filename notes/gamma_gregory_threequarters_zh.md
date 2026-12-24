# 原始 Gregory 截断在全部长度上的分母下界

取 \(C(Y)=1\) 的[截断和](gamma_gregory_digit_zh.md)，记最简分母为 \(b_n\)，下标 n 为最后一项的次数。以下研究推导给出
\[
 \liminf_{n\to\infty}\frac{\log b_n}{n\log n}\ge\frac34 .
\]
同样结论适用于任一固定非零整数单项式 \(C(Y)=cY^{b-1}\)。该结论不使用 ζ 值独立性。

取固定 \(0<\epsilon<1/10\)。先考虑 \(n^\epsilon\le p\le n^{1/2-\epsilon}\)。写 \(n=pk+a,\ k=(p-1)u+t\)。[素数相位估计](gamma_gregory_primephase_zh.md)对每个二倍区间 \([P,2P]\) 仍给出
\[
 (\{n/p\},\{n/(p(p-1))\})
\]
的联合均匀分布。这里只需两个坐标，所以首个非零 Laurent 次数至多为 2，\(n/P^2\) 已超过 P 的固定正次幂。同理单个 \(\{n/p^2\}\) 均匀分布，不要求与前两者联合均匀。故比例 \(1/2+o(1)\) 的素数满足 \(a+t<p-1\)，而 \(k\bmod p\) 落在 \(0,\ldots,\lceil1/\epsilon\rceil\) 的比例为 \(o(1)\)。三处误差关于所取区间一致。由于 \(M_t=cb^t\) 在充分大 p 处为单位，非进位公式在这批素数上给分母贡献至少 \(\lfloor n/p\rfloor\log p\)。

均匀分布还适用于每个固定比例的子区间，上述指数和证明只改动求和界即可。将 p 的区间分成固定个数的小段，以阶梯函数逼近 \(P/p\)，再用素数定理，每个完整的二倍区间所得贡献至少为 \(n(\frac12\log 2+o(1))\)。舍去端点不完整区间，第一段合计至少
\[
 \left(\tfrac14-\epsilon-o(1)\right)n\log n .
\]

对 \(p>n^{1/2+\epsilon},\ p\le n\)，取 \(K=\lfloor n^{1/2-\epsilon}\rfloor\)。若进位则 p 整除某个 \(n+i,\ 1\le i\le K+1\)。这一损失按[按商分组](gamma_gregory_uniformthird_zh.md)的论证至多 \(O(K^2\log n)=o(n)\)。没有零矩和矩的素因数损失，因为所有 p 均充分大且 \(M_k=cb^k\)。故第二段贡献至少
\[
 \left(\tfrac12-\epsilon-o(1)\right)n\log n .
\]
两段相加再令 \(\epsilon\) 趋于零即得结论。
