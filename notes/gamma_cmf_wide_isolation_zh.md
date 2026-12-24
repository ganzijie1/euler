# 临界区域内小分母参数点的分离

在[方框计数](gamma_cmf_wide_boxes_zh.md)的假设下，每个边长 \(N/100\) 的方框中至多有一个满足分母条件的参数点。因此所计参数点数也是 \(O(\log N)\)。

设同一框内两点都满足分母条件。方框论证表明两行必须成比例，因为其中的公因子上下界只需行独立。故两个比值相同。由[误差差分](gamma_cmf_wide_steps_zh.md)，可设两点为
\((a-k,b-h),(a,b)\)，其中 \(k,h>0,\ h\asymp k\log N\)。
从大点先下调第三参数 \(h\) 步，再下调前两参数各 \(k\) 步。在 \(x=a-\theta\) 的基 \(1,x,x^2\) 中，设前段转移为
\(M=L_{b-h+1-a}\cdots L_{b-a}\)，后段首行为 \(w\)。矩阵见[两点估计](gamma_cmf_wide_pair_zh.md)。成比例给出
\[
 wM=\lambda e,\qquad e=(1,0,0),\quad 0\ne\lambda\in\mathbb Z .
\]
这里换基为整系数幺模变换，保留第一坐标。后段矩阵只含 \(2k\) 次参数下降，两端换基的大小也为多项式，故 \(\log\|w\|=O(k\log N)\)。

反过来，用 \(\det L_D=(D+a)^2\) 得
\[
 w=\frac{\lambda}{(b!/(b-h)!)^2}\,
 e\,\operatorname{adj}L_{b-a}\cdots\operatorname{adj}L_{b-h+1-a},\qquad
 \operatorname{adj} L_D=\begin{pmatrix}
 D+2a&-1&1\\a^2&D&-D\\-Da^2&2aD+a^2&D^2
 \end{pmatrix}.
\]
注意这里的分母为阶乘比的平方，单用 \(|\lambda|\ge1\) 不能给出所需增长。由第一列的转移另有
\[
 \lambda=\left(\frac{a!}{(a-k)!}\right)^2
 \frac{b!}{(b-h)!}\frac{Q_{a-k,b-h}(1)}{Q_{a,b}(1)}.
\]
每下调一次第三参数，权重乘 \((s-j)/s\ge1-a/s\ge1/2\)。每下调一对最小参数，从 \((t,t,l)\) 到 \((t-1,t-1,l)\)，保留 \(j=0\) 即可处理常数项，其余各项 \(j\ge1\) 与新和的 \(j-1\) 项之比为 \(t^2(l-j+1)/j^2\le t^2l\)。故
\(\log|\lambda|\ge h\log b-O(h+k\log N)\)。

第一步伴随矩阵给行 \((b+a,-1,1)\)。其后行 \((u,v,c)\) 保持 \(c>0,\ |u|\le 3bc,\ |v|\le c\)。事实上 \(D\asymp b,\ a=o(b)\)，下一行末项为 \((D^2+O(b))c\)，中项为 \(O(ab+b+a^2)c=o(b^2)c\)，首项为 \(O(b^2+ba^2)c=o(b^3)c\)。因此每一步末项至少乘固定正常数乘 \(b^2\)。代回逆矩阵公式，
\[
 \log\|w\|\ge h\log b-O(h+k\log N+\log b).
\]
这与 \(h\asymp k\log N\) 及后段上界矛盾。
