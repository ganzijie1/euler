# 复参数下的 Laguerre 递推

采用[全部固定阶的射线积分](gamma_cm_laguerrerayall_zh.md)。记 \(x=r+z\)，缩小 z 的圆盘以便分母非零。写
\[
 H(x)=\sum_{j=1}^\infty\left(\frac1j-\frac1{j+x}\right),\qquad
 Y(x)=2H(x)Q_L(x)+(1+x)^{-2}-Q_L'(x)-K_L(x).
\]
记 \(\mathcal L f=f(x+1)-2(x+1)f(x)+x^2 f(x-1)\)。对 \(r\ge1\) 有
\[
 \mathcal L Q_L=0,\qquad \mathcal L Y=(x+2)^{-2}.
\]

## 射线求和保持移项

对形式和 \(\sum c_k\) 取 \(b(u)=\sum c_k u^k/k!\) 沿射线 L 的解析延拓，再取 \(\int_L e^{-u}b(u)du\)。这里 b 及所用的有限阶导数在包含 L 的小扇区内至多多项式增长，所以分部积分给出移去首项等价于减去首项，在序列前加零也不改变和。

为核对上篇定义，先取实数 \(0<z<1/4\)。对尾项去掉 \(w_{r+1}(x)\)，则 b 是 \((1-abu)^{-1}\) 对两个独立 beta 变量的平均，参数分别为 \((1-z,r+1+z),(1-z,z)\)，此处积分变量 b 与函数名区分。其 Taylor 系数由 beta 积分给出，分母界保证所述增长。在 Laplace 积分中将 u 的射线参数与第二个 beta 变量相乘，即得到上篇 M 的积分。具体地用 \(y=bu,\ w=(1-b)u\)，y、w 都在 L 上，权重分离为 \(e^{-y}y^{-z}e^{-w}w^{z-1}\) 除以 \(\Gamma(1-z)\Gamma(z)\)，再积去 w。带调和数时按上篇对 v 积分，差商由参数导数控制，也至多多项式增长。所需移项恒等式由解析延拓适用于整个小圆盘。

## 系数恒等式

省略 L 下标。置 \(w_{-1}=0\)，有
\[
 w_k(x+1)=w_k(x)+(2x+2-k)w_{k-1}(x),\qquad
 x^2 w_k(x-1)=(k+1)w_{k+1}(x).
\]
相加求和可得 \(\mathcal L Q=0\)。在同样计算中乘以 \(H_k\)，利用
\((x+1)^2 w_k(x)/(k+1)=w_{k+1}(x+1)\) 得
\[
 \mathcal L K=2(Q(x+1)-1)/(x+1)-2Q(x)+1 .
\]
又 \(\mathcal L Q'=2Q(x)-2xQ(x-1)\)，
\(\mathcal L(HQ)=Q(x+1)/(x+1)-xQ(x-1)\)。
合并得第二条递推。
## 收敛率

定义
\[
 R(x)=\Gamma(x+1)\int_0^\infty e^{-t}\frac{t^x}{(1+t)^{x+1}}dt,\qquad
 C(x)=\Gamma(x+1)^2\sum_{j\ge0}\frac{(-1)^j(j+1)!}{\Gamma(x+j+3)^2}.
\]
第一式分部积分得 \(\mathcal L R=0\)，对 \(\Re x>0\) 可直接积分 \(e^{-t}t^x/(1+t)^{x+1}\) 的导数。第二式如[整数情形](gamma_positive_laguerre_zh.md)错项相消得 \(\mathcal L C=(x+2)^{-2}\)，只涉及 Gamma 递推，故对复参数也成立。

在 \(x=0,1\) 处 Q 和 R 的二阶行列式非零。由解析性，在 0 附近有唯一的解析函数 \(a(z),b(z)\) 使
\[
 Y(r+z)=a(z) Q_L(r+z)+b(z)R(r+z)+C(r+z)
\]
在 \(r=0,1\) 成立。由递推，对所有非负整数 r 成立。
在足够小的闭圆盘上一致有
\[
 |C(r+z)|\ll (1+r)^{-4},\qquad
 |R(r+z)|\le r!\exp(-2\sqrt r+O(\log r)).
\]
前者逐项取相邻比，后者用 \(\log(t/(1+t))\le-1/(1+t)\) 及 \(t+r/(1+t)\ge2\sqrt r-1\)，在 \(t>r\) 用指数尾。由前文 Q 的一致等价式及 Y/Q 极限得 \(a(z)=\gamma\)。因此
\[
 \frac{Y(r+z)}{Q_L(r+z)}=\gamma+O(\exp(-4\sqrt r+O(\log r))).
\]
在任意较小圆盘，每个固定阶导数也有相同误差界。由整数情形 \(b(0)=e^{-1}\)。递推允许 Y 增加任意常数乘 Q，故确定 a 的值仍用到了实渐近。

