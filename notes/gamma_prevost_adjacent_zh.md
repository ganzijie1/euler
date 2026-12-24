# 相邻同余层的共同分母与一阶偏差

仍用[同余层记号](gamma_prevost_weighted_trace_zh.md)。对 \(P\) 取整数系数，\(s=P(1)\ne0\)。给定整数 \(1\le H<d\) 和 \(c_0,\ldots,c_H\in\mathbb Z\)，令 \(C=\sum c_h\)，记 \(R=\sum c_h R_{d+h}(P)\)。则
\[
 \left|\log\operatorname{den}(R)-\log\operatorname{den}(CR_d(P))\right|
 \ll N^2 H\log(ed/H).
\]
事实上每个差的分母仅由 \([jd,j(d+H)]\) 内的整数及常数 2 贡献，\(1\le j\le N\)。对连续 \(l\) 个正整数、末项 \(t\)，其最小公倍数整除
\[
 \binom tl\,{\rm lcm}(1,\ldots,l).
\]
因为对每个素数幂 \(p^k>l\) 若出现了倍数，则在二项系数的 Legendre 公式中该层贡献 1。故对数至多 \(O(l\log(et/l))\)，分段相加即得不等式。

当 \(C=0\)，公共长和消去，同时目标的 \(\gamma\) 系数也消去。若 \(C\ne0,\ \log|C|=o(Nd)\)，且 \(NH\log(ed/H)=o(d)\)，则在[接近最优次数](gamma_prevost_support_zh.md)的假设下仍有 \(\log\operatorname{den}(R)\gg_B Nd\)。对固定的非零 \(P\)，只须 \(H=o(d)\)，便有 \(\log\operatorname{den}(R)\sim C_Pd\)，其中仍要求相同的 \(C\) 条件。
## 精确消去对数的代价

要求 \(C\ne0\)，\(\sum c_h\log(d+h)=0\)。则
\[
 \sum |c_h|\ge |C|d\log d/H.
\]
此外 \(c_h\ne0\) 时 \(d+h\) 的每个素因子至多 \(H\)，因为较大的素数只出现于一个位置。第一式由移出 \(C\log d\) 及 \(\log(1+h/d)\le H/d\) 得出。

对非负的 \(P\)，记 \(g=J(P)\)。沿用[误差积分](gamma_prevost_signed_layers_zh.md)的 \(m_i\)。若 \(d/\log(N+2)\to\infty\)，且
\[
 \sum |c_h| (H/d)^2=o(|C|\log d),
\]
则
\[
 \sum c_h E_{d+h}\sim 2 C m_0(\log d)/d^2 .
\]
事实上以 \(z=\log(1+h/d)\) 为变量，\(E_{d+h}=F(e^{-2z}/d^2)\)。零处值至多 \(m_0/d^2\)，一阶导数为 \(-2m_0/d^2+O(m_1/d^4)\)，在非负实轴的二阶导数一致为 \(O(m_0/d^2)\)。用 \(\sum c_h z=-C\log d\) 和 \(m_1/m_0\ll\log^2(N+2)\) 即得。带符号权重刚达到必要大小时，消去对数反而放大误差约为原来按总权重计误差的 \(2\log d\) 倍，精确比例由上式给出。
## 权重和为 1 的具体构造

取 \(\log3/\log2\) 的相邻收敛分数 \(l/m,a/b\)，后者分母较大。令 \(\sigma=bl-am=\pm1\)，使用三层和权重
\[
 (2^a,\ 3^b,\ 2^{a-l}3^m),\qquad
 \sigma\big(-(a-l)b,\ -am,\ ab\big).
\]
权重和为 1，逐项检查 2 和 3 的赋值可知总对数为零。以最小一层为 \(d\)，最大层为 \(d+H\)。由收敛分数误差 \(H/d=O(1/b)\)，权重绝对值和 \(O(b^2)\)，\(\log d\asymp b\)。满足一阶偏差公式。

当 \(P=1\) 时，\(m_0=1/12\)，所以相应有理数 \(R\) 满足
\[
 \gamma-R\sim\frac{\log d}{6d^2},\qquad \log\operatorname{den}(R)\sim d.
\]
[核验程序](verify_gamma_prevost_adjacent.py)用整数核对权重和与素数赋值。首例使用 \(256,243,288\) 及 \(25,16,-40\)，既约分母按二进制计有 421 位。数值趋势由截断 Bernoulli 展开估计，未作为证明依据。



