# 达到指数 8 的有理取值仍有大分母

对[正定矩阵对](gamma_positive_laguerre_zh.md)，取达到最佳主指数的多项式
\(T(x)=x^l j! L_j(x)\)，其中 \(l=\lfloor n^{3/4}\rfloor,\ j=n-1-l\)。把 \(T(x)^2=\sum b_k x^k\) 代入，记
\[
 A/B=\frac{\sum b_k p_k}{\sum b_k Q_k}
\]
为既约分数。则
\[
 \log(A/B-\gamma)=-(8+o(1))\sqrt n,\qquad
 \log B\ge (2-o(1))n .
\]
实误差来自正定矩阵对的上下界。以下证明分母下界。

## 大素数仅需一个系数

对 \(n<p\le2j+1\) 的素数，\(k\le2n-2\) 时
\[
 p_k=\frac{1}{(k+1)^2}+\sum_{i=0}^k\binom ki^2 i!(2H_{k-i}-H_i).
\]
故只有 \(k=p-1\) 贡献可能的二阶分母。若 \(p\nmid b_{p-1}\)，分子和的赋值恰为 \(-2\)，分母和是正整数，故 \(p^2\mid B\)。

## 系数的模素数递推

令 \(\mathcal D(f)=[x^{p-1}]f\) 作用在模 \(p\) 的 Laurent 多项式上。置 \(\theta=x\,d/dx,\ y=j!L_j\)，
\[
 M_s=\mathcal D(x^s y^2),\quad V_s=\mathcal D(x^s y\theta y),\quad W_s=\mathcal D(x^s(\theta y)^2).
\]
由 \(\mathcal D(\theta f)=-\mathcal D(f)\)，以及 Laguerre 方程 \(\theta^2y=x\theta y-jxy\)，得
\[
 2V_s=-(s+1)M_s,\quad
 2W_s=(s+1)^2M_s+(s+2+2j)M_{s+1},
 \qquad -(s+1)W_s=2W_{s+1}-2jV_{s+1}.
\]
因而
\[
 2(s+3+2j)M_{s+2}+A_s M_{s+1}+(s+1)^3M_s=0,
 \quad A_s=2(s+2)^2+(s+1)(s+2)+2j(2s+3).
\]
取 \(s=-1\) 得 \(M_1=-M_0/2\)。又令 \(m=(p-1)/2\)，则
\[
 M_0\equiv\frac{(j!)^2}{(p-1)!}
 \sum_i(-1)^i\binom ji\binom j{p-1-i}
 =\frac{(j!)^2}{(p-1)!}(-1)^m\binom jm\ne0\pmod p.
\]
这里用 \(\binom{p-1}i\equiv(-1)^i\)，且 \(m\le j<p\)。
## 共用一个小高度的非零分子

在有理数上定义 \(h_0=1,\ h_1=1/2\)，
\[
 2(s+3+2j)h_{s+2}=A_s h_{s+1}-(s+1)^3h_s.
\]
则 \(h_{s+1}/h_s\ge(s+1)/2\)。初始等号成立，代入递推后只需
\[
 A_s-2(s+1)^2-(s+2)(s+3+2j)=2(s+1)(j+1)>0.
\]
因此 \(h_{2l}>0\)。把前 \(2l\) 次的递推分母相乘，所得整数及用它清分母后的 \(h_{2l}\) 的对数绝对值都是 \(O(l\log n)=o(n)\)，因为每次只乘多项式大小的整数。

除去整除上述整数的素数，模 \(p\) 下 \(b_{p-1}=M_{2l}=h_{2l}M_0\ne0\)。除去的素数的对数和为 \(o(n)\)。由素数定理
\[
 \log B\ge2\sum_{n<p\le2j+1}\log p-o(n)=2n-o(n).
\]
[系数核验](verify_gamma_positive_primes.py)验证了 463 个下标与素数配对。
## 低次数因子的统一版本

更一般地，取任意非零整数多项式 \(U\)，次数至多 \(l=o(n/\log n)\)，对数高度 \(o(n)\)，\(j=n-1-l\)。将 \(T=U j!L_j\) 代入同一取值公式，仍有 \(\log B\ge(2-o(1))n\)。因广义特征值下界对任意非零向量成立，\(B(A/B-\gamma)\) 因而一致趋于无穷。

为证之，只需说明 \(\sum_s [x^s]U(x)^2(-1)^s h_s\) 为非零有理数，其分子分母对数均为 \(o(n)\)。后者由共用分母估计得到。前者可由下列正积分推出。令
\[
 f(x)=L_j(-x),\qquad g(x)=f(x)\int_x^\infty\frac{e^{-t}}{t f(t)^2}\,dt .
\]
则 \(h_s=\int_0^\infty x^s fg\,dx/\int_0^\infty fg\,dx\)。两函数在正轴为正，满足 \(\theta^2 y=-x\theta y+jxy\)。在零点 \(f=1+O(x),g=O(1+|\log x|),\theta g=O(1)\)，无穷远 \(g,\theta g\) 指数衰减。用积分代替前面的系数提取，三项分别换成 \(fg,\ (f\theta g+g\theta f)/2,\ \theta f\theta g\)。分部积分给出对 \(s\ge0\) 的同一递推，仅 \(A_s\) 项的符号反转。为得到初值，只在第三条等式中取 \(s=-1\)，边界项因 \(\theta f\theta g\to0\) 而消失，得 \(W_0=j V_0\)。再用 \(s=0\) 处的前两条等式得 \(\int xfg=\int fg/2\)。这证明积分公式。因此所求有理数等于严格正的 \(U(-x)^2\) 加权平均。

