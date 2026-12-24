# 固定质量下成功消去对数的阶数间隔

取[一次投影](gamma_bernoulli_oddproject_zh.md)中 \(100\mid m\) 的阶数。写 \(L_m=\sum B_p\log p\)，正误差为 \(E_m=S_m\gamma-A_m+L_m\)。对充分大的 \(M\)，区间 \([M,2.31M]\) 中至多一个这样的阶数能满足
\[
 \|L_m\|\le E_m/2.
\]
这里允许任意符合前文误差界的远处整化修正。更一般地，在每阶允许再乘正整数 \(q_m=e^{o(m)}\)，检验 \(\|q_mL_m\|\le q_m E_m/2\)，结论仍成立。此结论允许无限稀疏的成功阶数，也允许一次都不成功。

## 归一化误差的精确阶

置 \(r=1/100,\ F(y)=(2/(1+\sqrt{1-y}))^2\)。取 \(\eta\in(0,1)\) 满足 \(\eta F'(\eta)/F(\eta)=r\)，即 \(\eta=1-(1+r)^{-2}\)。设
\[
 h=\log F(\eta)-r\log\eta,\quad
 u_*=\frac1{1+\sqrt{4+2r}},\qquad
 f=\log u_*+2\log(1-u_*)+r\log(1-u_*^2).
\]
则存在固定 \(c>0\)，使
\[
 E_m/S_m\sim c m^{-3/2}e^{-\lambda m},\qquad
 \lambda=\log4-h-f=3.2478176\ldots .
\]

为说明这一点，端点插值中 \(a=m+1\)，故生成函数是 \(F(y)^m G_m(y)\)，其中 \(G_m\) 在任意闭子圆盘上一致趋于 \(G(y)=(1-y)^{-1/2}\)。在半径 \(\eta\) 的圆上取系数，固定 \(l\ge1\) 有
\[
 b_{rm-l}\sim\frac{e^{mh}\eta^lG(\eta)}{\sqrt{2\pi m\sigma^2}},
\quad
 \sigma^2=\eta\frac d{d\eta}\left(\eta F'(\eta)/F(\eta)\right)>0 .
\]
确实，\(F(\eta e^{it})/F(\eta)\) 是取每个非负整数值都有正概率的分布的特征函数，模在 \(0<|t|\le\pi\) 严格小于一，零点附近对数展开为 \(irt-\sigma^2t^2/2+O(t^3)\)。代入 Cauchy 积分并将 \(t\) 放大 \(\sqrt m\) 倍即得，取绝对值还给出对所有 \(1\le l\le rm\) 一致的上界 \(O(e^{mh}\eta^l/\sqrt m)\)。

因此在 \(x=1-uv>\eta\) 的紧子区间内，\(\sum_{j<rm} b_j x^j\) 除以 \(e^{mh}x^{rm}/\sqrt m\) 后一致趋于
\(G(\eta)\eta/((x-\eta)\sqrt{2\pi\sigma^2})\)。
双 Beta 表示中剩余指数函数为
\[
 \Phi(u,v)=\tfrac12\log(uv)+\log((1-u)(1-v))+r\log(1-uv).
\]
取对数坐标后严格凹且 Hessian 负定，唯一最大点为 \((u_*,u_*)\)，值为 \(f\)。在 \(x\le1/2\) 的区域直接用生成函数在 \(\eta\) 的值界定和为 \(O(e^{mh})\)，而 \((1-u)(1-v)\le (1-1/\sqrt2)^2<e^f\)。其余区域由二维 Laplace 法给 \(m^{-1}\) 因子，余弦变换在峰值趋于 \(1/\pi^2\)，剩余权 \((uv)^{-1/2}\) 可积。再乘 \(4^{-m-1}\) 得所述等价式，远处修正指数更小。

## 整数行列式

[有限数值复核](verify_gamma_bernoulli_oddgap.py)单独计算去掉余弦变换的双 Beta 质量，与相应的主项比较，\(m=100,200,\ldots,6400\) 每次翻倍时比值从 0.90105 趋近到 0.99833。该核验只涉及正权重积分。

若 \(m<n\le2.31m\) 均成功，存在整数 \(a_j\) 使
\[
 E_j/(2S_j)\le\gamma-a_j/(q_j S_j)\le 3E_j/(2S_j),\quad j=m,n.
\]
由等价式及 \(n-m\ge100\)，两有理数不同。分母共有因子 \(4^{m+k_m}\)，故距离至少为
\[
 \frac{4^{m+k_m}}{q_mS_m q_n S_n}
 =\exp(-1.01n\log4+o(m)).
\]
这与距离至多 \(O(e^{-\lambda m})\) 矛盾，因为 \(2.31\cdot1.01\log4<\lambda\)。
