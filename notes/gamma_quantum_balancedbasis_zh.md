# 三列格基的实数尺度

沿用[精确格基](gamma_quantum_exactbasis_zh.md)。令
\[
 B=\binom{J+h}h,\quad A=J!B,\quad s=J^2/(J+h),\quad
 X=Ae^{2\sqrt s},\quad Y=Ae^{-2\sqrt s},\quad Z=M/A^2 .
\]
故 \(XYZ=M\)。设 \(G=\int_1^\infty e^{-t}dt/t\)。把整格点 \((u,v,w)\) 变到实坐标
\[
 U=u/X,\quad V=(v-eG u)/Y,\quad
 W=(w+(C-\gamma)u+e^{-1}(v-eG u))/Z .
\]
新的格余体积为 1。三行基向量在这些坐标中一致满足
\[
 |U_i|+|V_i|\ll J^{i/2-1/4},\qquad |W_i|\ll J^{i-2},
 \quad i=0,1,2 .
\]

## 第一列

在 \(q(x)\) 中，\(x^j\) 系数除以 B 不超过 \(s^j/(j!)^2\)，因为 \((J-l)^2/(J+h-l)\le s\) 对 \(0\le l<J\) 成立。
用 \(\sum s^j/(j!)^2=\pi^{-1}\int_0^\pi e^{2\sqrt s\cos t}dt\ll e^{2\sqrt s}s^{-1/4}\)，又在求和中乘 \(j^2\) 后总和恰多出因子 s。中间一次由 Cauchy 不等式，得到所述估计。

## 第二列的消去

令 \(F(x)=xe^x E_1(x)\)，其中 \(E_1(x)=\int_x^\infty e^{-t}dt/t\)。由多项式除法有
\[
 p(x)-F(x)q(x)=-x\int_0^\infty\frac{e^{-t}q(-t)}{x+t}dt.
\]
用[生成多项式](gamma_quantum_exactbasis_zh.md)得到 \(q(-t)=\sum_{a=0}^h\binom Ja\binom ha L_{J-a}(t)\)，其中 \(L_l\) 为 Laguerre 多项式。对分母作 Laplace 积分，由逐项积分得
\[
 p(x)-F(x)q(x)=-Bx\int_0^\infty e^{-xu}
 \mathbb E\left[(u/(1+u))^{J-a}\right]\frac{du}{1+u}.
\]
这里 a 取权重 \(\binom Ja\binom ha/B\)，即从 \(J+h\) 个元素中无放回抽 J 个时选中的 h 类元素个数。故对 \(0\le z\le1\)
\[
 \mathbb E z^{J-a}\le (1-J(1-z)/(J+h))^J\le e^{-s(1-z)} .
\]
第一个不等式可把 \(z^{J-a}=(z+1-z)^a z^{J-a}\) 展开，使用 \(\mathbb E\binom al=\binom Jl(h)_{\underline l}/(J+h)_{\underline l}\le\binom Jl(h/(J+h))^l\)。

因 \(\theta F=x(F-1)+F\)，第 i 行的消去式是 \((\theta-x)^i(p-Fq)\) 在 1 的值。其模长至多为常数乘
\[
 B\int_0^\infty e^{-u-s/(1+u)}(1+u)^{i-1}du
 \ll B e^{-2\sqrt s}s^{i/2-1/4}.
\]
末步令 \(1+u=\sqrt s\,e^y\)，用 \(\cosh y\ge1+y^2/2\) 后积分。

## 第三列

因 \(\operatorname{Ein}(1)=\gamma+G\)，第三坐标为 \(J!(\theta^i L)(1)/Z\)，这里 L 是[零点余项](gamma_quantum_explicit_zh.md)。以 \(k=J+h+2\) 记其起始次数。由 R 的乘积公式，
\[
 |[x^k]L|=\frac{J!h!}{((k-1)!)^2},\qquad
 \left|\frac{[x^{k+m}]L}{[x^k]L}\right|
 =\frac1{m!}\prod_{l=1}^m\left(\frac{h+l}{k-1+l}\right)^2\le\frac1{m!}.
\]
乘以 \(J!/Z\) 后首项为 \(1/(k-1)^2\)，得到第三列估计。

## 最短向量

归一化后的格在最大范数下的最短非零长度为 \(\asymp J^{-1/4}\)，由第零行达到。第二短的独立向量长度至少为固定正数。事实上把三行记为 \(r_i\)，由行列式绝对值为 1 及上述列界，
\[
 |\det((U_i,V_i)_{i=0,1})|\asymp1,\qquad |W_2|\asymp1
\]
对充分大的 J 成立，因为含 \(W_0,W_1\) 的两项分别为 \(O(J^{-1})\) 与 \(O(J^{-1/2})\)。所以 \(r_0\) 的前两列最大范数至少为常数乘 \(J^{-1/4}\)。

若格向量 \(r=\sum a_i r_i\) 的最大范数小于充分小的绝对常数，则 \(|a_2|=|\det(r_0,r_1,r)|<1\)，故 \(a_2=0\)。再对前两列取二阶行列式即得 \(|a_1|\ll J^{-1/4}\|r\|_\infty<1\)。因此 r 是第零行的整数倍。

## 对有理假设的限制

设 \(\gamma=a/b\)，b 为正整数，令 \(D=b\operatorname{lcm}(1,\ldots,J)\)。对满足 \(v\equiv Tu\bmod M\) 的任意非零整数向量 \((u,v,w)\)，有
\[
 \max\left\{\frac{|u|}X,\frac{|v-eG u|}Y,
 \frac{|w+e^{-1}v-G u|}Z\right\}
 \gg \frac{J^{-1/4}}D.
\]
因为 \((Du,Dv,Dw-D(C-\gamma)u)\) 属于原格。当 \(u(C-\gamma)\) 已为整数时可去掉 D。这里格基自身的损失只有多项式，转为不含调和位移的整数向量时一般仍有公分母损失。
