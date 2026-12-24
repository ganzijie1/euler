# 绕行原点时欧拉常数逼近失去一致收敛

设 \(q(t)=L_n(t),\quad
 p(t)=\sum_{j=0}^n\binom nj(-t)^j(2H_j-H_{n-j})/j!\)，在负实轴附近取
\[
 C_n(t)=p(t)/q(t)-\log(-t).
\]
由[加权公式](gamma_derangement_bridge_zh.md)中 \(k=0\) 的情形，\(C_n(-1)\to\gamma\)。绕原点正向一周该函数减少 \(2\pi i\)。下面说明这一平移在取极限时遇到的障碍。

## 精确微分公式

令 \(\mathcal L=t\partial_t^2+(1-t)\partial_t+n\)。逐项比较得
\[
 \mathcal L q=0,\qquad \mathcal L p=2q'-q+(-t)^n/n! .
\]
因此 \(\mathcal L(qC_n)=(-t)^n/n!\)。用自伴形式积分得
\[
 t e^{-t}q(t)^2 C_n'(t)
 =-1+\frac{(-1)^n}{n!}\int_0^t e^{-u}u^n q(u)\,du .
\]
常数由 \(q(0)=1\) 和对数导数确定。在 \(|t|\le R\)，\(|q(t)|\le e^{2\sqrt{nR}}\)，积分修正至多 \(e^RR^{n+1}e^{2\sqrt{nR}}/n!\)，一致趋零。

## 正实轴上的极点

对每个固定 \(0<a<b\)，区间内的 \(q\) 零点 \(s\) 都是单根，充分大时为 \(C_n\) 的真极点，且
\[
 \operatorname{Res}_s C_n=(1+o(1))e^s/(s q'(s)^2)>0 .
\]
由微分公式乘开后在 \(s\) 代入即得。极点个数为
\[
 (2/\pi)\sqrt n(\sqrt b-\sqrt a)+O_{a,b}(1).
\]
事实上 \(x=\sqrt t,\ y=x^{1/2}e^{-x^2/2}q(x^2)\) 满足
\(y''+(4n+2-x^2+1/(4x^2))y=0\)。写 \((y,y'/(2\sqrt n))=r(\sin\phi,\cos\phi)\)，则 \(\phi'=2\sqrt n+O_{a,b}(n^{-1/2})\)，计数即得。

## 切开平面内的极限

在 \(\Omega=\mathbb C\setminus[0,\infty)\) 取对数主支。由于 Laguerre 正交性，\(q\) 的根全在正实轴。函数 \(n^{-1/2}\log q(t)\) 在负轴取实值，实部在紧集上一致有上界。原点外负轴上，单取 \(j=\lfloor\sqrt{n|t|}\rfloor\) 项配合上界得极限 \(2\sqrt{-t}\)。由正规族定理（可对 \(\exp(-n^{-1/2}\log q)\) 用倒数形式，或直接对正指数用 Montel 定理），\(q^{1/\sqrt n}\to\exp(2\sqrt{-t})\) 局部一致。由微分公式
\[
 n^{-1/2}\log|C_n'(t)|\to-4\Re\sqrt{-t}.
\]
沿紧路径积分得 \(C_n\to\gamma\) 局部一致。

任意绕原点一圈的路径都穿过正实轴。在第一次穿过时，若该点为极点则延拓遇阻，否则有理函数项为实数，故 \(|\Im C_n|=\pi\)。即使允许路径依赖 \(n\)，沿全程与 \(\gamma\) 的最大距离至少是 \(\pi\)。这表明从有限阶函数的平移直接推出极限数值关系也保持平移，缺少必要的论证。
