# 许多矩同时清分母的阶乘代价

令 \(B=U(1),\ C_j=\int_0^1 t^jU(t)dt,\ P=t^2U'+(t-1)U\)，其中 U 为整系数多项式。假定 \(B\ne0\) 且正整数 D 同时清掉 \(C_0,\ldots,C_m\) 的分母，\(D\|P\|_\infty<1\)。则对 \(d=\lfloor m/2\rfloor,\ m\ge2\)，有
\[
 D(|B|+|C_0|)\ge d! \exp(-O(\sqrt d+\log d)).
\]
若进一步 \(\|P\|_\infty\le |B|\exp(-4\sqrt d)\)，则
\[
 D |B|\ge d!\exp(2\sqrt d-O(\log d)).
\]

## 小误差使递推精确

分部积分得
\[
 \int_0^1 t^{j-1}P(t)dt=B-jC_j-C_{j-1}\quad(1\le j\le m).
\]
乘 D 后是绝对值小于 1 的整数，只能为 0。因此
\[
 DC_0\equiv DB\sum_{i=0}^{m-1}(-1)^i i!\pmod{m!}.
\]

## 两个相邻的 Laguerre 逼近

定义
\[
 L_s(-t)=\sum_{j=0}^s\binom sj t^j/j!,\quad
 Q_s=s!L_s(-1),\quad
 P_s=s!\int_0^\infty e^{-t}\frac{L_s(-1)-L_s(t)}{1+t}dt.
\]
这两个数都是整数。对任意 \(m\ge2s\)，
\[
 Q_s\sum_{i=0}^{m-1}(-1)^i i!-P_s\equiv0\bmod (s!)^2.
\]
确实将有限和写成 \(1/(1+t)\) 的几何展开后逐项积分。等价地，先把 \(Q_s\) 扩为 \(s! z^s L_s(-1/z)\)，乘 \(\sum_{i\ge0}(-1)^ii!z^i\)，低于 s 阶的部分在 1 处为 \(P_s\)。第 \(s+l\) 项系数为
\[
 (-1)^l s! l!\sum_{j=0}^s(-1)^j\binom sj\binom{l+j}j
 =(-1)^{l+s}s!l!\binom ls,
\]
因而恒被 \((s!)^2\) 整除。截断 m 以后的原级数项也有此因子。

又由 Rodrigues 公式及分部积分，
\[
 G Q_s-P_s=s!\int_0^\infty\frac{e^{-t}t^s}{(1+t)^{s+1}}dt,\qquad G=eE_1(1).
\]
所以 \(P_s/Q_s\) 严格递增。\(Q_s\le s! e^{2\sqrt s}\) 由 \(\binom sj\le s^j/j!\) 得出，且积分为 \(O((s+1)e^{-2\sqrt s})\)，因为 \(t+s/(1+t)\ge2\sqrt{s}-1\)，对 \(t>s+2\sqrt s\) 直接用指数尾界。

取 \(s=d,d-1\)，至少一个整数 \(D(C_0 Q_s-B P_s)\) 非零，故绝对值至少 \((s!)^2\)。直接用大小上界得到第一式。再用[第二积分误差](gamma_cm_dickmansecondmoment_zh.md)及上面的积分估计得到第二式。

这一步对所有 U 成立，不需要假设 \(\gamma\) 有理。小误差和共同分母若能同时达到所列假设，才会产生阶乘约束。
[精确检查](verify_gamma_cm_dickmanmanymoment.py) 核对 169 阶的同余及相邻行列式。
## 固定比例下更强的分母代价

沿用[第二个积分](gamma_cm_dickmansecondmoment_zh.md)的有理性假设及参数，取 \(B=qk!\)。若 D 清掉 \(C_0,\ldots,C_k\)，且 \(D\varepsilon<1\)，则由上面的同余
\(k!\mid DC_0\)。
故
\[
 \|D q G\|_{\mathbb R/\mathbb Z}\le4D\varepsilon/k!,
 \quad G=eE_1(1),\quad\varepsilon=\|\mathcal LU\|_\infty .
\]
由该文的 E 函数度量，对任意 \(\eta>0\) 有 \(D^{2+\eta}\varepsilon\gg_{\eta,q} k!\)。于是当误差达到 \(\log\varepsilon=-(2L-2+o(1))k\log k,\ L>3/2\) 时，
\[
 \log D\ge (L-1/2-o(1))k\log k .
\]
这在 \(D\varepsilon\ge1\) 的情形也成立，因为 \(2L-2>L-1/2\)。与单个积分的下界相比，主项系数增加了 1。
