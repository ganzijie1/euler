# 等距局部展开所需的周期函数增长

在[局部模拟](gamma_twisted_glue_zh.md)中取 \(D,m\ge1\)。令 h 为 1 周期全纯函数，在 \(|\operatorname{Im}x|\le R\) 有界，且
\[
 h(j/D+z)=\delta z+O(z^{2m+1}),\qquad j=0,\ldots,D-1 .
\]
设 \(q=e^{-2\pi DR}\)。若 \(mq=o(1)\)，则所有这些 h 的上确界范数的下确界为
\[
 (1+o(1))\frac{|\delta|q^{-m}}{2\pi D m\binom{2m}m}.
\]
下面给出显式界。

## 下界

把 h 对 D 次平移平均，再取奇部。不增加范数且保持全部条件，故可设
\(h(x)=\sum_{k\ge1}a_k\sin(2\pi D k x)\)，其中 \(|a_k|\le2\|h\|q^k\)。对
\(P(y)=\prod_{j=1}^{m-1}(1-y/j^2)\)
用前 m 个奇阶导数，得
\[
 \delta/(2\pi D)=\sum_{k\ge m}k a_k P(k^2).
\]
而 \(k|P(k^2)|=(k+m-1)!/((k-m)!(m-1)!^2)\)。按二项级数求和得
\[
 \|h\|\ge\frac{|\delta|q^{-m}(1-q)^{2m}}{2\pi D m\binom{2m}m}.
\]

## 上界

取 k 从 1 至 m，使用
\[
 a_k=\frac{\delta}{2\pi D}\frac{2(-1)^{k-1}}{k}
 \frac{\binom{2m}{m-k}}{\binom{2m}m}.
\]
因为 \(k a_k\) 除去共同因子 \(\delta/(2\pi D)\) 是节点 \(1^2,\ldots,m^2\) 在零点的插值权重，所有奇导数条件成立。记目标主项为 U，利用正弦在边界上的最大模得
\[
 \|h\|/U\le(1+q^2)\sum_{j=0}^{m-1}\frac{m}{m-j}\binom{2m}j q^j
 \le(1+q^2)((1+q)^{2m}+2mq(1+q)^{2m-1}).
\]
其中使用 \(m/(m-j)\le1+j\)。当 \(\delta=0\) 直接取零函数。
