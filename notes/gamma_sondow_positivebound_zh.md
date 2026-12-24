# 逐整数消去对数时的正积分下界

对[正锥构造](gamma_sondow_positiveimage_zh.md)，若双次数为 n，全部 \(m\ge2\) 的逐整数对数系数为零，且 \(H\ge0\)，则
\[
 J(H)\ge (1+o(1))\frac{|A|}{4n^2\log^2 n}.
\]
这里无需 Bernstein 坐标的正性，允许实系数。若只要求按素数合并后消去对数，以下证明不适用。

令 \(D_*(t)=\sum h_{ii}t^i\)。固定 \(xy=t\)，用 \(dx/x\) 积分并除以 \(-\log t\) 得到
\[
 R(t)=D_*(t)-A\int_0^1 t^z\,dz\ge0 .
\]
因为逐整数对数系数消失后非对角积分只剩 \(-A(1-t)\)，见[质量公式](gamma_sondow_massbarrier_zh.md)。于是 \(J(H)=\int R(t)/(1-t)\,dt\ge \int R(t)\,dt\)。用 \(r=n+1\) 次移位 Legendre 多项式 \(P_r(1-2t)\) 作测试，其绝对值不超过 1，正交性消去 \(D_*\)。Rodrigues 公式分部积分 r 次给出
\[
 -\int_0^1 t^zP_r(1-2t)dt
 =\frac{z\Gamma(r-z)\Gamma(1+z)}
 {\Gamma(1-z)\Gamma(r+2+z)},\qquad 0<z<1.
\]
右端恒正。故其对 z 的积分乘 \(|A|\) 是所求下界。由一致 Stirling 公式，Gamma 函数中的 r 相关比值为
\(r^{-2-2z}(1+O(1/r))\)。余下因子 \(\Gamma(1+z)/\Gamma(1-z)\) 连续延伸到两个端点，零点处取值 1。令 \(y=2z\log r\) 后支配收敛给出主项 \(1/(4r^2\log^2 r)\)。

特别地，若有一列这样的非负整数多项式使 \(A\ne0,\ B\in\mathbb Z,\ 0<A\gamma-B\to0\)，则必有 \(|A|=o(n^2\log^2 n)\)。这条限制比仅从多项式系数高度估计 A 更强。

## 奇数质量下的端点

假定未归一化 Bernstein 系数为非负整数且 A 为奇数。则
\[
 J(H)\ge H_n-\log n-\gamma\sim 1/(2n).
\]
事实上令 \(a=\beta_{n-1,n}, b=\beta_{n,n-1}\)。对 \(t=1-u\) 的纤维平均，一阶项是 \((a+b)u/2\)。这也可以沿 \(x=t^z,y=t^{1-z}\) 对 \(0\le z\le1\) 取平均看到。上面的 \(R(t)\) 给出同一项为 \((-D_*'(1)+A/2)u\)，故 \(a+b\equiv A\bmod 2\)。至少有一个边缘形状出现。单个形状
\(x^{n-1}(1-x)y^n\)
对积分的贡献为 \(H_n-\log n-\gamma\)，由对角项 \(-(xy)^n\) 及唯一非对角项直接得到。其余形状均非负。

因此对固定奇数 A，令 B 在分母整除 \(\operatorname{lcm}(1,\ldots,n)\) 的格上变化，最小正积分具有精确数量级 \(\Theta_A(1/n)\)。上界由[定量构造](gamma_sondow_positiverate_zh.md)选取足够余量并向下舍入 B 得到。这里 B 仍是有理数。

## 正质量下的原点

若 \(A>0\)，则 \(\beta_{00}\ge1\)。否则 H 在原点为零，两条轴上的非负函数给出
\[
 0\le\int_0^1(H(x,0)+H(0,x))\,dx/x=-A,
\]
最后一步是原点的简单极点留数。故
\[
 J(H)\ge J((1-x)^n(1-y)^n)\ge(1-o(1))/(2n^2\log n).
\]
最后的不等式可将两变量缩放为 \(x=X/n,y=Y/n\)，在正象限上用 Fatou 引理。
