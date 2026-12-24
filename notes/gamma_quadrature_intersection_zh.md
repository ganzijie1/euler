# 整数平移下两个微分域的交集

令 \(a\ne0\) 为任意代数数，\(N_a(z)=e^{az}\Gamma(z)\)。在 \(\overline{\mathbb Q}(z)\) 上，分别用
\[
 \Gamma(rz+k),\qquad N_a(rz+k)
 \quad(r\in\mathbb Q_{>0},\ k\in\mathbb Z)
\]
及全部导数生成微分域 \(A,B\)。则交集由以下函数在 \(\overline{\mathbb Q}(z)\) 上生成
\[
 \psi^{(j)}(rz)\quad(j\ge0),\qquad
 \prod_{r}\Gamma(rz)^{b_r}
 \quad(b_r\in\mathbb Z,\text{ 有限支撑},\ \sum_r r b_r=0).
\]
所有这些函数都在两个域中，因为取对数导数仅相差代数常数，平衡乘积中指数相消。

## 反向包含

对任一交集中元素取共同分母换元 \(z=Dt\)，使涉及的斜率为正整数。加入斜率 1 对应的函数。记
\[
 X_m=\Gamma(mt),\quad T=e^{at},\quad
 R_m=X_m/X_1^m\quad (m>1),\quad
 F=\overline{\mathbb Q}(t)(\psi^{(j)}(mt),R_m).
\]
取所需的有限多个 \(m\) 及导数阶。整数移位只在第二个域额外产生常数 \(e^a\)。于是所考察元素同时属于 \(F(X_1)\) 与 \(F(e^a)(TX_1)\)。

由[正伸缩证明](gamma_quadrature_germs_zh.md)，所有 \(X_m,\psi^{(j)}(mt)\) 在 \(\mathbb C(t)\) 上代数无关。这里也可以同时加进 \(T\)。在[差分证明](gamma_quadrature_shiftfield_zh.md)中，平移 \(t\mapsto t+2\) 时多出乘法因子 \(e^{2a}\)。极点轨道消去 Gamma 因子后，\(e^{2ka}\prod p^{2e_p}=1\) 由 Hermite–Lindemann 定理强制 \(k=0\)，继而所有 \(e_p=0\)。因此 \(X_1,TX_1\) 在 \(\mathbb C F\) 上代数无关，其中 \(\mathbb C F\) 表示加入全部复常数的域。所考察元素属于 \(\mathbb C F\)，又属于 \(F(X_1)\)，故属于 \(F\)。换回原变量即得结论。

## 对欧拉常数的意义

取 \(a=\gamma\) 需要先作代数性假设。该假设下两种表达若给出同一函数，可完全去掉未平衡的指数因子。交集的常数只有代数数。对任意非零代数数 \(a\) 论证相同，因此这一比较本身没有用上实际的归一化条件 \(N_\gamma(z)=1/z+O(z)\)。
