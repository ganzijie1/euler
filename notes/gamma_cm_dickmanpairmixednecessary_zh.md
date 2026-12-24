# 有理假设下的一条最优指数限制

设
\[
 T_N=\sum_{j=0}^{N-1}(-1)^j j!,\qquad
 G=\int_1^\infty e^{-t}\frac{dt}{t}.
\]
固定 \(1/2\le\sigma<1\)。若欧拉常数 \(\gamma\) 有理，则对全部非零整数向量 \((u,v,w)\) 满足
\[
 v\equiv T_Nu\pmod{N!},\qquad
 \max(|u|,|v|,|w|)\le (N!)^\sigma ,
\]
有一致下界
\[
 |w+e^{-1}v-G u|\ge (N!)^{1-2\sigma-o(1)}.
\]
特别地，若能以某个固定 \(\epsilon>0\) 无穷多次把误差降低到 \((N!)^{1-2\sigma-\epsilon}\) 以下，就证明了无理性。这里没有给出这种向量。

## 兼顾两个展开的三列

定义 \(\operatorname{Ein}(x)=\sum_{l\ge1}(-1)^{l+1}x^l/(l\,l!)\)。固定有理数 a，写
\[
 L_x(q,p,t)=x t+e^{-x}p-xq(\operatorname{Ein}(x)-a),
 \qquad \widehat F(x)=\sum_{j\ge0}(-1)^j j!x^{-j}.
\]
令 \(\sigma<\tau<1\)，\(J=\lceil\tau N\rceil,\ n=N-J\)，取 \(k=2J-n-\lceil N/\sqrt{\log N}\rceil\)。此时 \(k>J+1\) 对充分大的 N 成立。

在次数不超过 J 的多项式中取 q 和 t，使用 \(x^j/j!\) 基，令 \(p=[q\widehat F]_{\ge0}\)。要求
\[
 p-q\widehat F=O(x^{-n-1})\quad(x\to\infty),\qquad
 L_x(q,p,t)=O(x^k)\quad(x\to0).
\]
如[两端混合插值](gamma_cm_dickmanpairmixedtwo_zh.md)，这些齐次条件可用 \(n+k\) 条高度 \(e^{O_a(N)}\) 的整数线性方程表示。引进 t 只多出一列多项式的系数，零点第 l 次方程乘 \(l!\) 后该项为 l 乘 t 的第 \(l-1\) 个阶乘基系数。未知数 \(2(J+1)\) 多出至少 \(N/\sqrt{\log N}\) 个，抽屉原理给出高度 \(\exp(o(N\log N))\) 的非零整数解。若 q 为零则 p 为零且 \(xt=O(x^k)\)，故 t 也零，矛盾。

## 对数列保证满秩

取
\[
 \mathcal D(q,p,t)=(\theta q+q,\ \theta p-x(p-q),\ \theta t+t-q).
\]
则 \(L_x(\mathcal D R)=\theta L_x(R)\)，形式余项变为 \((\theta-x)(p-q\widehat F)\)。前三行 \(R,\mathcal D R,\mathcal D^2R\) 的行列式非零。相应的三个标量解为
\[
 xq,\quad e^{-x}p-xqE_1(x),\quad x(t-q\log x).
\]
其中 \(E_1(x)=\int_x^\infty e^{-t}dt/t\)。前后两解因对数项而独立，任何非零线性组合在正无穷远均不趋零。中间解指数衰减且不恒零，因 \(\widehat F\) 的阶乘级数不可能是有理函数的无穷远展开。由解析函数 Wronski 判据及可逆换列得到所需非零性。

零点用 \(L_x\) 替换第二列，行列式消失阶至少 k。无穷远用形式余项替换第二列，次数至多 \(2J-n+1\)。故 1 处重数为 \(o(N)\)。逐行提升后，可在 \(o(N)\) 阶内选三行取值独立。乘 \(J!\) 后这些行为整数，且有
\[
 \|R_i(1)\|\le J!\exp(o(N\log N)),\qquad
 |L_1(R_i(1))|\le (J!/k!)\exp(o(N\log N)),\qquad
 p_i(1)-T_N q_i(1)\in J!n!\mathbb Z.
\]
最后一式须核对截断长度。负次形式余项在所有素数处均有 \(J!n!\) 因子，代入 1 后可将 \(\widehat F(1)\) 换为 \(T_N\)，因为 \(J!n!\mid N!\)。前两式的系数估计与两端混合插值相同。

## 比较

若 \(a=\gamma\) 是有理数，则 \(\operatorname{Ein}(1)-a=G\)。加入给定整数行与所构造三行中两行得到非零整数行列式。第二列减 \(T_N\) 乘第一列给出绝对值下界 \(J!n!\)。实处将第三列换成 \(L_1\) 后，绝对值至多
\[
 (J!)^2\exp(o(N\log N))\left(|w+e^{-1}v-G u|+(N!)^\sigma/k!\right).
\]
第二项的总贡献对数除以 \(\log(N!)\) 为 \(1+\sigma-\tau+o(1)<1\)。于是实误差至少为 \((N!)^{1-2\tau-o(1)}\)。令 \(\tau\downarrow\sigma\) 得证。

更一般地，对任一固定有理数 a，该论证无条件给出 \(G\) 替换成 \(\operatorname{Ein}(1)-a\) 时的下界。对 \(\sigma>1/2\)，指数由体积估计可达。满足同余的格余体积为 \(N!\)，对 \(|u|,|v|\le c(N!)^\sigma\) 和 \(|w+e^{-1}v-G u|\le C(N!)^{1-2\sigma}\) 使用 Minkowski 定理，先选 c 足够小保证 w 的界，再选 C 足够大即可。

## 有限检查

[三阶行列式的有理数复算](verify_gamma_dickmanpairmixednecessary.py) 覆盖 144 组参数。[最短向量检查](verify_gamma_dickmanpairmixedmin.py) 取 \(N=12,16,\ldots,132\)，\(t=6,7,8,9\)，
\(H=2^{\lfloor t(1+\lfloor\log_2(N!)\rfloor)/10\rfloor}\)。
在上述同余下，对非零整数向量计算
\[
 \left(\frac{u^2+v^2}{H^2}+
 \frac{H^4}{(N!)^2}(w+e^{-1}v-G u)^2\right)^{1/2}.
\]
124 组最小值全部大于 0.145。最小的约 0.145071，出现在 \(N=116,t=6\)。固定有限范围不能判断渐近指数。

具体地，乘 \(K H,\ K=(N!)^2\) 后，把末坐标中乘 u 和 v 的两个系数各舍入到相差小于 2 的整数。若原归一化长度为 b，舍入后的长度至多 \(K H b+3Hb\)。用整数格约化提供首个候选，再按逆矩阵的列绝对值和限制各组合系数，穷举全部可能更短的向量，用实球算术检验下界。

