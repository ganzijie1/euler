# 两端都指定消失阶的有理步长

在[混合除法](gamma_mixed_division_zh.md)中若 \(Q(1)=b\) 且 \(P=Q'-Q\) 在 1 至少消失 \(v\) 阶，则 \(Q^{(i)}(1)=b\) 对 \(0\le i\le v\) 成立。特别地 \(v!\mid b\)。两组相同端值的解相减以后，若还要求 \(x^u\mid Q\)，则差为 \(Q=x^u(1-x)^{v+1}R\)。记 \(\deg R\le t,\ t\ge s\)。低 \(s\) 次正交条件变为
\[
 \int_0^1 x^u(1-x)^{v+i}R(x)\,dx=0,\qquad 1\le i\le s .
\]
要求的齐次变化步长由 \(i=0\) 的积分 \(C\) 决定。

## 子式公式

设 \(J=\{u,\ldots,u+t\},\ L=v+s+1\)。对任一 \(p\) 定义
\[
 E_p(k)=\max_{\substack{S\subset J\\|S|=k}}
 \left(\sum_{j\in S}\sum_{r=1}^L v_p(j+r)
 -\sum_{j<l,\ j,l\in S}v_p(l-j)\right).
\]
则全部 \(C\) 组成 \(D^{-1}\mathbb Z\)，其中
\[
 v_p(D)=E_p(s+1)-E_p(s)-v_p(v!).
\]
确实，矩阵为 \(B_{ij}=(v+i)!/\prod_{r=1}^{v+i+1}(j+r)\)。考察其全部行及去掉首行后的两个矩阵。对各列提出 \(\prod_{r=1}^L(j+r)^{-1}\)，对各行提出 \((v+i)!\)，余下为连续降次首一多项式的取值。故任一满行子式的剩余因子恰为带符号的 Vandermonde 行列式。

列生成格的余体积等于满行子式的有理最大公约数，可清分母后用 Smith 标准形证明。投影掉第一坐标后，余体积之比就是投影核的一维步长，这是因为可提升投影格的一组基，再添加核的生成元为原格的基。故逐素数取赋值得到公式。

## 不需要枚举子式的公式

取 \(b=L,\ N=t+1\)，此处 \(b\) 仅表示区间长度。由[逐层同时最优化](gamma_mixed_beta_sort_zh.md)，\(E_p(k)\) 中的每个 \(p^a\) 层可独立取最大值。于是 \(E_p(s+1)-E_p(s)\) 等于各层的第 \(s+1\) 项之和。记 \(m=p^a\)，则 \(d=v\)，由单层公式
\[
 v_p(D)=\sum_{a\ge1}
 \mathbf1\left\{
 \max\left(\left\lfloor\frac{t+1+v}m\right\rfloor-\left\lfloor\frac{s}m\right\rfloor,
 \left\lfloor\frac{u+t+1+v}m\right\rfloor-\left\lfloor\frac{u+s}m\right\rfloor\right)
 >\left\lfloor\frac vm\right\rfloor\right\}.
\]
其中使用了 \(v_p(v!)=\sum\lfloor v/p^a\rfloor\)。特别地 \(v=0\) 时恢复[两个区间](gamma_mixed_window_zh.md)的结果。

## 用单个次数的多项式生成全部步长

记 \(D_j\) 为将 \(s,t\) 同时换成 \(j\) 得到的分母。则
\[
 D=\operatorname{lcm}_{s\le j\le t}D_j .
\]
事实上对 \(m=p^a\)，上述指示函数为 1，当且仅当有某个 \(j\in[s,t]\) 使 \(j\) 或 \(u+j\) 模 \(m\) 落在末尾 \(1+(v\bmod m)\) 个剩余类中。这可由对长度 \(v+1\) 的滑动区间内的倍数计数得到。若含有至少 \(\lfloor v/m\rfloor+1\) 个倍数，则从首个到最后一个至少相距 \(m\lfloor v/m\rfloor\)，故一个长度 \(v+1\) 的子区间就能包含所需个数。

对固定 \(p\)，从最大有效层向下检查。若每个 \(j\) 都符合，则此层不加限制。遇到部分符合时，选一个符合区间的边界点，使 \(j\) 或 \(u+j\) 同余于 \(-1\) 或 \(-v-1\bmod m\)。这样的点存在，因为整个 \([s,t]\) 中有不符合者。该点自动符合全部更低层。故存在同一个 \(j\) 贡献全部有效层。

具体取
\[
 R_j=\frac{(-1)^j}{j!\,x^u(1-x)^{v+1}}
 \left(\frac d{dx}\right)^j[x^{u+j}(1-x)^{v+1+j}].
\]
它为 Jacobi 多项式。分部积分得所需正交性以及 \(C=\mathrm B(u+j+1,v+1)\)。Leibniz 展开在整基 \(x^{j-i}(1-x)^i\) 上的系数绝对值为
\(\binom{j+u}{i}\binom{j+v+1}{j-i}\)。这组基与普通幂基之间是对角线为 1 的三角变换。若上述系数的最大公约数为 \(g_j\)，用 \(R_j/g_j\) 就得到本原解。在 \(s=t=j\) 时有理解空间一维，故
\[
 D_j=(u+j+v+1)\binom{u+j+v}v g_j.
\]
用各 \(R_j/g_j\) 的整数线性组合即能产生最小步长。见[独立核验](verify_gamma_mixed_beta.py)。

