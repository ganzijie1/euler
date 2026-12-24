# 只用正参数双积分的张成空间

设 \(\mathcal V\) 为[双积分](gamma_cm_factdouble_zh.md) \(J(t)\) 在全部有理 \(t>1\) 上的有理线性张成空间。则
\[
 \mathcal V=\operatorname{span}_{\mathbb Q}\{\pi^2,\ 
 \gamma\log p,\ \log p\log q,\ \operatorname{Li}_2(z):
 \ p,q\text{ 为素数},\ 0<z<1,\ z\in\mathbb Q\}.
\]
此结论不使用 Schanuel。

## 两条公式

写 \(L(z)=J(1/(1-z))\)。对正整数 \(a>b,\ c=a-b\)，有
\[
 J(a/b)+J(a/c)=\pi^2/6+
 \gamma\log(a^2/(bc))-\log(a/b)\log(a/c).
\]
又对有理 \(1<y<2\)，令 \(z=y-1\)，则
\[
 2L(z/(1+z))-2L(z)+L(z^2)
 =-\log^2y+\gamma\log(y(2-y)).
\]
第二式由偶次项提取及
\(\operatorname{Li}_2(z/(1+z))=-\operatorname{Li}_2(-z)-\tfrac12\log^2(1+z)\) 得到，后者求导及取零点值即可核对。

## 初始素数

第一式中取
\[
 (a,b)=(2,1),(3,1),(4,1),(5,1),(5,2),(6,1),(8,3),(9,1),(9,4),(10,1).
\]
列按 \(\pi^2/6\)、依 \(2,3,5\) 排列的 \(\gamma\log p\)、按字典序 \(p\le q\) 的 \(\log p\log q\) 排列，行列式为 \(-4\)。于是这十个数均在 \(\mathcal V\) 中。

## 归纳

取素数 \(p\ge7\)，假设小于它的素数所涉及的三类数均已取得。以下在商向量空间 \(\mathbb R/\mathcal V\) 中写加法等式。记 \(H=[\gamma\log p],\ D=[\log^2p],\ f(k)=[\log p\log k]\)。此处方括号在实数乘法完成后才取类。代入 \(a=p\) 及 \(y=p/b\) 分别得
\[
 f(b)+f(p-b)=D-2H\quad(1\le b<p),\qquad
 2f(b)=D-H\quad(p/2<b<p).
\]
第二式中 \(2b-p\) 是小于 \(p\) 的正整数。

所以 \(p/2<b<p\) 上 \(f(b)\) 恒为某个 \(C\)。取第一式的 \(b=1\) 得 \(C=D-2H\)。再取 \(b=(p-1)/2\)，用 \(f((p-1)/2)=C-f(2)\)，得 \(C=f(2)\)。而 \(2^j<p<2^{j+1}\) 时 \(C=f(2^j)=j f(2)\)，其中 \(j\ge2\)。所以 \(C=0\)，进而 \(D=H=0\)。对任意 \(1\le b<p\) 将其倍增到上半段，得 \(f(b)=0\)。归纳完成。最后从 \(L(z)\) 中减去相应的 \(\gamma\log t\) 取得二重对数。反向包含直接由双积分公式成立。

[矩阵和数值核对](verify_gamma_cm_factpositive.py)给出具体例子。将起始十行的左边依次记为 \(Y_i\)，有
\[
 \gamma\log2=2Y_1+4Y_2-8Y_3-6Y_4+3Y_5+3Y_7+2Y_8-3Y_9+3Y_{10}.
\]
脚本精确验证行列式，并通过一维角积分核对前三个素数的提取式。角积分已用径向平均 \(1-\gamma\)，故这一检验并非独立计算 \(\gamma\)。
