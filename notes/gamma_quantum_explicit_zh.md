# 两端混合插值的显式三列

在[原来的三列逼近](gamma_cm_dickmanpairmixednecessary_zh.md)中令 \(J\ge1,\ 0\le n\le J-1,\ h=J-n-1,\ k=J+h+2\)。有以下显式解
\[
 q(x)=\sum_{j=0}^J\binom Jj\binom{J+h-j}h\frac{x^j}{j!},\qquad
 p=[q\widehat F]_{\ge0},\quad
 \widehat F=\sum_{l\ge0}(-1)^ll!x^{-l}.
\]
令 \(t=-[e^{-x}p/x-q\operatorname{Ein}(x)]_{\le J}\)，其中 \(\operatorname{Ein}(x)=\sum_{j\ge1}(-1)^{j+1}x^j/(j\,j!)\)。则 t 是多项式，且
\[
 p-q\widehat F=-\frac{J!}{h!}x^{-n-1}+O(x^{-n-2}),\qquad
 L=xt+e^{-x}p-xq\operatorname{Ein}(x)=O(x^k).
\]
这里第一式是形式级数等式，第二式在零点成立。

## 同一个有理函数

记 \(q_j=[x^j]q\)，直接比较各极点的留数得
\[
 R(z)=\sum_{j=0}^J\frac{(-1)^j q_j(j+1)!}{z-j-1}
 =(-1)^{J-h}\frac{J!}{h!}
 \frac{z\prod_{l=J+2}^{J+h+1}(z-l)}
 {\prod_{i=1}^{J+1}(z-i)} .
\]
常数项 \(p(0)=-R(0)=0\)，因而 t 是多项式。展开 R 于无穷远，其首项为 \((-1)^{n+1}(J!/h!)z^{-n-1}\)。对 \(l\ge1\)，\(q\widehat F\) 在 \(x^{-l}\) 的系数为
\[
 (-1)^l\sum_j(-1)^jq_j(j+1)!\prod_{a=2}^l(j+a).
\]
乘积是关于 \(j+1\) 的首一 \(l-1\) 次多项式。这给出第一式。

当 \(l\ge J+2\) 时
\[
 [x^l]L=\frac{(-1)^{l+1}}{l!}R(l).
\]
事实上单个 \(x^j\) 对第二项的贡献去掉符号后为 \(\sum_{a=0}^j a!/(l-j+a)!\)。该和等于
\[
 \frac{1}{(l-j-1)(l-j-1)!}
 -\frac{(j+1)!}{(l-j-1)l!},
\]
前一项恰与 Ein 项消去。于是 L 在零点的阶数精确为 k。

## 单项式行列式

取 \(\theta=x\partial_x\)，
\[
 \mathcal D(q,p,t)=(\theta q+q,\theta p-x(p-q),\theta t+t-q).
\]
三行 \(R_0=(q,p,t),R_1=\mathcal D R_0,R_2=\mathcal D^2 R_0\) 的行列式恰为
\[
 \det(R_0,R_1,R_2)=-\frac{x^k}{J!h!}.
\]
在零点把第二列替换成 \(\theta^i L\)，行列式乘上 \(e^{-x}\)，故阶数至少 k。无穷远把第二列换成 \((\theta-x)^i(p-q\widehat F)\)，行列式不变，因 \(\theta\widehat F=x(\widehat F-1)+\widehat F\)。次数最高项只能来自第三行的第二列，次数至多 \(2J-n+1=k\)。第一和第三列的前两行子式首项为 \(-x^{2J}/(J!)^2\)，代入得到所示系数。
