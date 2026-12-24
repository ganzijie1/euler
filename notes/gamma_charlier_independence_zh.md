# 三个 Charlier 辅助函数的代数独立性

沿用[截断点的亚纯函数](gamma_charlier_poles_zh.md)。有
\[
 \operatorname{trdeg}_{\mathbb C(z)}
 \mathbb C(z)(D_0,D_1,F_0)=3.
\]
关键是先在整数点排除 \(D_0,D_1\) 的恒等关系，再用 \(F_0\) 的极点。此结论属于函数层面。

## 整数上的取值

对每个正整数 \(n>1\)，直接截断给出 \(D_r(n)=c_{n-r}/C_n\)，其中 \(C_n=(-1)^n n!/n^n,\ r=0,1\)。由[两个鞍点](gamma_charlier_zh.md)，取
\[
 W_n=(-1)^n\frac{2e^{n/2}}{3^{1/4}\sqrt{2\pi n}},\qquad t_n=n\beta-\pi/12 ,
\]
则
\[
 (D_0(n),D_1(n))=W_n\left((\cos t_n,\cos(t_n+\pi/3))+O(1/n)\right).
\]
因 \(\pi\) 超越，\(\beta/\pi=\sqrt3/(2\pi)-2/3\) 无理，角度模 \(2\pi\) 稠密。

对非零 \(P\in\mathbb C[z,X,Y]\)，按 \(X,Y\) 总次数取最高次 \(d\)，在该齐次部分再取 \(z\) 的最高次数 \(b\)，相应系数记为非零齐次式 \(Q(X,Y)\)。若 \(P(n,D_0(n),D_1(n))\) 对充分大 \(n\) 恒为零，除以 \(n^b W_n^d\) 并取聚点得
\[
 Q(\cos t,\cos(t+\pi/3))=0\quad\text{对全部实数 }t.
\]
该椭圆是单位圆的可逆线性像，齐次性迫使 \(Q=0\)，矛盾。

## 极点

若有非零多项式关系 \(\sum_{k=0}^m F_0^k P_k(z,D_0,D_1)=0\)，取最高次系数 \(P_m\ne0\)。在每个充分大正整数 \(n\) 处，\(F_0\) 有单极点且 \(D_0,D_1\) 全纯。由最高阶 Laurent 系数，\(P_m(n,D_0(n),D_1(n))=0\)，与上文矛盾。

## 固定次数的乘积

令 \(P\in\mathbb Q[z,X,Y,Z]\) 对末三个变量总次数为 \(b\)，对应最高齐次部分为 \(P_b\)。定义
\[
 d=\operatorname{ord}_{z=0}P_b(z,zD_0,zD_1,F_0).
\]
由代数独立性，\(d\) 有限。则对一切充分大素数 \(p\)，在参数 \(n=p\) 上有
\[
 v_p\big(P(p,c_p,c_{p-1},A_p)\big)=-bp+d .
\]
将三个数各乘 \(p/C_p\) 后，由[有限截断](gamma_charlier_poles_zh.md)，模 \(p^{d+1}\) 正好对应上述三个函数在 \(p\) 的 Taylor 取值。由于 \(v_p(p/C_p)=p\)，低次项在整体乘以 \((p/C_p)^b\) 后均不贡献。最高次项在首项系数的有限例外素数外给出赋值 \(d\)。

特别地，对任一固定 \(P\) 有 \(b>0\) 时，其有理值的分母对数是 \(bp\log p+O_P(p)\)。上界用各分量公共分母 \(p^p\operatorname{lcm}(1,\ldots,p)\)。这是一族有理数序列的分母估计，不能从中断言其极限的超越性。

## 任意阶数

更一般地，对同一固定多项式有
\[
 \log\operatorname{den}P(n,c_n,c_{n-1},A_n)
 =bn\log n+O_P(n\log n/\log\log n).
\]
记 \(p^h\Vert n\)，保留 \(p^h\log(p^h)>4\log n\) 的素数。设 \(a_d\) 为定义 \(d\) 时的非零首项系数，则对充分大 \(n\)
\[
 v_p(P(n,c_n,c_{n-1},A_n))
 =-b((n+1)h-v_p(n!))+dh+v_p(a_d).
\]
事实上将三个变量各乘 \(n/C_n\) 后，截断展开中 \(r\le\ell<p^h,\ r<n\) 的项赋值至少为 \(\ell h-v_p(\ell!)\ge \ell h/2\)，因 \(v_p(n-r)\le h\)（\(r=0\) 时等于 \(h\)）。当 \(\ell\ge p^h\) 时，下界为 \(\ell h/2-\log_p n\ge \ell h/4\)。因此只须保留固定长度 \(8(d+2)\) 的初段，其余项赋值大于 \(2(d+1)h\)。调和项和低次齐次部分也满足该界，因为 \(v_p(n/C_n)\ge nh/2\)。对固定初段，所有分母仅含固定素数，在这些素数满足保留条件时 \(h\to\infty\)。故可按 Taylor 首项计算赋值，额外的固定分母损失和 \(v_p(a_d)\) 均不影响首项占优。最后按[一般阶分母](gamma_charlier_all_zh.md)求和。
