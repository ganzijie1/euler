# 同号指数精度所需的超指数权重

设 \(B\ne0\)，沿用[截断积分](gamma_ein_shift_cut_zh.md)的整数条件，\(E\le e^{-\lambda m}\)，固定 \(\lambda>0\)。则
\[
 \min\{N,\log(2+\sum |u_x|)\}\ge m^{5/4-o(1)}.
\]
这里不限制 N 的增长。证明不依赖对数相消，后者用于把同号积分识别为逼近误差。

## 局部小量

反设沿某子列上述最小值不超过 \(m^{1+\alpha}\)，其中 \(0<\alpha<1/4\)。取 \(a=e^{-1}\)，在固定区间 \(I=[a/2,3a/2]\) 上将 P 截断到 \(\lceil 10m^{1+\alpha}\rceil\) 次为 Q。若有遗漏，系数绝对值之和至多 \(\exp(m^{1+\alpha})\)，故截断误差小于 \(e^{-2\lambda m}\)。

在 I 左半段，Q 的绝对积分为 \(O(e^{-\lambda m})\)，半高区间估计给出一致上界 \(e^{-\lambda m+O(\log m)}\)。用 Chebyshev 外推到 \([a,a+m^{-3}]\)，损失至多 \(\exp(O(m^{1+\alpha-3/2}))\)。于是 F 在对应的 t 区间也有同样量级的一致上界，方法为先用 E 控制绝对积分再用半高区间估计。外推 F 至 \([0,1]\)，得到 \(\|F\|_\infty\le\exp(O(m\log m))\)。故 I 上 Q 的绝对积分及最大模均至多 \(\exp(O(m\log m))\)。

写 \(d=\lceil10m^{1+\alpha}\rceil\)。在 \(|z-a|\le m^{-\alpha}\) 上仍有 \(|Q(z)|\le\exp(O(m\log m))\)。事实上在 I 的 Chebyshev 展开中每个系数至多为最大模的两倍，且 \(\arccos(2(z-a)/a)\) 的虚部为 \(O(m^{-\alpha})\)，故各基函数至多 \(\exp(O(dm^{-\alpha}))\)。

取任意 \(\alpha<\beta<1/4\)。以 a 为中心的 Taylor 展开在半径 \(m^{-(\alpha+\beta)/2}\) 上截到 \(C m\) 次，取 C 足够大，由 Cauchy 估计所得误差小于 \(e^{-2\lambda m}\)。这个 Taylor 多项式在该半径的左半实区间一致小于 \(e^{-\lambda m+O(\log m)}\)。再外推到右侧长度 \(m^{-\beta}\)，损失仅
\(\exp(O(Cm\,m^{-(\beta-\alpha)/4}))=\exp(o(m))\)。
用 E 及半高区间估计再转回 F，得到
\[
 \|F\|_{[\exp(-m^{-\beta}),1]}\le e^{-\lambda m+o(m)}.
\]
这里所用 t 区间确实对应于右侧长度不超过 \(m^{-\beta}\) 的 X 区间。

## 稀疏插值

令 \(s=\#\{j:c_j\ne0\}\)，计入常数项。若 \(s=1\) 已矛盾。记 \(h=m^{-\beta}\)，在 \(t=\exp(-rh/s),\ 0\le r<s\) 取值，得到节点 \(z_j=\exp(-jh/s)\) 的 Vandermonde 系统。用 \(\prod_{i\ne j}(Z-z_i)/(z_j-z_i)\) 提取单个系数，分子绝对系数和至多 \(2^{s-1}\)，分母各因子至少 \((h/s)e^{-mh/s}|i-j|\)。故
\[
 \log\max_j|c_j|\le-\lambda m+o(m)+\beta s\log m+O(s).
\]
这里使用了距离乘积至少为两个半阶阶乘的乘积，且 \(mh=o(m)\)。整数性迫使 \(s\gg m/\log m\)。

## 素数整除与矛盾

取最小的 \(j\ge\lceil\sqrt m\rceil\) 使得 \(c_j\ne0\)。于是 \(D=m-j+1\ge s-O(\sqrt m)\)。固定足够小的 \(\delta>0\)，在 \(m^{1/2+\delta}<p<m^{1-\delta}\) 上应用[局部联立](gamma_ein_shift_height_zh.md)。除了该文中的余数例外，还需排除 \(p-1\mid j-i\) 对某个 \(1\le i<\lceil\sqrt m\rceil\) 成立的素数。其余素数处，j 在所属的模 \(p-1\) 正次非零支撑中最小，足以使用局部论证。

每个 \(j-i\) 的因子数为 \(m^{o(1)}\) 量级的上界。确实，固定任意 \(\epsilon>0\)，对充分大的素数有 \(a+1\le p^{a\epsilon}\)，其余有限个素数至多引入固定常数。新排除的素数数目因此至多 \(m^{1/2+o(1)}\)，各自贡献至多 \(O(m^{1/2-\delta}\log m)\)，总损失为 \(o(m)\)。余数例外估计仍成立，因为 \(j\ge\sqrt m\)。由此
\[
 \log|c_j|\ge(1/4-\delta+o(1))D\log m-o(m).
\]
选 \(\delta<1/4-\beta\)，与稀疏插值矛盾。结论得证。

此界说明同号指数精度代价高。它并不排除有抵消的线性形式，也不保证大权重能构造出所需的非零小误差。
