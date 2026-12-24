# 合并对数约束后的线性分辨率

取[双阶正核](gamma_cm_logboth_zh.md)，令 \(c_{mj}\) 分别为两组权重。现在只要求
\[
 \sum_{j=1}^N \left((j-1)c_{1j}+(j/2-1)c_{2j}\right)\log j=0 .
\]
仍有 \(\int\phi W=a+b\gamma\)。存在绝对常数 \(C\)，使得对充分大的 \(N\)，任意有理 \(a,b\) 若 \(a+b\gamma>C|b|/N\)，就能用上述正核实现。甚至只允许使用形式关系 \(\log(2j)=\log2+\log j\) 和 \(\log1=0\) 即可。

## 两阶间的导数

取只使用上述形式关系的子空间。沿用[双阶对偶](gamma_cm_logboth_rate_zh.md)，在正测度 \(\nu\) 下定义
\[
 U(s)=\int_0^1 X^{s-1}(1+t/2)^{-1}\,d\nu,\quad t=-\log X,\qquad\Re s>1 .
\]
于是 \(-U'(s)/2\) 是第二坐标的变换。对归一化非负对偶 \(\lambda A+\mu B+w a\)，因在一个共同的对数坐标空间中取商，存在同一个 \(g(j)\)，满足 \(g(1)=0,\ g(2j)=g(2)+g(j)\)，并且对 \(2\le j\le N\)
\[
 \begin{aligned}
 j^2U(j)&=\lambda+\mu j+w+(j-1)g(j),\\
 -j^3U'(j)&=2\lambda+\mu j+(3-j)w+(j-2)g(j).
 \end{aligned}
\]
令 \(G(s)=(s^2 U(s)-\lambda-\mu s-w)/(s-1)\)。第一式说明 \(G(j)=g(j)\)，将定义对复变量求导再用第二式得到
\[
 G'(j)=w/j.
\]
此处没有对仅在整数上成立的等式求导。

## 从整点到整段

函数 \((G'(s)-w/s)/(1+s)^2\) 在 \(\Re s>3/2\) 有绝对常数界，由 \(\nu\) 总质量有界可知。除去半平面中的有限 Blaschke 因子，得
\[
 |G'(x)-w/x|\ll (1+x)^2\prod_{j=2}^N
 \left|\frac{x-j}{x+j-3}\right|.
\]
在 \(N/8\le x\le N\) 上，取 \(N/2\le j\le N\) 已使乘积指数小，因每个因子一致小于某个固定的 \(r<1\)。故 \(G(x)-w\log x\) 在这段上与同一个常数之差为 \(O(e^{-cN})\)。

取最大的二次幂 \(2^k\le N\)。同时比较 \(2^k,2^{k-1}\) 两点，得 \(g(2)=w\log2+O(e^{-cN})\)。由 \(g(2^k)=k g(2)\) 可知上述常数本身指数小。再将任意 \(2\le j\le N\) 倍增至该区间，得到
\[
 g(j)=w\log j+O(e^{-c'N}),\qquad 1\le j\le N.
\]

## 正性与分辨率

故第一坐标测度与 \(R(t)e^{-t}dt\) 推前的前 \(N\) 个矩相差指数小，其中
\(R(t)=\lambda t+\mu+w(\phi(t)+\gamma(t-1))\)。在 \(j=1\) 处由约束直接得相等。由[Jackson 核测试](gamma_cm_lograte_zh.md)取 \(d=\lfloor\delta N\rfloor\)，得到 \(R(t)\ge-O(1/N^2)\) 在 \([1/2,2]\) 上一致成立。按[双阶定向](gamma_cm_logboth_rate_zh.md)取 \(B=N,\ A=N-b,\ b=\pm1,\ I=C/N\)，即可得到结论。

对 \(N=24\) 和[有限生成元](gamma_cm_loglp_zh.md)的全素数合并约束，使用[精确线性规划](verify_gamma_cm_exactlp.py)的 joint 选项得到
\(0.19426<\gamma<0.93615\)，[有理证书](verify_gamma_cm_certificate.py)给出每侧十个生成元。该数值仅用于核对积分公式和约束，理论上的 \(1/N\) 估计此处使用完整的正核锥。
## 匹配的下界

对任意非负非零的两阶核，甚至去掉对数约束，令 \(B=\int W,\ A=\int t W\)，则
\[
 \int\phi(t)W(t)dt\gg |B-A|/N.
\]
故上述分辨率在这一类核中为精确数量级。

取 Fourier 变换 \(R(y)=\int_0^\infty W(t)e^{-iyt}dt\)。因 \(W\) 是 \(e^{-jt},te^{-jt}\) 的线性组合，\(R\) 为分母整除 \(\prod_{j=1}^N(j+iy)^2\) 的真有理函数，且 \(|R|\le B\)。其实部与虚部写成实有理函数时分母次数至多 \(4N\)，各自的导数或恒零，或至多有 \(8N\) 个实零点。逐个单调区间估计变差即得 \(\int|R'|\ll NB\)。由 Fourier 反演 \(t W(t)\ll NB\)，所以 \(t\in[1/2,2]\) 上 \(W(t)\ll NB\)。

因此取充分小的绝对常数 \(\delta>0\)，在 \(|t-1|\ge\delta/N\) 上至少有 \(B/2\) 的质量。于是 \(I=\int\phi W\gg B/N^2\)。若 \(|A/B-1|\le1/2\)，又由 Jensen 得 \(I\gg (B-A)^2/B\)，取几何平均即得所求。在其余情形 \(I\ge |A-B|\cdot|\log(A/B)|\gg |A-B|\)。

特别地，若 \(\gamma\ne u/v\)，最小的正核节点上限与 \(1/|\gamma-u/v|\) 同阶，适用于距离趋零时。等号情形两个方向均无正证书。因此这一数量级刻画尚不排除等号。


