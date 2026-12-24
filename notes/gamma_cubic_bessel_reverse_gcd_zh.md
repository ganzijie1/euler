# 三阶截断的反向展开与阶乘公因子

令 \(N=4x\)，\(x\) 为正整数。用 \(U=(A,\theta A,\theta^2 A)^t\)，其中 \(A=\sum_{j=0}^N z^j/(j!)^3\)，\(E=z^N/(N!)^3\)。写 \(T\) 为[伴随矩阵](gamma_cubic_bessel_reduced_zh.md)，其第三行是 \((z,0,0)\)。则
\[
 \theta U=TU-ze_2 E,\qquad \theta E=NE,\quad e_2=(0,0,1)^t .
\]
以下研究推导要证明
\[
 \log\gcd((N!)^3 A(x^3),(N!)^3)=o(N\log N).
\]

## 反向的辅助式

令 \(w=1/z\)，引入三维行变量 \(t\)，置
\[
 Y=tU/E=\sum_{i=0}^N\left(\frac{N!}{(N-i)!}\right)^3
 (t_0+(N-i)t_1+(N-i)^2t_2)w^i .
\]
使用 \(\partial=w\theta=-w^2d/dw\)，定义
\[
 \mathcal D=\partial-w(tT)\partial_t+(-t_2-Nwy)\partial_y .
\]
这保证对 \(y=Y\) 代入前后微分一致。取固定充分大的 \(D\)，令 \(P=\sum_{i=0}^D p_i(w,t)y^i\) 关于 \(t,y\) 齐次 \(D\) 次。各 \(p_i\) 的 \(w\) 次数至多 \(m\)。令
\[
 k=\binom{D+3}3,\quad h=\binom{D+2}2,\quad
 m=\lfloor Nh/k\rfloor,\quad L=\lfloor(k/h-1/\sqrt{\log N})m\rfloor .
\]
可取非零整数行 \(P\) 使 \(P(w,t,Y)=O(w^L)\)，各 \(w^i\) 的系数是 \((i!)^3\) 乘 \(\exp(o_D(N\log N))\) 以内的整数。因为 \(Y\) 中的系数除以 \((i!)^3\) 只含 \(\binom Ni^3\) 及多项式因子。与[多幂次构造](gamma_ein_hp_power_gcd_zh.md)相同，令 \(H=\operatorname{lcm}(1,\ldots,(D+1)N)\)，第 \(j\) 次方程乘 \(H^{3D}/(j!)^3\) 后为大小 \(\exp(O_D(N))\) 的整数。用 \(k(m+1)\) 个未知数对 \(hL\) 个条件施行抽屉论证即可。

## 满秩与公因子

令 \(e=\deg_yP\)，取 \(\theta Z=TZ\) 的基本矩阵。代换
\[
 t'=tZ^{-1},\qquad y'=t'U/E+w^N y .
\]
有 \(\partial t'=-wt'T,\ \partial y'=-t'_2-Nwy'\)。因此递推变为对代换后的系数逐项应用 \(\partial\)。按 \(y^j\) 分组，每组是 \(t\) 的齐次 \(D-j\) 次式。对每个 \(0\le j\le e\)，该组非零。否则 \(\partial_y^jP\) 被 \(y-Y\) 整除，但 \(y-Y\) 的 \(w\) 次数为 \(N>m\)，而除式首项关于 \(y\) 为 1，所以整除在多项式环内成立，矛盾。

由[三阶系统的微分 Galois 群](gamma_ein_hp_tensor_sl3_zh.md)，各组属两两不同的 \(SL_3\) 不可约对称幂表示，所以各组系数合在一起在复常数域上线性无关。确实若有常数关系，则该关系消去整个群轨道。其线性张成在各不可约分量上投影非零，故为全空间。由 Wronskian 判据，前 \(k_e=\sum_{j=0}^e\binom{D-j+2}2\) 行满秩。用输出替换第零块的 \(h\) 列，得
\[
 hL\le k_e m+O_D(1).
\]
因此 \(e=D\)，行列式在 \(w=x^{-3}\) 处的阶数为 \(o_D(N)\) 以内。故编号至多 \(o_D(N)\) 的递推行在该点满秩。

取 \(t=(1,0,0)\)，选第零块不消失的一行，第 \(i\) 行整体乘 \(x^{3(m+i)}\) 后为整数系数多项式 \(P_*(y)\)，高度至多 \(\exp(3m\log x+o_D(N\log N))\)。这由系数权 \((j!)^3\le O(1)^N x^{3j}\) 及每步递推至多放大 \(O_D(N+x^3)\) 倍得到。对每个 \(p\nmid x\)，由原消失条件及卷积整性，
\[
 v_p(H^{3D}P_*(Y))\ge 3v_p(L!),\qquad Y=(N!)^3 A(x^3)/x^{3N}.
\]
所以 \(\gcd((N!)^3 A(x^3),(L!)^3)\) 中与 \(x\) 互素的部分整除 \(H^{3D}P_*(0)\ne0\)。在 \(p\mid x\) 处所能损失至多 \(\exp(O(N\log\log N))\)，由[单尺度估计](gamma_cubic_bessel_den_zh.md)。又 \(\log(N!/L!)=o_D(N\log N)\)。除以 \(N\log N\) 后上极限至多 \(3h/k\)，令 \(D\) 趋于无穷得证。
