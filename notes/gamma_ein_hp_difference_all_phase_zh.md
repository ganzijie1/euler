# 二次单项式消除振荡区的素因子限制

引用 [OpenAI 曲线周期整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 以及 [Schanuel 预印本中关于代数数对数的推论](https://mathcommunity.github.io/oai-math-revised/papers/Schanuels-conjecture-December-11-2026/paper.pdf#page=2)。以下结论以所引定理成立为前提。

## 带一个反幂修正的逼近

设 \(a,b,d\) 为实曲线周期域元素，\(a\) 超越。对任意 \(\epsilon>0\)，所有充分大的正整数 \(n\) 及所有整数 \(m\) 满足
\[
 |m-an-b-d/n|>n^{-1-\epsilon}.
\]
反设有无穷多组违反此式，记 \(R=m-an-b\)。对整数列向量
\[
 (1,n,m,n^2,nm,m^2)^t
\]
在无穷处取六个线性型，其取值是
\[
 1,\quad n,\quad n^2,\quad R,\quad nR-d,\quad R^2 .
\]
这些型线性独立，因为 \((n,m)\mapsto(n,R)\) 是可逆仿射变换，在总次数至多二的多项式空间上给出可逆线性变换，而减去常数 \(d\) 只是列举基时的一次初等变换。绝对值之积为 \(O(n^{-\epsilon})\)，高度为 \(\asymp n^2\)。取空的有限位集合，用子空间定理，得到非零二元有理多项式 \(P\) 在无穷多个这样的点上消失。设其最高齐次部分为 \(P_h\)，除以 \(n^h\) 并取极限给出 \(P_h(1,a)=0\)，与超越性矛盾。

## 振荡区的应用

固定实代数数 \(c>1/4\) 以及实代数数 \(u,v\)，沿 \(k=cn^2+un+v\) 为整数的下标取值。沿用[驻相展开](gamma_ein_hp_difference_phase_zh.md)的 \(\alpha,\beta,\tau,\theta\)。斜率 \(\alpha/\pi\) 超越。若 \(\theta/\pi\) 有理，由非零代数数 \(\tau\) 和 \(\pi\) 的超越性即得。否则 \(i\theta,i\pi\) 是有理线性无关的代数数对数，故代数独立，\(\tau=\theta+\alpha\) 排除了 \(\alpha/\pi\) 为代数数的可能。

把前文驻相公式再展开一阶，取 \(c'=k/n^2\)，则有
\[
 C_k=M(n,c')\operatorname{Re}\left[
 e^{i(n\alpha(c')+\beta(c'))}
 (1+L(c')/n+O(n^{-2}))\right],
\]
其中 \(M(n,c')\) 是前文余弦外的正因子，\(L(c')\) 为代数函数在该参数的取值。后一性质可由积分直接验证。在 \(x=\exp(-(a+b)/n)\) 下，对圆积分指数及边界 Jacobian 展开，去掉共同指数后，一阶修正为关于 \(a,b\) 的多项式，系数为 \(e^{it},r=\sqrt{c'}\) 的有理函数，允许系数 \(i\)。积分 \(a,b\) 后只引入 \((1/2+ir\sin t)^{-1}\) 的幂及整数。主振幅求导后除以主振幅也只引入这些有理函数。驻相的一阶相对修正由振幅的前两阶导数、相位的二至四阶导数及非零二阶导数的逆作有理运算得到。两驻点互为共轭，且 \(e^{i\theta'}\) 为参数的代数函数。余项一致性由在固定驻点邻域多展开两阶、其余部分分部积分得到。

把 \(1+L/n\) 写成振幅乘相位，得到余弦角度
\[
 n\alpha(c)+\beta(c)+u\alpha'(c)+
 \frac{v\alpha'(c)+u^2\alpha''(c)/2+u\beta'(c)+\operatorname{Im}L(c)}n
 +O(n^{-2}).
\]
导数均为代数数。因此除以 \(\pi\) 再减去 \(1/2\) 后，恰可应用上一节。对任意 \(0<\epsilon<1\)，余弦的绝对值最终至少为常数倍的 \(n^{-1-\epsilon}\)，压住二阶余项。故对所有上述下标都有
\[
 \log|B_{n,k}-\gamma|
 =\log(k!)-n\log n-\frac n2\log c+O(\log n).
\]
特别地，当 \(c\) 为有理数、\(k=\lfloor cn^2\rfloor\) 时，舍入误差只取有限多个有理值，全部充分大的 \(n\) 均适用。任意代数无理 \(c\) 下的取整误差并不自动满足这项有限性。

## 第七个坐标处理舍入误差

结论也适用于固定实代数数 \(c>1/4,u\)，以及任意整数 \(k\) 满足 \(h=k-cn^2-un=O(1)\)。在前文角度中将 \(v\) 换为 \(h\)，余项对有界的 \(h\) 一致。写除以 \(\pi\) 并减去 \(1/2\) 后的前三项为
\[
 an+b+(d+fh)/n.
\]
这里 \(a=\alpha(c)/\pi\) 超越，\(a,b,d,f\) 均在曲线周期域中。对前文六个坐标再添加 \(k\)，取独立线性型
\[
 1,\ n,\ n^2,\ h,\ R,\ nR-d-fh,\ R^2,\qquad R=m-an-b.
\]
若 \(|R-(d+fh)/n|\le n^{-1-\epsilon}\) 在无穷多点上成立，仍有乘积 \(O(n^{-\epsilon})\)，故无穷多点上有同一非零有理关系
\[
 P(n,m)+qk=0,\quad\deg P\le2 .
\]
若 \(c\) 无理，除以 \(n^2\) 取极限得 \(P_2(1,a)+qc=0\)，由 \(a\) 超越及 \(c\) 代数无理，迫使 \(q=0,P_2=0\)。低次关系同样不可能。

若 \(c\) 有理且 \(u\) 代数无理，二次项只能是 \(-qcn^2\)。消去后二次关系降为一次，除以 \(n\) 给出 \(P_1(1,a)+qu=0\)，同样矛盾。若两者都为有理数，则有界的 \(h\) 只有有限种取值，直接用六维论证。特别地对所有实代数数 \(c>1/4\)，取整 \(k=\lfloor cn^2\rfloor\) 都满足本节的振荡下界。

## 驻相修正的复算

写 \(w=e^{-i\theta}\)，\(H\) 为前文的主振幅，则一阶相对修正为
\[
 L=\frac{3ir\sin\theta}{2\zeta^2}+\frac{w^2-2}{\zeta}-\frac{w^3}{3r}
 +i\left(-\frac{H''}{2\tau H}+\frac{H'}{2\tau^2H}
 -\frac1{8\tau}-\frac5{24\tau^3}\right),
\]
其中 \(r=\sqrt c\)，导数在 \(\theta\) 取值。前三项来自边界积分，括号中是相位的二至四阶导数所给的修正。[高精度复算](verify_gamma_ein_hp_phase.py)取 \(n=16,32,64\) 及 \(c=1/2,1\)。程序初版分母的 \((n+i+1)^2\) 误写成 \((n+i+2)^2\)，现已改正。六组的归一化残差乘 \(n^2\) 后绝对值均小于 3.1。
