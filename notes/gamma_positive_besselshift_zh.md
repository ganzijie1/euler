# 共同平移欧拉常数的方向在每个正则子商上作用平凡

沿用[正则子商](gamma_positive_besselregular_zh.md)的有限组系统。以下在 \(\mathbb C(t)\) 的 Picard–Vessiot 域内工作，群元固定全体复常数。对 \(0<b\le1\) 为有理数，考虑沿正实轴的解
\[
 D_b(t)=\int_t^\infty e^{-(1+b^2)x}I_b(x)\frac{dx}x
       =-\gamma-\log t-H_{b,-1-b^2}(t),
\]
并取 \(D_0(t)=E_1(t)=-\gamma-\log t-A_{-1}(t)\)。后一恒等式及前式的常数项由[圆周平均](gamma_positive_besselmany_zh.md)得到。对任意复数 c，有同一个微分 Galois 变换满足
\[
 D_b\mapsto D_b-c,\qquad
 K_0(2bt)\mapsto K_0(2bt)-c I_b(t)\quad (b>0),
\]
同时固定指数、全部 \(I_b,V_b\) 以及 \(\log t\)。它在每个无穷远正则的张量子商上作用平凡。这里只移动解，\(\gamma\) 本身作为底域常数始终固定。

## 包含对数的独立性

置 \(\ell=\log t,\ B_b=G_b/I_b-\ell\)。令 L 为由指数 \(e^{t/D}\)、全部 \(I_b,V_b\) 和全部 B_b 生成的微分域。由于 \(I_b B_b\) 为第二个解，且 \(B_b'=-1/(tI_b^2)\)，L 恰为约化部分的 Picard–Vessiot 域。下面说明
\[
 \ell,\quad W_m=A_m+\ell,\qquad W_{b,k}=H_{b,k}+\ell
\]
在 L 上代数独立，m 非零。

事实上先在由指数和 \(I_b,V_b\) 生成的域上把全部 B 一同加入待证独立的原函数列表。按[负二次项](gamma_positive_besseljoint_zh.md)比较，B 的系数必须全为零。按[一次项与指数权重](gamma_positive_besselmany_zh.md)比较，其余 W 的系数也全为零。最后仅剩 \(\ell'=1/t\)，用相同的零次项抽取与 Riccati 极点消去，只会留下有理函数的导数等于常数乘 \(1/t\)。留数迫使常数为零。

## 同时移动解

完整 Picard–Vessiot 群在 L 上的核由原函数的常数平移组成。核在上列 \(\ell,W_m,W_{b,k}\) 的平移坐标上满射。否则向量群的像落入某个真线性子空间，存在一个非零线性组合被核固定，故属于 L，违反独立性。

在 L 上各尺度可独立取剪切 \(B_b\mapsto B_b-c\)，固定第一列及指数。将此群元提升到完整群。因为 \(\ell,W_m,W_{b,k}\) 的导数都固定，提升后它们各自只增加常数。再用上段满射调整，使 \(\ell\) 固定、\(W_{-1}\) 与 \(W_{b,-1-b^2}\) 各增加 c。由
\[
 K_0(2bt)=(B_b-\gamma-\log b)I_b
\]
得到开头公式。因变换固定 \(\ell\)，由[正则分类](gamma_positive_besselregular_zh.md)在每个所述正则子商上均为恒等。

## 哪些性质没有被保持

对 \(c\ne0\)，新解 \(D_b-c\) 在正实无穷远趋于 \(-c\)，而 \(K_0(2bt)-c I_b\) 指数增长。变换也不必保持取值点上的代数关系。例如 \(\ell\) 固定时 \(A_{-1}\) 增加 c，原点的零值没有保持。故它没有给出数值域上的自同构。若直接把解的微分 Galois 作用当作实数周期的轨道作用，将会得到未证明的结论。
