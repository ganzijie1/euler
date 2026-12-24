# 用三个方向消去二阶展开中的圆周率

令 \(b\in\{1,i,-i\}\)，取主值对数，写
\[
 \Phi(z,t)=\frac1{\Gamma(1+z)}
 \int_0^\infty\frac{t}{t+u}e^{-u}u^z\,du
 =t e^t t^z\Gamma(-z,t).
\]
对正实 t 第二式可用 \(1/(t+u)\) 的 Laplace 积分直接得到，再解析延拓。写 \(\Phi_h(t)=[z^h]\Phi(z,t)\)，则它在无穷远的形式展开为[参数导数](gamma_cm_dickmanpairmixedjets_zh.md)中的阶乘级数。令
\(E_h(t)=\sum_{j\ge1}(-1)^{j+1}t^j/(j^h j!)\)。在割平面上有
\[
 \frac{\Phi_0(t)}{te^t}=E_1(t)-\gamma-\log t,\qquad
 \frac{\Phi_1(t)}{te^t}=E_2(t)-\frac{(\gamma+\log t)^2+\zeta(2)}2.
\]
本篇 \(E_1\) 指整函数 Ein。两式由
\(t^z\Gamma(-z)-\sum_{j\ge0}(-t)^j/(j!(j-z))\)
在 z 为零处展开得到。

三方向的对数和为零，对数平方和为 \(-\pi^2/2=-3\zeta(2)\)。因此
\[
 G_0=\sum_b\frac{\Phi_0(b)}{be^b}=\sum_b E_1(b)-3\gamma,\qquad
 G_1=\sum_b\frac{\Phi_1(b)}{be^b}=\sum_b E_2(b)-\tfrac32\gamma^2.
\]
左边均可用不含 \(\gamma\) 的积分定义，例如
\(\Phi_1(t)/(te^t)=-\int_1^\infty e^{-tu}\log u\,du/u\)，虚轴方向取条件收敛积分，由分部积分得 Abel 极限。

## 同时控制两个参数的下界

取 \(D=N!,\ T_{b,h}=\sum_{j<N}[z^h](1+z)_j(-b)^{-j}\)。若 \(\gamma\) 有理，则对固定 \(\sigma\ge3/5\)，非零整数行 \((u_0,u_1,p_1,\Re p_i,\Im p_i,w)\)（这里 \(p_1\) 表示 b 为 1），令 \(p_{-i}=\overline{p_i}\)。若高度至多 \(D^\sigma\)，且满足
\[
 p_b+u_0 T_{b,0}+u_1 T_{b,1}\equiv0\bmod D\quad(b=1,i,-i),
\]
则
\[
 \left|w+u_0G_0+u_1G_1+\sum_b e^{-b}p_b/b\right|
 \ge D^{3-5\sigma-o(1)}.
\]
同余在高斯整数中理解。改用 \(G_0=\sum E_1(b)-3a,\ G_1=\sum E_2(b)-3a^2/2\) 时对固定有理数 a 无条件成立。

令 \(B_0(x)=\sum_b E_1(bx)-3a,\ B_1(x)=\sum_b E_2(bx)-3a^2/2\)，则
\(\theta B_0=3-\sum e^{-bx},\ \theta B_1=B_0+3a\)。取
\[
 L=x(t+q_0 B_0+q_1 B_1)+\sum_b e^{-bx}p_b/b .
\]
写 \(\widehat F_{b,h}\) 为 \(\Phi_h(bx)\) 在无穷远的形式展开。行提升为
\[
 \begin{split}
 q_0'&=(\theta+1)q_0+q_1,\qquad q_1'=(\theta+1)q_1,\\
 p_b'&=\theta p_b-bx(p_b+q_0),\\
 t'&=(\theta+1)t+3q_0+3a q_1 .
 \end{split}
\]
此处撇号表示提升后的坐标。实输出变为 \(\theta L\)，形式余项 \(p_b+q_0\widehat F_{b,0}+q_1\widehat F_{b,1}\) 被 \(\theta-bx\) 作用。

取 \(J=\lceil\tau N\rceil,\ \tau>\sigma,\ K=6J-3N-\lceil N/\sqrt{\log N}\rceil\)。按[多组构造](gamma_cm_dickmanpairmixedmanycond_zh.md)要求以上三个形式余项次数不超过 \(J-N\)，\(L=O(x^K)\)。用共轭的实虚部分作未知数。[调和系数](gamma_cm_dickmanpairmixedjets_zh.md)只损失最小公倍数的固定次幂。经抽屉原理有小整数解。

当 \(q_1\ne0\)，与六列提升对应的标量函数为
\[
 xq_1,\quad x(q_0+q_1\log x),\quad
 x(t+3q_0\log x+q_1(3a\log x+\tfrac32\log^2 x)),
\]
以及
\[
 e^{-bx}(p_b+q_0\Phi_0(bx)+q_1\Phi_1(bx)),\qquad b=1,i,-i .
\]
三条对数函数按对数次数独立。沿 \(\arg x=\pi/8\) 三个指数有不同的非零实增长率。括号的渐近展开必有非零首项，因为不存在非零有理函数组合使 \(1,\widehat F_{b,0},\widehat F_{b,1}\) 线性相关。将多项式系数乘入，负次项除以 \((-b)^{-l}l!\) 得 \(A(l)+H_l B(l)\)，其中 A,B 为多项式。若恒为零，调和数的对数增长迫使 B 为零，按各阶上升阶乘的次数依次得所有系数为零。沿所取射线的渐近展开可从积分作有限几何展开得到，分母 \(bx+u\) 在该射线上有 \(\gg |x|+u\) 的下界。

若 \(q_1=0,\ q_0\ne0\)，用余下五列非零行列式得 \(K-1\le5J-3N+O(1)\)，矛盾。若二者都零，用前篇的指数多项式论证排除。故六列独立。行列式次数至多 \(6J-3N+O(1)\)，零点消失至少 \(K-1\) 阶。按前篇取值，清分母后有六个满足同余的独立整数行，高度 \(D^{\tau+o(1)}\)，实误差 \(D^{3-5\tau+o(1)}\)。取非零行列式，三列分别提出 D，得所述下界。
