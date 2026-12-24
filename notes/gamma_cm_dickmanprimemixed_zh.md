# 同时变动两个尺度的对数

仍用[阶梯核的截断](gamma_cm_dickmanbesseldiscrete_zh.md)。固定所有求和上界，把有限多个素数对数 \(\log r\) 变成 \(\log r+t_r\)。记 \(a=t_p,\ b=t_l,\ M=\sum_r t_r/(r-1)\)，未涉及的坐标取 0。所得 \(J_N(t)\) 是二次多项式，其一次部分由[素数方向](gamma_cm_dickmandiscretejet_zh.md)给出。二次齐次部分为
\[
 ab\log N+ab(\gamma+P+L)+\tfrac12(a^2L+b^2P)-(aL+bP)M+o(1)
\]
且误差在固定有限维紧集上一致趋零。故两个尺度的混合偏导产生对数发散。

## 逐项验证

令 \(\tau(j)=\sum_r t_r v_r(j)\)，则
\[
 \sum_{j\le X}\frac{\tau(j)}j=M\log X+C_t+o(1),\qquad
 \sum_{j\le X}\frac{\tau(j)^2}j=M_2\log X+C'_t+o(1).
\]
事实上将每个赋值展开为素数幂整除指示函数，二次项由两素数幂的最小公倍数给出。即使乘该公倍数的对数，按其倒数计权的级数仍绝对收敛，故可用 \(H_{\lfloor X/d\rfloor}=\log(X/d)+\gamma+O(d/X)\) 逐项取极限。

在 \(\sum_c c_{\rm sign}\sum_{j\le cN}(\tau(c)-\tau(j))^2/(2j)\) 中，c 依次为 \(1,p,l,pl\)，符号为 \(+,-,-,+\)。只含 j 的项极限为零，交叉项给出 \(-(aL+bP)M\)。只含 c 的项由调和数直接代入即得。截断下端的 \(\tau(N)^2 D(1/N)\) 趋于零。

## 与 Euler 因子比较

若先变动无穷 Dirichlet 级数中的指数，再取 Laurent 系数，得到
\[
 (P+a)(L+b)\left(\gamma-M+\tfrac12(P+a+L+b)\right).
\]
它的二次部分恰好是上面除去 \(ab\log N\) 后的有限项，三次部分为 \(ab((a+b)/2-M)\)。固定截断点的多项式没有这个三次项。若固定两个尺度的对数，则全部有限支撑方向同时变化时，上述偏差消失，归一后的极限为 \(\gamma-M\)。
