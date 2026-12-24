# 两个指数变量与反射公式

对 \(t>1,\ z=1-1/t\) 定义
\[
 J(t)=-z\int_0^\infty\int_0^\infty
 e^{-x-y}\log x\log(1+ty/x)\,dx\,dy .
\]
则
\[
 J(t)=\gamma\log t+\operatorname{Li}_2(z).
\]
令 \(s=x+y,\ u=x/s\)。在 \(s e^{-s}ds\,du\) 下两个坐标独立，\(\log s\) 的平均为 \(1-\gamma\)，另一个对数变为 \(L(u)=\log t+\log(1-zu)-\log u\)。两端的对数奇性可积，包括二次项。由级数积分
\[
 \int_0^1 L=\frac{\log t}{z},\qquad
 \int_0^1 L\log u=-\frac{\log t+\operatorname{Li}_2(z)}z .
\]
第二式中用到 \(\sum z^k/[k(k+1)^2]\)，按部分分式求和即得。

取 \(t'=t/(t-1)\)。由反射公式（对两边求导并取端点极限），
\[
 R(t)=J(t)+J(t')-\pi^2/6
 =\gamma(\log t+\log t')-\log t\log t' .
\]
特别地，若 \(\gamma=c\) 有理，则 \(R(t)+\log t\log t'=c\log(tt')\)。

## 素数取值

下面假定[OpenAI 的 Schanuel 预印本中的结论](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)，只用不同素数对数的代数独立性。对素数 \(p\) 写 \(X_p=\log p,\ Y_p=\log(p-1)\)。则
\[
 R(p)=-X_p^2+(2\gamma+Y_p)X_p-\gamma Y_p.
\]
其中 \(Y_p\) 只用较小素数的对数。

在 \(\overline{\mathbb Q}(\gamma)\) 上，至多去掉一个 \(R(p)\)，其余代数独立。按递增顺序加入 \(X_p\)，每个有限前缀的超越次数相对长度至多亏一，而亏损不会减少。每当 \(X_p\) 在前项生成域上超越，上面首一二次式的负值也超越。若 \(\gamma\) 代数，一个也不必去掉。因此这个结论本身与 \(\gamma\) 有理相容。

另有一条反向充分条件。若任一素数 \(p\) 的 \(R(p)\) 代数，则在同一假设下 \(\gamma\) 超越。更一般地，若有限个不同的 \(R(p)\) 在代数数上代数相关，亦然。现在未得到这种相关性。

## 允许负参数后的提取公式

将 \(J(t)\) 中的对数改成 \(\log|1+ty/x|\)，允许一切非零实 \(t\ne1\)。取 \(\ell(t)=\log|t|\)，定义
\[
 D(z)=-\int_0^z\frac{\log|1-v|}{v}\,dv.
\]
则 \(J(t)=\gamma\ell(t)+D(1-1/t)\)。负参数时在角变量内部新增一个对数奇点，仍绝对可积。为直接核对公式，可用
\[
 \int_0^1\log u\log|1-zu|\,du
 =2+\frac{1-z}{z}\log|1-z|-\frac{D(z)}z .
\]
此式由代入 \(w=zu\) 并对 \(\log|w/z|\) 分部积分得到，另一因子的原函数取 \(-(1-w)\log|1-w|-w\)，在 1 连续。反射恒等式 \(D(a)+D(1-a)=\pi^2/6-\ell(a)\ell(1-a)\) 在实轴上由求导和连续性成立。

令
\[
 S(a)=-J(1/a)-J(1/(1-a)),\qquad T(a)=S(a)+S(1/a).
\]
对 \(a\ne0,1\) 有
\[
 T(a)=\ell(a)^2+\gamma(2\ell(1-a)-\ell(a))-\pi^2/3 .
\]
于是对任意 \(b>1,\ a=(b-1)/(b+1)\) 得
\[
 \boxed{T(-a)-T(a)=2\gamma\log b.}
\]
它只用八个绝对收敛双积分，系数为整数。由 \(S(-1)=\gamma\log2-\pi^2/6\) 又可提取 \(\pi^2\)。回代求 \(\log^2 b\)，再极化得到任意 \(\log b\log c\)。所有有理参数的 \(J\) 在有理数上的张成空间因此包含这些数及各有理参数的 \(D(z)\)，其中 \(D(0)=0,\ D(1)=\pi^2/6\) 单独处理。反向包含由积分公式直接得到。
