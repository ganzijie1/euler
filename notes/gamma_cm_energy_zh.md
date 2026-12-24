# 倍增周期函数的三个代数独立积分

令 \(a=\log4,\ \Lambda=a\mathbb Z+2\pi i\mathbb Z\)，设
\[
 D(x)=\sum_{j\in\mathbb Z}\exp(x+aj-e^{x+aj}),\qquad
 J_r=\int_0^a (D^{(r)}(x))^2\,dx .
\]
则 \(J_0,J_1,J_2\) 在 \(\mathbb Q\) 上代数独立。这里使用 [Nesterenko 的模函数代数独立定理](https://www.mathnet.ru/links/14cb2e3131de83d7fbb9a1cd521d43f3/sm158_eng.pdf#page=1)，不需要假定 \(\gamma\) 的算术性质。三个积分都是前一篇[相位计算](gamma_cm_phase_zh.md)中函数的导数积分。具体地，
\[
 F(x)=x/a+1/2+\gamma/a+\Phi(x/a),\qquad F'(x)=D(x).
\]
对 \(D\) 作 Fourier 展开，换元 \(t=e^x\) 得第 \(k\) 项系数为 \(\Gamma(1-2\pi ik/a)/a\)，即得该式。

## 自相关的椭圆函数

对实 \(z\)，展开周期和并把积分展开到整条实轴，得到
\[
 K(z)=\int_0^a D(x)D(x+z)\,dx=
 \sum_{j\in\mathbb Z}\frac{e^{z+aj}}{(1+e^{z+aj})^2}.
\]
积分步骤使用 \(\int_0^\infty t e^{-(1+b)t}\,dt=(1+b)^{-2}\)。所有实变量微分都由一致可和的指数尾界控制。右侧在复平面给出亚纯延拓，周期为 \(a,2\pi i\)。在 \(z=-\pi i\) 附近写 \(w=z+\pi i\)，主项为 \(-w^{-2}\)，常数项为
\[
 C=\frac1{12}-2\sum_{j\ge1}\frac{q^j}{(1-q^j)^2}
 =\frac{E_2(q)}{12},\qquad q=e^{-a}=1/4.
\]
此处 \(E_j(q)\) 用 Fourier 变量记归一化 Eisenstein 级数。因此由消去全部极点后双周期全纯函数为常数，
\[
 K(z)=C-\wp(z+\pi i,\Lambda).
\]

## 从三个积分恢复三个模值

令 \(e=\wp(\pi i,\Lambda)\)，有 \(\wp'(\pi i)=0\)。由周期分部积分及 [Weierstrass 微分方程](https://dlmf.nist.gov/23.3)，
\[
 J_0=C-e,\qquad J_1=\wp''(\pi i),\qquad J_2=-12eJ_1 .
\]
因 \(D\) 的第一 Fourier 系数非零，\(J_1>0\)。故可恢复
\[
 e=-J_2/(12J_1),\quad C=J_0+e,\quad
 g_2=12e^2-2J_1,\quad g_3=4e^3-g_2e.
\]
格子基取 \(2\pi i,-a\)，比值为 \(ia/(2\pi)\)。由格和的 Fourier 展开，\(g_2=E_4(q)/12,\ g_3=-E_6(q)/216\)。所以 \(\mathbb Q(J_0,J_1,J_2)\) 包含 \(E_2(1/4),E_4(1/4),E_6(1/4)\)。Nesterenko 定理给出四元组 \(q,E_2,E_4,E_6\) 的超越次数至少为 3。因 \(q=1/4\) 代数，结论成立。

## 与无理性目标的关系

\(a^{-1}\int_0^a(F(x)-x/a-1/2)\,dx=\gamma/a\)。三个积分及自相关只依赖 \(F'\)，所以对任意常数平移 \(F\mapsto F+c\) 均不变。上述代数独立性没有确定这个平均值。要进一步利用这些周期，需要同时使用确定原函数常数的条件。

