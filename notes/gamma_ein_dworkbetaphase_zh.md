# Beta 平均的鞍点与稀疏例外

令 \(b=2^h\)，沿用[实积分](gamma_ein_dworkbeta_zh.md)及[分母下界](gamma_ein_dworkbetaden_zh.md)。设
\[
 z_0=(3+i\sqrt7)/4,\quad f(z)=z-1+\log(z-1/2)-2\log z,\quad
 \theta=\operatorname{Im} f(z_0),\quad
 A=(2z_0-1)/\sqrt{f''(z_0)} .
\]
采用主值。则
\[
 V_h-\gamma=\frac{2h}b e^{-b(1/4+\log(2)/2)}
 \left(\operatorname{Re}(Ae^{ib\theta})+O(1/b)\right).
\]
因此在 \(h\le H\) 中，满足 \(B_h|V_h-\gamma|\le C\) 的正整数 h 至多 \(O_C(\log(2H))\) 个。

## 鞍点

\(x=b\) 的误差为 \(O(\sqrt b\,2^{-b})\)，可忽略。对 \(x=b/2\) 将积分线改到 \(t=bz,\ \operatorname{Re}z=3/4\)。在两线之间 \(|w|<1\)，其中 \(w=1-1/(2z)\)，且水平边积分由幂衰减趋零。由 Stirling 公式提出因子后，令 \(z=3/4+iy\)，积分变为
\[
 (1+O(1/b))\sqrt{b/(2\pi)}
 \int_{\mathbb R} e^{b f(z)}\sum_{j\ge1}\frac{w^j}{b+j}\,dy .
\]

有
\[
 |e^{f(z)}|=e^{-1/4}\frac{\sqrt{1/16+y^2}}{9/16+y^2}.
\]
其极大点只有 \(y=\pm\sqrt7/4\)，且 \(f'(z_0)=0,\ f''(z_0)=(7-i\sqrt7)/4\)。离开两个小邻域后指数严格变小，因和式至多 \(O(\log(2+|y|))\)，可保留两次方以保证尾部可积。在各邻域内和式一致等于
\[
 \frac{w}{b(1-w)}+O(b^{-2})=\frac{2z-1}{b}+O(b^{-2}).
\]
取 \(y=\operatorname{Im}z_0+v/\sqrt b\)，当 \(|v|\le b^{1/12}\) 时作 Taylor 展开，指数的二次项为 \(-f''(z_0)v^2/2\)，三次项及振幅的一次项均为奇函数，积分为零。余项按可积的高斯乘多项式估计为相对主尺度的 \(O(1/b)\)。邻域内更远部分由实部严格二次下降可略。合并共轭贡献得到前式。

## 稀疏性

直接计算
\[
 A^2=-1+i\sqrt7/7,\qquad \beta=-\overline A/A,\qquad \beta^2=z_0.
\]
由 \(z_0+z_0^{-1}=3/2\) 不为代数整数，\(\beta\) 也不可能是单位根。若清分母后的误差有界，则
\(e^{2ib\theta}=\beta+O(1/b)\)。

若另一候选为 \(h+d\)，将上式取 \(2^d\) 次幂，在单位圆上按望远镜求和控制误差，得到
\[
 |\beta^{2^d-1}-1|\ll 2^d/b.
\]
由[Baker 对数线性形式下界的单位圆推论](https://mathoverflow.net/questions/98149/the-resultant-of-an-arbitrary-polynomial-and-a-cyclotomic-polynomial)，存在固定 \(K>0\) 使左侧 \(\gg 2^{-Kd}\)。于是 \(d\ge h/(K+1)-O(1)\)，相邻候选 h 以固定大于 1 的比率增长，计数结论成立。
