# 圆周模型里所有第一变量系数的混合矩

在[三变量圆周模型](gamma_ein_phase_zh.md)中，记
\[
 P=\sum_{d=0}^s U^d A_d(V,W),\quad
 U=2f(w)-f(w^2)-r,\quad V=e^{-w^2},\quad W=e^{iw^2}.
\]
取固定有理数 \(r\)，\(P\) 为高斯整数系数，各变量次数不超过 \(s\)，\(\log H(P)\le s^{0.025}\)，在原点的复合消失阶至少为 \(L=\lceil s^{1.51}\rceil\)。记 \(T=L/s\)。有常数 \(c>0\)，使
\[
 P\in (V-1,W-1)^{\lfloor c\sqrt T/\log s\rfloor}.
\]
不要求 \(r=\gamma\)。

## 第一次使用素数

取 \(T/10<p<T/5\)。在次数 \(pt+j,\ 0\le t\le s,\ 0\le j<p\) 处乘 \(p^{2t}\)，取模 \(p\)。按[高阶提取](gamma_ein_prime_jets_zh.md)，只有 \(U\) 中 \(2f(w)\) 的指标 \(p\) 项能达到相应赋值损失。指数函数的指标 \(l\) 满足 \(v_p(l!)<2\lfloor l/p\rfloor\) 当 \(l\ge p\)，所以不会增加等号情形。所得同余为
\[
 [w^j X^t]P(U+X,V,W)\equiv0\pmod p.
\]
这里已除去单位 \((-2)^t\)。在截断环中以 \(X-U\) 替换 \(X\)，得 \(A_d(V,W)\) 对所有 \(d\) 都在 \(p,w^p\) 模下消失。

写 \(A_d=\sum a_{jk}V^jW^k\)，记 \(\xi_{jk}=-j+ik\)。取第 \(2l\) 项乘 \(l!\)，得到 \(\sum a_{jk}\xi_{jk}^l\equiv0\bmod p\) 对 \(2l<p\) 成立。此高斯整数的对数大小至多
\(s^{0.025}+2\log(s+1)+l\log(2s)\)。故存在固定 \(c_1>0\) 使
\[
 \sum a_{jk}\xi_{jk}^l=0\quad(0\le l\le N=\lfloor c_1 T/\log s\rfloor).
\]

## 第二次使用素数

取 \(D=\lfloor c\sqrt T/\log s\rfloor\)，令 \(Y=N/(4D)\)。对 \(Y<q<2Y\) 中满足 \(q\equiv3\bmod4\) 的素数，\(\xi^q\equiv\overline\xi\pmod q\)。于是当 \(\alpha+\beta\le D\) 时，因 \(\alpha+q\beta\le N\)，有
\[
 \sum a_{jk}\xi_{jk}^\alpha\overline{\xi_{jk}}^\beta\equiv0\pmod q .
\]
原系数 \(a_{jk}\) 始终不取共轭。左侧绝对值对数至多 \(s^{0.025}+2\log(s+1)+D\log(2s)\)。由算术级数的素数定理，区间中这些素数的对数和渐近于 \(Y/2\)。取 \(c\) 足够小便得到严格等式。因 \((\xi,\overline\xi)\) 与 \((j,k)\) 之间是可逆线性变换，全部总次数不超过 \(D\) 的混合矩为零。改用二项式基即得 \(A_d\in(V-1,W-1)^{D+1}\)。

这个结论控制在 \(V=W=1\) 的混合偏导数。[实方向的估计](gamma_ein_grid_zh.md)控制在 \(V=0,\ U=\gamma-r\) 的一组偏导数。两个位置不同。

## 在整条参数曲线上同时提取偏导数

记 \(D_+=-V\partial_V+iW\partial_W,\ D_-=-V\partial_V-iW\partial_W\)。取 \(1\le m\le s^{0.255}/(\log s)^2\)。则所有总阶数至多 \(m\) 的偏导数代入原曲线后均有
\[
 \operatorname{ord}_0(\partial^\alpha P)(U,V,W)\gg_r L/(m^2(\log s)^2).
\]

先用第一次提取的同一同余，素数改取 \(L/(100m)<p<L/(50m)\)，只提取 \(0\le t\le4m\)。得到 \(P_t=[X^t]P(U+X,V,W)\) 在原曲线上消失到 \(N=\lfloor c_2 L/(m\log s)\rfloor\) 阶。清分母用 \(b^s(j!)^2\)，其中 \(b\) 是 \(r\) 的分母。对数大小为 \(O_r(s+(j+m+1)\log s)\)，可由该区间素数乘积吸收。

再取 \(Z=N/(20m)\)，选 \(Z<p<2Z,\ p\equiv3\bmod4\)。将 \(U\) 的次数小于 \(p\) 的截断记为 \(U_0\)。对 \(0\le t,n\le m,\ 0\le j<p\)，
\[
 [w^{2pn+j}]P_t(U_0,V,W)=0.
\]
事实上在 \(U\) 处按 \(U_0-U\) 展开，只有前 \(2n+1\) 项可能贡献，所需 \(P_{t+l}\) 已有消失阶 \(N\)。

对该等式乘 \(p^n n!(-1)^n\)，模 \(p\) 化简得
\[
 [w^j](D_-^n P_t)(U,V,W)=0\pmod p.
\]
为核对此式，将每项写为 \(B(U_0)e^{\xi w^2}\)。\(B(U_0)\) 为 \(p\) 整，指数指标至多 \(pn+\lfloor j/2\rfloor<p^2\)，故只有 \(pn+l,\ 2l\le j\) 的项留下。由 Wilson 定理 \((pn+l)!/p^n\equiv(-1)^n n!l!\)，且 \(\xi^{pn}\equiv\overline{\xi}^{\,n}\)。剩余次数小于 \(p\) 时可以换回 \(U\)。

此处 \(Z/s\to\infty\)，再清分母后同样有 \(O_r(s+(j+m+1)\log s)\) 的高度代价。故所有 \(D_-^nP_t\) 在曲线上消失到 \(N'=\lfloor c_3Z/\log s\rfloor\) 阶。沿曲线有
\[
 2w(D_+Q)(U,V,W)=\frac{d}{dw}Q(U,V,W)-U'(w)(\partial_UQ)(U,V,W).
\]
因 \(D_\pm,\partial_U\) 两两交换，每多取一次 \(D_+\) 最多损失两阶，同时需保留一次额外的 \(U\) 导数。故总阶数至多 \(m\) 的这三种导数都有 \(N'-2m\) 的下界。由 \(V,W\) 在零点为单位，普通偏导也有同一界。

例如取 \(m=\lfloor s^{0.1}\rfloor\)，可把[取值曲线](gamma_ein_grid_zh.md)的插值估计用于所有这些偏导，参数 \(T\) 换成足够小的常数乘 \(s^{0.31}/(\log s)^2\)。归一化前的系数对数高度最多增大 \(O(m\log s)\)，仍低于此参数。因此在 \(r=\gamma\) 下，\(P\) 的 \(U^i V^j\) 系数对 \(i\le c_4s^{0.155}/\log s,\ j\le m\) 全部为零。这一具体范围也包含在[下包络估计](gamma_ein_phase_zh.md)所排除的区域内。

[精确计算](check_gamma_ein_frobenius.py)对 \(p=7,11,19\) 和四种复频率检验了两个单项同余，合计 4544 项通过。第一式包括提取阶大于素数的情形，第二式检验至 \(n=p-1\)。

## 归一化后消除固定分母的整次幂

对固定非零有理 \(r=A/B\)，改用 \(\widehat U=(2f(w)-f(w^2))/r-1\) 为第一个坐标。设在这一组坐标上重新取整系数或高斯整数系数的 \(P\)，保持前述次数、高度和零阶要求。则整条曲线的偏导结论允许
\[
 1\le m\le L^{1/3}/\log s.
\]
具体地，将第一轮与第二轮的第 \(j\) 项都乘 \(|A|^j(j!)^2\)。因为 \(\widehat U(0)=-1\)，至多 \(j\) 个因子选非常数项，其余因子常数的模为 1。挑选因子付出的对数代价为 \(O((j+1)\log s)\)。选取 \(P_t\) 和 \(D_-^n\) 至多再损失 \(O(m\log s)\)，所以两轮整数对数上界均为
\[
 s^{0.025}+O_r((m+j+1)\log s).
\]
第一轮的 \(-2\) 变为 \(-2/r\)，对充分大素数仍为单位。第二轮 \(Z\asymp L/(m^2\log s)\)，有 \(Z/(m\log s)\to\infty\) 且 \(Z/s^{0.025}\to\infty\)，可使用同一证明。最后 \(N'/m\to\infty\)，偏导次数损失可吸收。尤其
\[
 P\in (U+1,V-1,W-1)^{\lfloor L^{1/3}/\log s\rfloor}.
\]
这里是重新在归一化坐标上选择 \(P\)。原来取定的 \(P\) 直接代换会有额外高度开销。抽屉原理在归一化坐标上仍给出对数高度 \(O_r(s^{0.02}\log s)\) 的非零解。
