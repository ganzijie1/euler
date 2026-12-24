# 旋转后的阶乘余数

取 \(i=\sqrt{-1}\)，定义与 \(\gamma\) 无关的积分
\[
 C=e^i\left(\int_0^\infty\frac{e^{-(t+i)}}{t+i}\,dt+\frac{\pi i}{2}\right).
\]
沿水平射线取主支，故 \(C=e^i(\operatorname{Ein}(i)-\gamma)\)。这由正实轴公式 \(\operatorname{Ein}(z)=\gamma+\log z+E_1(z)\) 延拓得到。记 \([w]\) 为实部虚部分别取最近整数，平局固定一种规则。对正整数 \(b\) 令
\[
 X_n=b n!(C-H_ne^i),\quad x_n=X_n-[X_n],\qquad
 z_n=(n+1)i^{-n-1}x_n .
\]
有如下二择一结论。

* 若 \(b\gamma\in\mathbb Z\)，则 \(z_n\to-b\gamma\)。
* 若 \(b\gamma\notin\mathbb Z\)，则 \(\limsup |z_{n+1}-z_n|\ge1\)。

因此要证明无理性，只要对每个 \(b\) 排除收敛。两个实分量同时使用很重要。

## 证明

置
\[
 U_n=\sum_{j=0}^n n!i^j/j!,\quad R_n=n!e^i-U_n,\quad
 S_n=\sum_{j>n}\frac{n!i^j}{j!}(H_j-H_n).
\]
\(U_n\) 是高斯整数。由指数积分级数和 \(n!(H_j-H_n)/j!\in\mathbb Z\) 对 \(j\le n\) 成立，得
\[
 X_n\equiv b S_n-b\gamma n!e^i\pmod{\mathbb Z[i]}.
\]
又 \(R_n=i^{n+1}/(n+1)+O(n^{-2}), S_n=O(n^{-2})\)。当 \(b\gamma=a\in\mathbb Z\) 时，最终 \(x_n=b S_n-aR_n\)，得第一条。

对逆向论证，假定 \(\limsup|z_{n+1}-z_n|<1\)。增量有界且 \(z_n=O(n)\)。由 \(X_{n+1}=(n+1)X_n-b n!e^i\)，可知
\[
 a_n=i^{-n-1}(x_{n+1}-(n+1)x_n+bR_n)\in\mathbb Z[i].
\]
由于 \(a_n=-z_n+i z_{n+1}/(n+2)+O_b(1/n)\)，有 \(a_{n+1}-a_n=-(z_{n+1}-z_n)+O_b(1/n)\)。高斯整数中非零元素的模至少为 1，故 \(a_n\) 最终为某个固定 \(a\)。由
\(S_{n+1}=(n+1)S_n-R_n,\ R_{n+1}=(n+1)R_n-i^{n+1}\)，两边同递推且有界给出 \(x_n=bS_n-aR_n\)。于是 \((a-b\gamma)e^i\in\mathbb Q(i)\)。写 \(a-b\gamma=c e^{-i}\)，与其共轭相减，得到
\[
 \bar c(e^i)^2+(a-\bar a)e^i-c=0 .
\]
由 Hermite–Lindemann 定理，\(e^i\) 超越，故 \(c=0,\ a=b\gamma\)，从而 \(a\) 是整数。
## 只用 b=1 的自然边界判据

以下固定 \(b=1\)。令
\[
 A(T)=\sum_{n\ge0}\Re(a_n)T^n,\qquad B(T)=\sum_{n\ge0}\Im(a_n)T^n.
\]
则以下三个条件等价。

1. \(\gamma\) 有理。
2. \(a_n\) 最终按某个周期的剩余类分别为 \(n\) 的一次或常数多项式。
3. \(A,B\) 均是有理函数。

因此 \(\gamma\) 无理当且仅当 \(A,B\) 中至少一个以单位圆为自然边界。

若 \(\gamma=c/d\)，则 \(U_{n+1}=(n+1)U_n+i^{n+1}\) 模 \(d\) 最终周期，因展开最近的 \(d\) 步后原来的初始项乘以 \(d\) 的倍数。由上面同余，\(x_n=S_n-\gamma R_n+v_n\)，其中 \(v_n\in d^{-1}\mathbb Z[i]\) 最终周期。确实，若某个分量恰处在最近整数的分界上，\(S_n-\gamma R_n\) 在两条轴上的首项分别是 \(-\gamma i^{n+1}/(n+1)\) 与 \(-\gamma i^{n+2}/((n+1)(n+2))\)，即沿这两个正交单位方向的分量各有固定符号。故平局在充分大下标可按模 4 的类确定。代入得
\[
 a_n=\gamma+i^{-n-1}(v_{n+1}-(n+1)v_n).
\]
上式中的正号来自 \(R_{n+1}=(n+1)R_n-i^{n+1}\)。

条件 2 显然推出 3。反过来，由 \(|a_n|=O(n+1)\)，整数系数有理级数的系数最终是次数至多一的拟多项式。为说明这一点，考虑该整数序列及其全部左移张成的有限维有理空间。空间中的整数序列构成有限生成格，因为取有限个足够多的坐标可单射到有限维整数格。左移保持此格，其特征值都是代数整数，全部共轭模长至多 1，因为移位后的坐标至多线性增长。故非零特征值均为单位根，由线性增长知其 Jordan 块至多二阶。零特征值只影响有限前缀。

最后由 \(y_n=x_n-S_n\) 有 \(y_{n+1}-(n+1)y_n=i^{n+1}a_n\)，于是
\[
 \sum_{n\ge0}\frac{i^{n+1}a_n}{(n+1)!}=-y_0=\gamma e^i+c,\qquad c\in\mathbb Z[i].
\]
若 2 成立，对周期系数作有限 Fourier 展开并补上有限前缀，得到
\[
 \gamma e^i=c_0+\sum_{\zeta^m=1}c_\zeta e^{i\zeta},\qquad
 c_0,c_\zeta\in\overline{\mathbb Q},\quad c_1\in\mathbb Q(i).
\]
其中 \(c_1\) 来自各剩余类线性多项式两个系数的平均，乘上 \(i\) 或 1。两边除以 \(e^i\)，与复共轭相减。除零频率外，左组指数的虚部严格负，右组严格正，组内互异。由 Lindemann–Weierstrass 定理只余 \(\gamma=c_1\in\mathbb Q(i)\cap\mathbb R=\mathbb Q\)。

若一个实分量级数非有理，因系数是至多线性增长的整数，收敛半径为 1。由 [Pólya–Carlson 定理](https://pure.mpg.de/pubman/item/item_3362941_5/component/file_3400691/MPIM-Preprint_2021-40.pdf#page=10) 得自然边界结论。
