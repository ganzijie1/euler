# 平方下标族中接近线性的对数分母

使用[平方下标](gamma_orbit_harmonic_square_zh.md)的 \(F(m)=\gamma-D_m\)。令 \(L=\log X,\ H=\lfloor X/L^{26}\rfloor\)。对充分大的 \(X\)，在 \([X,2X]\) 中除 \(O(X/L^4)\) 个整数外，均有
\[
 \log v\le X/L^{49}\quad\Longrightarrow\quad
 |F(m)-u/v|\ge e^{-100 H\log L}.
\]
其中 \(u\) 为整数，\(v\) 为正整数。

## 构造

采用[两次构造](gamma_orbit_harmonic_coprime_zh.md)，参数改为
\[
 (N_1,d_1)=(\lfloor H/L\rfloor,\lfloor L^3\rfloor),\qquad
 (N_2,d_2)=(\lfloor H/L^{21}\rfloor,\lfloor L^{23}\rfloor).
\]
两次均取系数范围 \(0,\ldots,\lfloor e^H\rfloor\)。条件矩阵所需公分母对数为 \(O(H\log L)\)。事实上对下标和至多 \(2H\) 的至多 \(d_2\) 个级数系数的乘积，分母整除相应 \(\operatorname{lcm}(1,\ldots,j+2)^2\) 的乘积。任意素数 \(p\) 的赋值至多
\[
 2\min\left(d_2\frac{\log(2H+2)}{\log p},\frac{2H+2d_2}{p-1}\right).
\]
按 \(p\le H/d_2\) 和 \(p>H/d_2\) 分开求和，用素数计数上界和 \(\sum_{p\le y}\log p/(p-1)=\log y+O(1)\) 即得。

前 \(H+N_i\) 个记录量各自的取值数对数为 \(O(HL)\)，由阶乘卷积和上述公分母界得到。两次未知数盒的点数对数均为 \((1+o(1))H^2 L^2\)。所以可取非零 \(A_i\)，消失阶至少 \(H\)。

## 去除共有因子

从第二个多项式去掉所有与第一个共有的正 \(Y\) 次不可约因子的全部重数。由[变次数消失阶界](gamma_orbit_harmonic_prepare_zh.md)，损失至多
\[
 O((d_1+2)^6 L^2 (N_2+d_2))=O(H/L).
\]
所余两多项式 \(B_i\) 的消失阶至少 \(J=\lfloor H/2\rfloor\)。因子对数高度至多 \(O(H)\)。这里使用二元 Mahler 测度，在两变量的单位圆上对 \(\log |A|\) 取平均再指数化。逐变量用一元 Jensen 公式可知非零整数多项式测度至少为 1，系数绝对值至多为测度的 \(2^{N_i+d_i}\) 倍。测度具有乘法性且不超过绝对系数和，故得所需界。

## 代入

在 \(m\in[X,2X]\) 代入前，各幂的截断卷积下标至多 \(d_2(N_1+J)=o(X)\)。系数逐项受 \(C^j j!\) 控制，\(C\) 绝对，因为无常数项且下标为 \(j\) 的正整数有序分拆至多 \(2^j\) 个。实截断的误差由 Binet 余项给出，取幂时至多损失 \(e^{O(d_2)}\)。故
\[
 |B_i(m,F(m))|\le e^{O(H)}H^{N_i+J}X^{-J}
 \le e^{-10H\log L}.
\]
在 \(|Y|\le2\) 上两者对 \(Y\) 的导数至多 \(e^{O(H)}\)。结式非零且次数至多 \(N_1d_2+N_2d_1=O(X/L^4)\)。除结式的整数根以外，至少一项在 \(u/v\) 处非零，其绝对值至少 \(v^{-d_2}\ge e^{-2H}\)。中值定理即给出所述结论。

若 \(\gamma\) 有理，\(F(m)\) 的对数分母约为 \(m^2\)，该条件尚未覆盖这个尺度。
