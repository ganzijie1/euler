# 变参数贝塞尔误差的正积分与分母排除

记 \(\Delta_n(y)=R(y^2)-L_n(y^2)\)，采用[双重节点空间](gamma_bessel_green_zh.md)。对 \(x=2^k,\ k\ge1,\ n\ge10x\)，[两点组合](gamma_bessel_den_zh.md)
\[
 Q_{n,k}=(k+1)L_n(x^2)-kL_n(4x^2)
\]
随 \(n\) 严格递减。因此对每个充分大的 \(k\)，至多有一个下标 \(n\ge10x\) 使约分后的分母不超过 \(e^{4x}/k^2\)。

## 正积分

令 \(U,V\) 独立同分布，密度正比于 \(u^n(1-u)^{n-1}\)，\(0<u<1\)。记
\[
 g_y(t)=H(y^2t)+(h(t)-R(y^2))I(y^2t),\quad
 F_{n,y}(t)=\mathbb E[g_y(tUV)],\quad
 c_n(y)=y^{2n}(n!)^2/((2n)!)^2.
\]
[正交投影公式](gamma_bessel_fixed_zh.md)给出
\[
 \|(1-\Pi_n)g_y\|^2=c_n(y)^2\int_0^1 t^{2n}F_{n,y}(t)^2\,dt.
\]
因为 \(\mathbb E U^j=\prod_{i=1}^j(n+i)/(2n+i)\)，且对矩参数求导给出
\(\mathbb E[U^j\log U]/\mathbb E U^j=H_{n+j}-H_{2n+j}\)，逐项展开恰好得到投影后级数。交换期望与求和由阶乘衰减与对数可积性保证。

由微分方程的 Wronskian 和边界值，
\[
 g_y(t)=\tfrac12 I(y^2t)\int_t^1\frac{ds}{sI(y^2s)^2}>0.
\]
特别地 \(g_y(t)\le h(t)\)，且 \(g_y(t)\ge h(t)e^{-4y}\)，这里使用 \(1\le I(y^2s)\le e^{2y}\)。于是
\[
 e^{-4y}(h(t)+H_{2n}-H_n)\le F_{n,y}(t)
 \le h(t)+H_{2n}-H_n .
\]

## 能量与几何收缩

对 \(f\perp\operatorname{span}(1,t,\ldots,t^{n-1})\) 有
\[
 \langle f,Tf\rangle\le\frac{\|f\|^2}{n(n+1)}.
\]
事实上以移位 Legendre 正交归一多项式 \(P_j\) 展开，记 \(w=t(1-t)\)。由 \(-(wP_j')'=j(j+1)P_j\) 得
\(\int_0^t P_j=-wP_j'/[j(j+1)]\) 对 \(j\ge1\) 成立。将 \(\int_0^1|\int_0^t f|^2dt/t\) 中的分母改成更小的 \(w\)，有限和由分部积分正交性得上界，再用 \(T\) 有界取极限。

设 \(J_n(y)=2y^2\|(1-\Pi_n)g_y\|^2\)。取投影作试探有
\[
 J_n(y)\le\Delta_n(y)\le(1+y^2/[n(n+1)])J_n(y).
\]
相邻两阶概率密度的比为 \(2(2n+1)u(1-u)/n\le1+1/(2n)\)，所以
\(F_{n+1,y}\le (1+1/(2n))^2 F_{n,y}\)。又 \(c_{n+1}/c_n=y^2/[4(2n+1)^2]\)。当 \(y\le n/5,\ n\ge20\)，得
\[
 \frac{\Delta_{n+1}(y)}{\Delta_n(y)}
 \le 1.04\left(\frac{y^2}{4(2n+1)^2}\right)^2
 (1+1/(2n))^4<10^{-5}.
\]

## 两个尺度的比较

由正积分的上下界
\[
 \frac{\Delta_n(2x)}{\Delta_n(x)}
 \ge\frac4{1.04}\,16^n e^{-16x}>4
 \qquad(n\ge10x,\ x\ge2).
\]
所以 \(k(\Delta_n(2x)-\Delta_{n+1}(2x))>(k+1)(\Delta_n(x)-\Delta_{n+1}(x))\)，即所述严格递减。结合[有理数间距](gamma_bessel_den_zh.md)得到至多一个下标的断言。仍无法断定存在这样的下标。
## 扩至 \(n\ge3x\)

在上面的 Wronskian 积分中，\(I(4x^2s)/I(x^2s)\le e^{2x}\)。这是因为
\(I(y^2s)\) 是 \(e^{2y\sqrt{s}\cos\theta}\) 在 \(0\le\theta\le\pi\) 上的平均，直接展开可证。故 \(g_{2x}\ge e^{-4x}g_x\)。于是
\[
 \Delta_n(2x)/\Delta_n(x)\ge 4\cdot16^n e^{-8x}/(1+1/9)>4
\]
对 \(n\ge3x,\ x\ge2\) 成立。此区间中上面的收缩上界改成
\((1+4/9)(1/36)^2(1+1/12)^4<1/500\)，严格单调仍成立。

对 \(y=x,2x\)，由 \(F_{n,y}\le h+1\) 得 \(\Delta_n(y)\ll x^2 c_n(y)^2\)。因 \(c_n(2x)\) 对 \(n\ge3x\) 递减，Stirling 公式给出
\[
 \Delta_n(y)\ll x^2(e/6)^{12x}.
\]
这里 \(12\log(6/e)>9\)。故
\(Q_{n,k}-\gamma\sim(k+1)\pi e^{-4x}\)
在扩展范围内一致成立。所有这些有理数所在区间的长度至多为
\(O(kx^2(e/6)^{12x})\)。由分数间距，对充分大 \(k\)，至多一个下标的分母能小于 \(e^{4.7x}\)，因为 \(9.4<12\log(6/e)\)。

## 固定参数的线性消元

在固定 \(y\) 下写
\[
 2D_n(y^2)(E(y)-2H_n)=B_n(y^2)-2D_n(y^2)(\gamma+\log y)+2D_n(y^2)\Delta_n(y).
\]
若对各阶作线性组合，要求 \(E(y)\) 的形式系数为零，则 \(\gamma\) 的形式系数也为零。多个参数下若分别令每个 \(E(y)\) 的形式系数为零，结论相同。两点组合保留了这两个衰减项，由正积分控制其影响。此论证只涉及形式消元，并未断言这些常数线性无关。
