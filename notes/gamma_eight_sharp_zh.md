# 正多项式整数目标的最优次数量级

设 \(s,a\) 为整数，\(s\to\infty,\ 1\le s(a-s\gamma)\le4\)。在[整数多项式条件](gamma_eight_compress_zh.md)下，最小次数满足
\[
 d_{\min}\asymp s^{1/8}(\log s)^{1/16}.
\]
下界见[次数下界](gamma_eight_degree_zh.md)。以下证明上界。

取 \(N\) 为不小于 \(B s^{1/8}(\log s)^{1/16}\) 的首个二次幂，\(B\) 固定充分大。记 \(T=N/32,\ m=N/64,\ R=N/2,\ L=N^2,\ y=N^2(1-x)\)，
\(\mathcal Dq=q(x)-q(x^2)\)。对多项式 \(p\) 记
\[
 E(p)=\int_0^\infty K(u)p(e^{-u})\,du
\]
其中 \(K\) 为[八阶正核](gamma_eight_monotone_zh.md)，所以 \(E(x^j)=G(j)\)。

## 低次数表示

取 \(Q(j)=P(2j)-P(j)\)，令
\[
 b=\frac{sP(L)-Q(m)}{Q(L/2)}\sim 8s/7,\quad
 p_0=s x^L+\mathcal D(x^m+b x^{L/2}).
\]
则 \(p_0\ge sx^L+x^m(1-x^m)\)，总质量和 \(P\) 矩均符合要求，\(E(p_0)\ll sN^{-16}+N^{-8}\)。写
\[
 p_0=s x^R+\mathcal D(x^m+q),\quad
 q=b x^{L/2}-s\sum_{i=0}^{\log_2(L/R)-1}x^{2^i R}.
\]
提出 \(x^T\)，逐项用[端点逼近](gamma_eight_filter_zh.md)中的 \(V_h\) 替换余下的 \(x^h\)。所得 \(q_1\) 支撑在 \([T,R]\) 且在 1 的零至三阶导数不变。记 \(e=\mathcal D(q_1-q)\)。由于所有指数之和为 \(O(N^2)\)，有
\[
 |e(x)|\ll s x^T\min(y^4,(1+y)^{-24}),\quad |E(e)|\ll sN^{-16}.
\]
后一式在 \(u\le1\) 用 \(K(u)\ll u^7,\ y\asymp N^2u\)，其余用 \(e^{-Tu}\)。
## 非负修正

为使对数和为零，要将 \(q_1(1)\) 增加
\(H=s\log_2 L-1-b\asymp s\log N\)。
对固定 \(0<\rho\le1/128\)，令 \(l=\lfloor\rho N\rfloor\) 并取
\[
 F_l(x)=c_l\int_0^x t^{T-1}(1-t)^3 A_l(t)^{16}\,dt,\qquad F_l(1)=1,
\]
其中 \(A_l\) 见[正多项式](gamma_eight_filter_zh.md)。支撑在 \([T,R]\)，在 1 的一至三阶导数为零。由 \(v=l^2(1-t)\) 换元得 \(c_l\asymp l^8\)，下界积分可取 \(1\le v\le2\)。此外
\[
 E(\mathcal D F_l)\asymp l^{-16}.
\]
确实，\(\mathcal D F_l(e^{-u})\) 为从 \(e^{-2u}\) 到 \(e^{-u}\) 的归一化积分。在 \(u\le1\) 时至多为常数乘 \((l^2u)^4(1+l^2u)^{-16}\)，在 \(1\le l^2u\le2\) 时有正常数下界。其余 \(u>1\) 利用 \(t^{T-1}\) 得指数衰减。积分估计常数可独立于固定的 \(\rho\) 选取，只要求 \(N\) 充分大，因 \(T/l^2\to0\)。

还有逐点下界
\[
 \mathcal D F_l(x)\gg_\rho x^T y^4(1+y)^{-17}.
\]
在 \([x^2,x]\) 中只取紧邻右端、长度为 \(x(1-x)/(2(1+T(1-x)))\) 的子区间。其上 \(t^{T-1}\gg x^{T-1}\)，\(1-t\asymp1-x\)，代入即得。所以对充分大的 \(N\)，\(H\mathcal D F_l\) 足够覆盖 \(|e|\)。
## 整数矩和指定输出

两个候选 \(p_0+e+H\mathcal D F_l\) 选用不同的固定 \(\rho\)。它们都有形式
\(s x^R+\mathcal D(x^m+q_2)\)，其中 \(q_2=q_1+H F_l\) 的零至三阶 Taylor 系数与 \(\rho\) 无关，零阶为整数。按[整数目标](gamma_eight_integer_zh.md)的最大公因数 6 的计算，把一至三阶系数各改变有界量成为整数，同时保持 \(P\) 矩。这可在 \(q_2\) 上加
\[
 J=x^T\sum_{i=1}^3 b_i(x-1)^i,\qquad b_i=O(N^{i-1})
\]
实现，依次解 Taylor 系数即可。有
\[
 |\mathcal D J|\ll N^{-1}x^m(1-x^m),\qquad
 E(\mathcal D J)=O(N^{-9}).
\]
前者由 \(z=N(1-x)\) 时 \(x^{T-m}\le e^{-z/64}\) 和 \(1-x^m\gg\min(1,z)\) 推出，后者由积分估计或前者直接得到。

现在这两个候选都保留至少一半的 \(x^m(1-x^m)\)。它们的 \(E\) 值为
\[
 H E(\mathcal D F_l)+O(sN^{-16}+N^{-8}).
\]
误差是 \(o(1/s)\)。先固定 \(\rho_1=1/128\)，选择 \(B\) 充分大使第一项小于 \(1/(2s)\)。再固定充分小的 \(\rho_2>0\) 使第一项大于 \(5/s\)。这可行，因为 \(H N^{-16}\asymp B^{-16}/s\)，且上述比较常数一致。取凸组合使 \(E=a-s\gamma\)，于是 \(C\) 输出恰为 \(a\)。两者在 1 的四个系数相同，故组合后的 \(q_2+J\) 保留整数 Taylor 系数。

最后逐字应用[保持正性的整数化](gamma_eight_compress_zh.md)的四阶差分取整，支撑仍满足其要求，误差至多 \(O(N^{-1})x^m(1-x^m)\)。这就证明了上界。

这项构造以整数 \(s,a\) 满足上述间距为前提。没有证明这种整数对无穷多。



