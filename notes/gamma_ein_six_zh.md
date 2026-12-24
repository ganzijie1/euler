# 每六个相邻项的公共分母

对[分支乘积序列](gamma_ein_branch_coeff_zh.md)和固定有理数 \(r\)，记
\[
 D_n=\operatorname{lcm}_{n-5\le j\le n}\operatorname{den}a_j(r),\qquad
 M_n=2^n(2n)!/n!.
\]
则 \(\log D_n=n\log n+O_r(n)\)。更具体地，存在固定非零整数多项式 \(q\)，使
\[
 M_n\mid q(n)D_n,\qquad D_n\mid M_n\operatorname{den}(r)^2\operatorname{lcm}(1,\ldots,2n)^2.
\]
第二式直接来自级数展开。把每项乘 \((2j)!\)，其中的阶乘分母由多项式系数清掉，两个额外的指标分母由最小公倍数平方清掉，且 \(M_j\mid M_n\)。

## 微分系统

写 \(x=\sqrt z,\ F_\pm=F_r(\pm x),\ \theta=z\,d/dz\)。定义
\[
 G=e^{2z}F_+F_-,\quad X=e^z(F_++F_-),\quad
 Y=e^{2z}(e^{-x}F_-+e^x F_+),\quad
 Z=xe^{2z}(e^{-x}F_--e^x F_+),
\quad H=e^z\cosh x,\quad J=xe^z\sinh x,\quad K=e^{2z}.
\]
这些函数均关于 \(z\) 整。由 \(\theta F_\pm=e^{-z}-e^{\mp x}\)，有
\[
\begin{aligned}
 \theta G&=2zG+X-Y, &\theta X&=zX+2-2H,\\
 \theta Y&=2zY-Z/2+2H-2K,&
 \theta Z&=(2z+1/2)Z-zY/2-2J,\\
 \theta H&=zH+J/2,&\theta J&=(z+1/2)J+zH/2,\qquad \theta K=2zK .
\end{aligned}
\]
将右侧写为 \((zA+B)\mathbf F+2e_2\)，按 \(G,X,Y,Z,H,J,K\) 排序。令 \(v_j=[z^j]\mathbf F\)。当 \(j>0\) 时
\[
 v_{j-1}=T(j)v_j,\qquad T(j)=A^{-1}(jI-B).
\]
取前六行为 \(e_1^tT(n-j+1)\cdots T(n)\)，\(0\le j\le5\)，空积为单位矩阵，末行取 \(e_7^t\)。[有理系数消元](verify_gamma_ein_six.py)求得行列式
\[
 \frac{n}{262144}(64n^5-16n^4+144n^3-194n^2+491n-162).
\]
因此 \(n!2^{-n}v_n\) 的各分量均为 \(1,a_n,\ldots,a_{n-5}\) 的有理函数系数线性组合。因为 \(n!2^{-n}[z^{n-j}]G=2^{-j}n(n-1)\cdots(n-j+1)a_{n-j}\)，这些系数分母可用固定整数多项式同时清除。对 \(n!2^{-n}v_{n-1}\) 同样成立。

## 相邻分子互素

写 \(c_n=(2n)![z^n]H\)，则
\[
 c_n=\sum_{j=0}^n\binom{2n}{2j}\frac{(2j)!}{j!},\qquad
 c_{n+1}=(8n+3)c_n-8n(2n-1)c_{n-1}.
\]
递推来自 \(e^{x^2}\cosh x\) 满足 \(y''-4xy'+(4x^2-3)y=0\)。所有 \(c_n\) 都是奇数。对任意奇素数 \(p\)，若 \(2n\equiv0,1\bmod p\)，上式中 \(j\ge1\) 的乘积 \((2n)(2n-1)\cdots(2n-2j+1)/j!\) 均被 \(p\) 整除。对 \(j<p\) 看最初两项，对 \(j\ge p\) 用 \((2j)!/j!\) 是 \(j\) 个连续整数的乘积。故此时 \(c_n\equiv1\bmod p\)。其他情形递推的末项系数是单位，若连续两项均被 \(p\) 整除即可向前递推，最终矛盾。于是 \(\gcd(c_n,c_{n-1})=1\)。

上节的消元在 \(H\) 行给出 \(c_n/M_n\) 及 \(2n(2n-1)c_{n-1}/M_n\)。把清分母多项式再乘 \(2n(2n-1)\)，由互素即得第一式。Stirling 公式及 \(\log\operatorname{lcm}(1,\ldots,2n)=O(n)\) 给出结论。

[精确检验](verify_gamma_ein_six.py)对三个有理候选各检验 \(6\le n\le100\)，由六项恢复了相邻两项 \(c\)。[递推检验](verify_gamma_ein_window.py)另核对了 500 对相邻分子。
