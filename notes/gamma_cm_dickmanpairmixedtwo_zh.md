# 同时在零和无穷远插值

取 \(b=(1,2,4),\ c=(1,-2,1)\)。写
\[
 F_i(x)=b_i x e^{b_i x} E_1(b_i x),\quad
 E_1(t)=\int_t^\infty e^{-u}\frac{du}{u},\qquad
 \widehat F_i(x)=\sum_{l\ge0}l!(-b_i x)^{-l}.
\]
前者在正实轴有后者作为渐近展开，反复分部积分即可。后者在 \(x=1\) 时还在每个奇素数处收敛。定义实线性形式
\[
 L_x(q,p)=\sum_{i=1}^3\frac{c_i}{b_i}e^{-b_i x}(p_i-q F_i(x)).
\]
这里 \(F_i(1)=1+\alpha_{b_i}\)，见[积分拆分](gamma_cm_dickmanpairmixedsplit_zh.md)。由于 \(\sum c_i=\sum c_i\log b_i=0\)，
\[
 \sum_i c_i E_1(b_i x)
 =\sum_{l\ge1}\frac{(-1)^{l+1}x^l}{l\,l!}\sum_i c_i b_i^l
\]
是整函数，可直接对两边求导并取零点极限验证。于是 L 对多项式行的取值也是整函数。

## 混合逼近引理

令 \(0\le k\le Cn\)，\(J=3n+k+\lceil n/\sqrt{\log n}\rceil\)。存在四个线性无关的整数行 \(R=(q,p_1,p_2,p_3)\)，同时满足
\[
 \begin{split}
 \|R\|_\infty &\le J!\exp(o(n\log n)),\\
 |L_1(R)| &\le (J!/k!)\exp(o(n\log n)),\\
 p_i-q\widehat F_i(1)&\in J!n!\,\mathbb Z_p
 \qquad(p\ne2).
 \end{split}
\]

## 构造初始行

暂取多项式 \(q=\sum_{j=0}^J u_j x^j/j!\)。以 \(q\widehat F_i\) 的非负次幂部分为 \(p_i\)。要求其余 \(x^{-l}\) 项在 \(1\le l\le n\) 时为零，并且 \(L_x(q,p)\) 在 0 消失至少 k 阶。负次条件可写为
\[
 \sum_{j=0}^J u_j\binom{j+l}j(-b_i)^{-j}=0.
\]
\(p_i\) 在 \(x^h/h!\) 基下的系数为
\(\sum_{j\ge h}u_j(-b_i)^{h-j}/\binom jh\)。
二项式系数整除 \(\operatorname{lcm}(1,\ldots,J+1)\)，由逐层数进位可知。因此这两组方程在清分母后都有至多 \(e^{O(n)}\) 的整数系数，实端取 Taylor 系数时先乘该阶阶乘并用上述整函数级数。未知数比方程数多至少 \(n/\sqrt{\log n}\)，抽屉原理给出非零整数向量 u，高度为 \(\exp(o(n\log n))\)。

## 同一个微分算子

定义
\[
 \mathcal D(q,p_i)=(\theta q+q,\ \theta p_i-b_i x(p_i-q)),\qquad\theta=x\partial_x.
\]
因为 \(\theta F_i=(1+b_i x)F_i-b_i x\)，对实解和形式解均有
\[
 (\mathcal D R)_{p_i}-(\mathcal D R)_q F_i
 =(\theta-b_i x)(p_i-qF_i).
\]
故 \(L_x(\mathcal D R)=\theta L_x(R)\)。记 \(R_j=\mathcal D^j R\)，头四行的行列式 \(\Delta(x)\) 非零。将第一列乘 x，其余各列改为减去原第一列乘 \(F_i\) 后再乘 \(e^{-b_i x}\)，即可得到下列函数的 \(\theta\)-Wronski 行列式
\[
 x q(x),\qquad e^{-b_i x}(p_i(x)-q(x)F_i(x)).
\]
这些函数在正实轴上线性无关。每个括号的无穷远渐近展开都有非零首项，否则 \(\widehat F_i\) 是有理函数的展开，与阶乘增长矛盾。依指数衰减速度依次比较即得独立性。由解析性可知 Wronski 行列式不恒零。

在零点，将任一个 p 列换为 \(L_x(R_j)\) 一列，其原系数在 0 是单位，故 \(\operatorname{ord}_0\Delta\ge k\)。在无穷远作形式减列，后三列的各项均为 \(O(x^{-n+2})\)，故 \(\deg\Delta\le J-3n+6\)。于是 1 处重数至多 \(J-3n-k+6=o(n)\)。按[微分行列式](gamma_cm_dickmanpairmixedunequal_zh.md)的逐行提升法，在 \(0\le j\le J-3n-k+9\) 中可选出四行在 1 处独立。

## 估计

把初始行先乘 \(2^{2J}J!\)，各多项式即有整数系数。有限处误差的负次 \(x^{-l}\) 系数在乘前为
\[
 -l!(-b_i)^{-l}\sum_j u_j\binom{j+l}j(-b_i)^{-j}.
\]
仅 \(l>n\) 的项可能非零。迭代 \(\theta-b_i x\) 不损失任何奇素数整除性，在 1 求和仍有 \(J!n!\) 因子。

实处，未乘前各多项式在阶乘基下的系数至多 \(\exp(o(n\log n))\)。迭代 \(o(n)\) 步，每步至多放大 \(O(n)\) 倍。由指数级数与前述整函数展开，未乘前 \(L_x(R_j)\) 的第 l 个普通系数至多
\[
 \exp(o(n\log n))\, C_1^l/l!
\]
其中 \(C_1\) 固定，且 \(l<k\) 时为零。在 1 处求和并恢复整数因子即证。

