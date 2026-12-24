# 具有相同无穷远指数因子的有理拉回

[非正则实现问题](https://hexagonmath.org/pdf/2612.01765v2#page=30) 提醒我们保留零点与无穷远的比较。这里把[同步标记](euler-mascheroni-exponential-period.md#two-synchronized-marked-pairs)直接放到同一自变量上，同时保留各自在零点的标准归一化。

对 \(s>1\) 有理和整数 \(k\ge2\)，取
\[
 \phi_s(x)=x+\frac{(s-1)x}{(1+x)^k},\qquad
 \delta_s=\phi_s-x.
\]
正半轴上 \(\phi_s>0\)，且 \(\phi_s'(0)=s\)。用
\(\operatorname{Ein}(w)=\int_0^w(1-e^{-t})dt/t\)，设
\[
 c=(1,0)^t,\quad
 v_s=(\operatorname{Ein}(\phi_s)-\log(\phi_s/(sx)),e^{-\phi_s})^t-(\log x)c.
\]
括号里的向量在零点有有理 Taylor 系数且取值 \((0,1)^t\)。水平系统为
\(Y_1'=-(\phi_s'/\phi_s)Y_2,\ Y_2'=-\phi_s'Y_2\)。
由[指数积分恒等式](https://dlmf.nist.gov/6.2.E4)，正实轴上衰减列正是
\[
 d_s=v_s-(\gamma+\log s)c=(E_1(\phi_s),e^{-\phi_s})^t .
\]

## 在无穷远解析同步

对原系统 \(s=1\)，精确变换
\[
 G_s(x)=\begin{pmatrix}
 1&-\int_0^{\delta_s}e^{-u}\,\frac{du}{x+u}\\
 0&e^{-\delta_s}
 \end{pmatrix}
\]
满足 \(G_sc=c,\ G_sd_1=d_s\)。因 \(\delta_s=O(x^{1-k})\)，在无穷远展开积分的分母和指数得到收敛的有理系数幂级数，且 \(G_s-I=O(x^{1-k})\)。因而可以让任意有限阶的局部展开都一致，同时让所有列共享同一个指数因子 \(e^{-x}\)。在零点沿正实轴则有
\[
 G_s(0)=\begin{pmatrix}1&-\log s\\0&1\end{pmatrix},
\]
这是在积分里令 \(u=xt\) 后得到的。此比较只测出斜率之差。\(G_s\) 在全局不可能是代数函数矩阵，因为右下角在 \(-1\) 有本性奇点。

## 全局平移仍不提供所缺的有理性信息

取有限多个不同的 s。每个 \(\phi_s\) 在 \((1+x)^k=1-s\) 的任一根处有简单零点，其他列在那里正则。绕该点一圈只使这一列 \(v_s\) 减去 \(2\pi i c\)。因此各块独立的平移方向都出现在整体单值群的 Zariski 闭包中。与共同的指数缩放一起生成的群与全部斜率无关。

对 \(s=r,r^2\) 而言，两个衰减方向的斜率满足 \(2z_r-z_{r^2}=\gamma\)。要由同步环面推出无理性，需要在不加入这些额外平移的情况下，证明至少对 \(r=2,3\) 之一，标记环面的最小有理代数子群含有对角平移。局部解析等价和整体单值群计算均未证明此包含。
## 消去全部额外绕数

现在取 \(h=1+(r-1)/(1+x)^k,\ \psi_j=xh^j\) 对 \(j=0,1,2\)。仍有 \(\psi_j'(0)=r^j\)，且在无穷远的同步证明照用。对任意闭路，\(\psi_j\) 绕零的次数为 \(w_x+jw_h\)，其中 w 表示相应函数沿路的绕数。因此组合 \(2E_1(\psi_1)-E_1(\psi_2)\) 的增量总是 \(-2\pi i w_x\)，精确消去了所有附加绕数。实际恒等式为
\[
 2E_1(xh)-E_1(xh^2)=E_1(x)+D(x),\qquad
 D=2\operatorname{Ein}(xh)-\operatorname{Ein}(xh^2)-\operatorname{Ein}(x).
\]
D 在除 \(-1\) 外的整个有限平面单值全纯，且 \(D(0)=0\)。正实轴上令 \(b=\log h\)。因
\(\partial_v^2\operatorname{Ein}(xe^v)=xe^v\exp(-xe^v)\)，有
\[
 D(x)=-\int_0^b\int_0^b xe^{v+w}\exp(-xe^{v+w})\,dv\,dw<0.
\]
特别地 \(D(x)\sim -(r-1)^2 x^{1-2k}e^{-x}\) 在正无穷远成立。它在 \(-1\) 确有本性奇点，沿 \(x\downarrow-1\) 从右趋近时，负实参数 \(xh^2\) 的绝对值比 \(xh\) 大一个趋于无穷的倍数，由实积分可见 \(-\operatorname{Ein}(xh^2)\) 以快于任何幂的速度支配其余项。

这给出了精确的限制。去掉全部额外绕数后，在零点的有限部分与 \(E_1(x)\) 完全一致，都是 \(-\gamma\)。附加的单值函数在两端都趋零。这一步没有给出有限部分的算术性质。
## 上半平面的代数点

设 \(A\) 为所有虚部为正的代数数，用主值平方根。令
\[
 B=\overline{\mathbb Q}\big(e^\alpha,\operatorname{Ein}(t):
   \alpha\in\overline{\mathbb Q},\ t\in\overline{\mathbb Q}\cap\mathbb R\big).
\]
则
\[
 T(a)=2E_1(\sqrt a)-E_1(a),\qquad a\in A,
\]
在 \(B(\gamma)\) 上代数独立。这里使用[代数点的取值独立性](gamma_ein_value_orbit_zh.md)，无须假设欧拉常数有理。

事实上主值对数精确相消，所以
\(T(a)=2\operatorname{Ein}(\sqrt a)-\operatorname{Ein}(a)-\gamma\)。
先取任意有限组 a，再加入所有共轭点。将端点按辐角绝对值排序，每个平方根都在更小的辐角上。故这 \(2m\) 个线性式 \(T+\gamma\) 在相应的 Ein 变量上满行秩。上、下半平面不相交。由取值独立性，它们在 B 上代数独立。若上半平面的 m 个 T 在 \(B(\gamma)\) 上有关系，因 B 对共轭封闭，共轭的 m 个也有关系。合起来并加上 \(\gamma\) 至多贡献 \(2m-1\) 个超越次数，矛盾。

在正实代数点上，同样的线性式 \(T(a)+\gamma\) 在
\(B_0=\overline{\mathbb Q}(e^\alpha:\alpha\in\overline{\mathbb Q})\)
上代数独立。可改按 \(|\log a|\) 排序，\(a=1\) 的行系数为 1。于是如果正实点的 T 在 \(B_0\) 上有任何非平凡代数关系，就推出 \(\gamma\) 在 \(B_0\) 上超越。由于实点的 T 本身已在 \(B(\gamma)\) 里，上述上半平面结论表明，任一包含两类点的多项式关系按非实点的变量整理后，各系数都必须在实点单独消失。尚未构造出这样的实点关系。
还可以把负实代数点全体加入 A，规定 \(E_1(-b)\) 取上侧极限，\(\sqrt{-b}=i\sqrt b\)。证明中改按最小正辐角选变量。任何非零线性组合中，取系数非零且辐角最小的 a，则 \(\operatorname{Ein}(\sqrt a)\) 属于严格上半平面，且不可能由别行抵消。负实端点的 Ein 项本身在 B 中。下半平面取共轭后的下侧极限，同一证明成立。故独立性仍成立。




