# 引入自由平移参数的三阶分级逼近

受 [Fischler–Rivoal 的分级 Padé 方法](https://www.imo.universite-paris-saclay.fr/~stephane.fischler/muegaledeux.pdf)及 [Chudnovsky–Fischler–Rivoal 的多变量版本](https://hexagonmath.org/pdf/2612.00136v1#page=1)启发，下文直接构造适用于移动二进点和有理平移的辅助行。这里不用固定实点的无理性度量结论。

沿用[三个齐次坐标和三个导数修正坐标](gamma_cubic_bessel_reduced_zh.md)，只取 \(K=1\)，故
\[
 \theta U=T U,\quad \theta V=T V+U,\quad
 T=\begin{pmatrix}0&1&0\\0&0&1\\z&0&0\end{pmatrix}.
\]
令 \(x=2^\ell,\ N=4x\)，\(U_N,V_N\) 在 \(z=x^3\) 截到 \(N\)。取整数 \(a,b\) 不全为零，\(\log\max(|a|,|b|)=O(x)\)，且 \(b\ne0\)。若非零三元整数行 \(R\) 满足
\[
 v_2(R(bV_N-aU_N))\ge3N\ell-O(x),
\]
则
\[
 \log\|R\|_\infty\ge (4-o(1))x\log x.
\]
这把六维估计中的主项系数二提高到四。以下为尚待独立复核的推导。

## 多项式参数

固定整数 \(D\ge1\)，置 \(s_D=3(D+1)/(D+2)\)，\(m=\lfloor N/s_D\rfloor,\ \eta=1/\sqrt{\log x}\)，\(L=\lfloor(s_D-\eta)m\rfloor\)。引入自由变量 \(t\)，求非零三元行
\[
 p(z,t)=\sum_{j=0}^m(m!/j!)^3p_j(t)z^j,\qquad
 \deg p_j\le D,\qquad p(z,t)(V-tU)=O(z^L)
\]
作为 \(t\) 的多项式逐系数成立。未知数 \(3(D+1)(m+1)\)，条件至多 \((D+2)L\)。与[张量系统](gamma_cubic_bessel_tensor_zh.md)相同，清分母后的整数矩阵系数对数高度为 \(O_D(m)\)。故可取 \(p_j\) 为整系数，系数对数高度为 \(O_D(m/\eta)\)。

令 \(p_0=p,\ p_{i+1}=(\theta+\partial_t)p_i+p_iT\)。因
\[
 (\theta+\partial_t)(V-tU)=T(V-tU),
\]
所有行都保留同一消失阶。将 \(p_i\) 在 \(t\) 上的各次系数展开成长度 \(3(D+1)\) 的行。

## 为何高阶消失强迫满秩

记实际 \(t\) 次数为 \(d\le D\)。取 \(T\) 的基本解矩阵 \(Y\)，\(l=\log z\)。在含 \(l\) 的微分域中，长度 \(3(d+1)\) 的行与三个分量的 \(t\) 多项式一一对应。变换 \(p(z,t)\mapsto p(z,t+l)Y(z)\) 可逆，且将上述递推变成逐分量 \(\theta\) 求导。

变换后的 \(3(d+1)\) 个函数在常数域上线性无关。事实上假如有常数列 \(c_0,\ldots,c_d\) 给出系数间的关系，取最小的 \(j\) 使 \(c_j\ne0\)。在 \(l\) 的次数 \(d-j\) 处得到
\[
 \binom dj [t^d]p(z,t)\,Y(z)c_j=0 .
\]
这里使用[微分 Galois 群计算](gamma_ein_hp_tensor_sl3_zh.md)，即 \(\log z\) 超越于基本矩阵生成的域，并且基本矩阵的右侧群为 \(SL_3\)。前者由联合群到加法群的投影满射、\(SL_3\) 完美性得出。后者使非零 \(c_j\) 的轨道张成全部列，故上述等式不可能。由 Wronskian 判据，前 \(k=3(d+1)\) 个展开行的行列式 \(\mathcal W\ne0\)。

每个展开行与 \(V-tU\) 的乘积在 \(t\) 的 \(0,\ldots,d+1\) 次给出 \(d+2\) 个线性泛函。在 \(z=0\) 时，\(U(0)=(1,0,0)^t,\ V(0)=(0,-1,0)^t\)，这 \(d+2\) 个泛函独立。因此它们可补全为在零点可逆的解析列变换。对应的 \(d+2\) 列均被 \(z^L\) 整除，故
\[
 (d+2)L\le \operatorname{ord}_0\mathcal W\le km+k(k-1)/2.
\]
因 \(s_d\) 严格递增，对充分大 \(x\) 必有 \(d=D\)。并且 \(\mathcal W\) 在任意非零点的零阶至多 \(o_D(m)\)。

## 代入与行列式

与前文相同，按非零点处的消失阶求导，展开行在 \(z=x^3\) 取值后至多需要 \(o_D(m)\) 阶递推即可张成全部 \(3(D+1)\) 维行空间。取 \(t=a/b\) 仍能张成三维，乘 \(b^D\) 后为整数行。每个行坐标绝对值至多
\[
 x^{3m}\exp(o_D(x\log x)).
\]
这是因为递推次数为 \(o_D(m)\)，每步的加权范数至多放大 \(O_D(x^3+m+i)\)，有理参数只使对数高度增加 \(O_D(x)\)。每个整数行与 \(bV_N-aU_N\) 的内积赋值至少 \(3L\ell-O(x)\)。

列 \(U_N,V_N\) 的前两坐标构成的二阶行列式为二进单位，因为模二时只有零次项留下。因此 \(bV_N-aU_N\) 至少有一个坐标的二进赋值为 \(\min(v_2(a),v_2(b))=O(x)\)。取两个整数行配上 \(R\) 构成非零行列式。将对应坐标列换成与 \(bV_N-aU_N\) 的内积，再比较大小，得
\[
 \log\|R\|_\infty\ge (3L-6m)\log x-o_D(x\log x)
 =\left(1-\frac2{D+1}-o_D(1)\right)N\log x.
\]
对任意固定 \(D\) 成立，先令 \(x\) 趋于无穷再令 \(D\) 增大，即得结论。

## 对同一多项式的影响

令 \(P\) 为次数 \(d_0\le4x\) 的整值多项式，在 \(0,\ldots,4x\) 上绝对值至多 \(e^{O(x)}\)。若 \(S(P,0)\ne0\)，且
\[
 3R_P=\frac{S(-P',3P)}{S(P,0)}=\frac ab
\]
的分子分母至多指数大，则要么 \(P=\mathcal D V_*\)，要么 \(d_0\ge(4-o(1))x\)。

确实，把 \(d_0!P=\mathcal D V_*+P_0\) 约化，\(P_0\) 次数至多二，允许重新命名 \(V_*\)。由 \((\mathcal D V_*)'=\mathcal D(V_*')+3t^2 V_*\)，导数修正恰使望远镜部分只贡献端点。于是 \(P_0\) 的系数行 \(R\) 满足上文的二进条件。由[加权系数估计](gamma_cubic_bessel_poly_zh.md)，其高度至多 \(x^{d_0} e^{O(x)}\)。代入即得所需次数下界。
