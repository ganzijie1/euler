# 非零绕数的常值分式

记 \(X=e,\ Y=e\operatorname{Ein}(1),\ G=Y-\gamma X,\ \tau=2\pi i\)。由[绕数计算](gamma_ein_winding_zh.md)，绕数 \(k\in\mathbb Z\) 产生
\[
 \Phi_k(X)=e^z,\qquad \Phi_k(Y)=(\gamma+k\tau)e^z+G-k\tau e.
\]
将 \(\Phi_k\) 延伸至分式域。以下说明非零绕数即使有很多，也不能凭其常值判据认定零绕数的结果。

## 实系数

对任一非零 \(k\) 和任一实代数数域 \(K\)，若 \(R\in K(X,Y)\) 的像为常值，则 \(R\in K\)。事实上在 \(z=1\) 处用链式法则得到 \(R_X+(\gamma+k\tau)R_Y=0\)。两个偏导在 \((X,Y)\) 处都实，取虚部得 \(R_Y=0\)，继而 \(R_X=0\)。由坐标独立性即得结论。

## 所有代数系数

对 \(k\ne0\)，\(\gamma+k\tau\) 的虚部超越，故该数超越。在 \(\overline{\mathbb Q}[X,Y]\) 上没有非常数元素的像为常值，因为最高齐次项无法在这个斜率处消失。对整个分式域，按[直线束判据](gamma_ein_fixedfield_zh.md)，存在非常数元素的像为常值，等价于存在代数数 \(\alpha,\beta\) 使
\[
 G-k\tau e=\alpha(\gamma+k\tau)+\beta .
\]
若某个正 \(k\) 满足此式，由复共轭，\(-k\) 也满足。任意两个不同的绕数若都有例外，则斜率之差给出 \(\tau\in\overline{\mathbb Q}(X,Y)\)，因为每个斜率等于某个有理函数的两个偏导之比。

实际上至多一个正绕数有此例外。设两个不同正绕数 \(k,l\) 都有例外。记 \(\alpha_k,\beta_k\) 和 \(\alpha_l,\beta_l\) 为对应参数。在向量空间 \(\mathbb C/\overline{\mathbb Q}\) 中，四个向量
\[
 v_j=([\gamma]+j[\tau],[G]-j[\tau e]),\qquad j=k,-k,l,-l
\]
均为两坐标线性相关的向量对。两坐标的外积是关于 \(j\) 的二次多项式，三次不同取值为零即恒零。其最高次系数是 \(-[\tau]\wedge[\tau e]\)。采用 [OpenAI 预印本的 Schanuel 命题](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 时，\(1,\tau\) 有理线性无关且 \(e^\tau=1\)，故 \(e,\tau\) 代数独立。最高次系数不为零，矛盾。此最后的绕数个数上界使用了该预印本的命题。实系数结论和多项式结论不需要它。

## 有理候选

若 \(\gamma\) 代数，则在上述 Schanuel 命题下所有非零绕数的分式例外都不可能。若有一个，写 \(\alpha=u+iv,\ \beta=r+is\)，其中各实部和虚部代数。比较虚部得
\(-2\pi k e=v\gamma+2\pi k u+s\)，违反 \(e,\pi\) 代数独立性。此时零绕数仍有常值 \(Y-\gamma X\)。故即使证明所有非零绕数都没有额外常值，也不能由此推出 \(\gamma\) 超越。
