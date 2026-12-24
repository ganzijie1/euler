# 用两种二进赋值把剩余素因子限制到 p/3

接续[一次取整](gamma_gregory_round_zh.md)。对无穷多个素数 p，可以构造质量 p、零对数、一次二次矩都为零的整数权重，使
\[
 |p\gamma-S|<e^{-0.05p},\qquad S\equiv-1\bmod p,\qquad
 r\mid\operatorname{den}S\Rightarrow r<p/3
\]
其中 r 为素数。这里允许权重高度达到 \(\exp(O(p\log p))\)，只控制总误差。依然没有全局整性。

## 选取素数

对大的 X 取二次幂 \(Q\in[2\log_2(2X),4\log_2(2X))\)，要求
\(X<p<2X,\ p\equiv3\bmod Q,\ p\equiv2\bmod3,\ p\equiv1\bmod5\)。
由[Siegel–Walfisz 定理](https://mathworld.wolfram.com/Siegel-WalfiszTheorem.html)，模数 \(15Q=O(\log X)\) 的这一互素类在该区间有素数。于是满足原有的模 24、模 5 条件。令 \(N=p-1,\ J=N-2\)，则 \(Q\mid J\)。在 \(1\le n\le N\) 中，\(n+v_2(n)\) 在 J 唯一最大。因为 \(J-Q<n<J\) 时 \(v_2(n)=v_2(J-n)\)，更低的 n 损失至少 Q，而最后两项至多为 \(J+3\)。

## 两个有理数

取 \(b=40,\ x=\lfloor0.49p/(b+1)\rfloor\)，定义
\[
 U_h=(E_x^h-1)^3(e_{(b+1)x}-e_{bx}),\quad h=1,2
\]
其中 E 是 x 向前平移一格。记 \(s_h=S(U_h)\)。由上篇同样的首项比值论证，两个数均非零，且
\[
 \log|s_h|=-pH(0.49b/(b+1))+O(\log p)<-0.69p.
\]
设 \(C_h(X)=\sum_m(U_h)_m X^{m-1}\)。两者质量、对数和两个矩都为零。所有 \(U_2\) 下标都是偶数，故 \(C_2(-1)=0\)，而 \(C_1(-1)=\pm8\)。

令 \(B(z)=z/(-\log(1-z))\)。由导数公式
\(s_h=-\sum_{n=1}^N [z^n]B(z)C_h(1-z)/n\)。
对可被 \(1+X\) 整除的整数多项式部分，由
\[
 B(z)(2-z)=2B(2z-z^2)
\]
及 \(v_2([z^i]B)=-i\) 得到 n 次系数赋值至少 \(1-\lfloor n/2\rfloor\)。这里展开 \((2z-z^2)^i\) 后有因子 \(2^{2i-n}\)，再乘整数多项式仍保持下界。B 的赋值由 \(1/B(2z)\equiv1+z\bmod2\) 可见。将 \(C_h(X)\) 拆成常数 \(C_h(-1)\) 和可整除部分，利用 J 处唯一最大，得
\[
 v_2(s_1)=3-J-v_2(J),\qquad v_2(s_2)\ge1-\lfloor N/2\rfloor-\lfloor\log_2 N\rfloor.
\]

## 取整

将[双区间同余](gamma_gregory_secondband_zh.md)扩展到 \(p/3<r<p/2\)，一律用间隔 r 的两对差。此时 \(d=p-2r\ge3\)，因为 \((p-1)/2\) 是 5 的倍数。又 \(3r-p\equiv1\bmod3\) 且为偶数，故至少为四，保证 \(d\le r-4\)。参数仍在紧区间内。按上篇得到 w，保护乘积 D 满足 \(\log D=(5/6+o(1))p\)。

取 \(L=\lfloor e^{0.2p}\rfloor\)。所有 \(i s_1+j s_2,\ 0\le i,j\le L\) 互异，因为非零关系中第一系数至少要被 \(2^{p/2-O(\log p)}\) 整除。排序取两个相邻值，最小间距至多 \(2Le^{-0.69p}/((L+1)^2-1)\)。于是存在组合 U，满足
\[
 0<|DS(U)|\le \exp((5/6-0.89+o(1))p).
\]
按上篇用这一新步长取整到有理初值，初值的指数节省至少为 \(H(1/6)+o(1)\)，得所述结论。无需枚举来证明存在性。由 \(A_N'\) 的多项式公式，\(N!\operatorname{lcm}(1,\ldots,N)\) 清除所有非常数项分母，故非零步长的倒数至多为 \(\exp(O(p\log p))\)，这给出所报高度。
