# 奇素数幂层阈值的局部模型

取奇素数 \(p\)，在 \(\mathbb Q_p\) 采用 \(\log_p p=0\)。对 \(|z|_p>1\) 定义
\[
 G_p(1/2+z)=z(\log_p z-1)+
 \sum_{m\ge2}\frac{(-1)^m B_m(1/2)}{m(m-1)}z^{1-m}.
\]
这里使用中心在 \(1/2\) 的 Bernoulli 展开。对 \(q=p^h\) 取[奇数层公式](gamma_toeplitz_zh.md)相同系数，令
\[
 \beta_{q,p}=qC_p-\log_p 2+
 4q\sum_{j=1}^{q-1}(-1)^jG_p(1/2+j/(2q)),
\]
其中 \(C_p\in\mathbb Z_p\) 任取。它是局部模型，尚未证明和实际周期的比较。

## 一致同余

对 \(j\) 记 \(l=v_p(j)<h\)。由 \(B_m(1/2)=(2^{1-m}-1)B_m\) 及 Bernoulli 分母公式，乘以 \(4q\) 后各个高阶项的赋值至少为
\[
 h+(m-1)(h-l)-1-v_p(m(m-1))\ge h .
\]
最后一步由 \(v_p(m(m-1))\le m-2\) 得出，且原下界随 \(m\) 趋于无穷。于是
\[
 \beta_{q,p}\equiv1+2\sum_{j=1}^{p^h-1}(-1)^j j\log_p j\pmod {p^h}.
\]
其中使用 \(\sum(-1)^jj=(q-1)/2\)，含 \(\log_p2\) 的常数项相消。

令 \(f(x)=x\log_p x,\ f(0)=0\)。若 \(x\equiv y\bmod p^h\)，则 \(f(x)\equiv f(y)\bmod p^h\)。两者都被 \(p^h\) 整除时直接成立。否则 \(v_p(x)=v_p(y)=l<h\)，且 \(v_p(\log_p(x/y))\ge h-l\)。按模 \(p^h\) 分组，每组符号和为原符号。所以
\[
 \beta_{p^h,p}\equiv B_p^*\pmod{p^h},\qquad
 B_p^*=1+2\lim_{j\to\infty}
 \sum_{a=1}^{p^j-1}(-1)^a a\log_p a\in1+p\mathbb Z_p.
\]

## 同一个外推

将[外推公式](gamma_toeplitz_accel_zh.md)里的 3 换成任意奇素数 \(p\)，保持 \(q_j=p^{2n+1+2j}\)，\(R=p^4\)。因 \(D\) 是单位且 \(\sum c_j=1\)，
\[
 \sum_j c_j\beta_{q_j,p}\equiv B_p^*\pmod{p^{2n+1}}.
\]
故若存在对无穷多个素数的比较原理，能在假设 \(\gamma=a/b\) 后推出 \(a-bB_p^*\equiv0\bmod p\)，则 \(a=b\)，矛盾。外推的实收敛和局部收敛自身尚未给出这一比较。

## 递推和二倍公式的唯一性

在 \(U=\mathbb Q_p\setminus\mathbb Z_p\) 上，前面的 \(G_p\) 是满足下列两个条件的唯一连续函数
\[
 G(x+1)-G(x)=\log_p x,\qquad
 G(x/2)+G((x+1)/2)=G(x)-(x-1/2)\log_p2 .
\]
为验证前面的展开，取 \(f(x)=x(\log_p x-1)\)。在 \(U\) 上
\(G_p(x)=\lim_{h\to\infty}p^{-h}\sum_{a=0}^{p^h-1} f(x+a)\)。
在 \(z=x-1/2\) 展开，用 \(p^{-h}\sum(a+1/2)^m\to B_m(1/2)\) 即得。由 Bernoulli 多项式幂和公式归一化的第 \(m\) 个矩赋值至少为 \(-1-v_p(m+1)\)，高阶余项一致收敛。平移递推由端点差商给出。二倍公式把 \(x+2a,x+2a+1\) 合并为连续的 \(2p^h\) 项，使用相同矩极限及 \(f(y/2)=(f(y)-y\log_p2)/2\) 即得。

两解之差 \(H\) 由平移不变和连续性知在每个 \(\mathbb Z_p\) 陪集上恒定。二倍公式给出 \(H(x)=2H(x/2)\)。对 \(v_p(x)=-r<0\)，取 \(j>0\) 使 \(2^j\equiv1\bmod p^r\)，则 \(H(x)=2^jH(x)\)，故 \(H=0\)。

## 缺少连续性时的实际自由度

仅在 \(U\cap\mathbb Q\) 上，\(H(x)=1-2\{x\}\) 保持两个齐次方程，事实上还保持任意倍数的分布公式。它在 \(p\) 进拓扑不连续。替换 \(G_p\mapsto G_p+tH\) 后，奇数层的阈值改变
\[
 4qt\sum_{j=1}^{q-1}(-1)^j H((q+j)/(2q))=2t(1-q).
\]
因此只保持有理点的等式可以把局部极限改变任意 \(2t\)。连续性唯一确定局部函数，仍未证明实端极限的有理关系随之保留。
