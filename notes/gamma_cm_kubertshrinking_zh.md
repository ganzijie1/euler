# 缩小区间上的斜率误差

设 \(Q=\operatorname{lcm}(1,\ldots,T)\)，允许每层选不同的复值奇函数 \(f_T\)，定义于 \((Q^{-1}\mathbb Z)/\mathbb Z\)。要求对 \(dq\mid Q\) 有
\[
 f_T(j/q)=\sum_{i=0}^{d-1}f_T((j/q+i)/d),\qquad
 Q^{-1}\sum_{j\bmod Q}|f_T(j/Q)|\le Q^B
\]
其中 \(B>0\) 固定。令 \(r=r_T\to0\)，满足
\[
 r\log T/\log\log T\longrightarrow\infty .
\]
给定 \(b\in\mathbb C\)，在上述所有函数中取下确界，有
\[
 \inf_{f_T}\ \max_{0<j\le rQ}
 \frac{|f_T(j/Q)-bj/Q|}{r}=\frac{|b|}2+o(1),\qquad
 \inf_{f_T}\ \max_{0<j\le rQ}
 \frac{|f_T(j/Q)-bj/Q|}{j/Q}=|b|+o(1).
\]
因而在这种增长限制下，非零斜率不能在整段网格上达到一致相对误差小于 1。绝对误差的上界取 \(f_T(x)=br(1/2-\{x\})\)，整数处置零。相对误差上界取零函数。

## 缩放测试函数

固定 \(0<u<v<1\)。选一个非负、偶、积分为 1 的光滑函数 \(\phi\)，支撑在 \((-\delta,\delta)\)，其中 \(3\delta<\min(u,1-v)\)。对 \(w=u,v\) 均从 \(r^{-1}\phi(x/r-w)\) 出发，以下在圆周上卷积。置 \(X=\lceil CT/r\rceil\)，常数 \(C\) 稍后确定。对最小的严格大于 \(T\) 的各素数幂 \(p^{a_p}\)（每个素数取一个）若不超过 \(X\)，就卷积宽度 \(1/p^{a_p}\) 的中心均匀概率测度。总宽度
\[
 \le\pi(T)/T+\sum_{T<p\le X}1/p
 =O((1+\log(X/T))/\log T)=o(r),
\]
其中对二进区间用 \(\pi(t)\ll t/\log t\)。再卷积 \(\lfloor\delta r X\rfloor\) 次宽度 \(1/X\) 的中心均匀概率测度。所得 \(g_w\) 支撑在 \((0,r)\)，积分 1，一次矩 \(wr\)，总变差 \(O(1/r)\)。

还需留出一部分小素数幂用于平均。置 \(Y=\lfloor\log^2 T\rfloor\)，对每个 \(p\le Y\) 令 \(e_p=\lfloor(\log T)/(2\log p)\rfloor\)，\(D=\prod_{p\le Y}p^{e_p}\)。对这些素数再各卷积一次宽度 \(p^{-e_p-1}\) 的中心均匀概率测度，总宽度至多 \(Y/\sqrt T=o(r)\)。上面的支撑、积分、一次矩与变差估计仍成立。

记 \(G_{w,k}=\widehat g_w(-k)-\widehat g_w(k)\)，傅里叶变换用负号。置 \(J=\{1\le k\le X:k\mid Q/D\}\)。因 \(2e_p\le v_p(Q)\)，所有 \(1\le k\le X,\ k\notin J\) 的系数消失，且
\[
 \sum_{k>X}|G_{w,k}|\ll r^{-1}\pi^{-\lfloor\delta rX\rfloor},\qquad
 \sum_{k\ge1}|G_{w,k}|/k=O(1).
\]
前一式用初始光滑函数的傅里叶绝对和及最后一组乘子，后一式在 \(k\le1/r\) 用正弦差 \(O(kr)\)，其后用 \(O((kr)^{-2})\)。由锯齿函数的傅里叶级数，
\[
 S_w=\sum_{k\in J}G_{w,k}/k
 =2\pi i(1/2-wr)+o(r).
\]

## 交换与误差

置 \(a_k(q)=q^{-1}\sum_{j\bmod q} f_T(j/q)e^{-2\pi i k j/q}\)，并记
\[
 I_w(m)=\frac{m}{Q}\sum_{j\bmod Q/m}g_w(jm/Q) f_T(jm/Q).
\]
对 \(d\mid D,\ l\in J\) 有 \(I_w(dl)=\sum_{k\in J}G_{w,k}a_k(Q/(dl))+o(r)\)，因为被删尾项至多 \(O(DXQ^B r^{-1}\pi^{-\lfloor\delta rX\rfloor})\)，且 \(\log D=O(Y\log T)=o(T)\)，取足够大固定 \(C\) 即可。对模数 \(Q/d\) 用[精确交换式](gamma_cm_kubertunsquare_zh.md)得
\[
 \sum_{l\in J}\frac{G_{v,l}}l I_u(dl)
 =\sum_{l\in J}\frac{G_{u,l}}l I_v(dl)+o(r).
\]
## 对约数平均

只需考虑相应归一化误差有界的候选，因此在 \((0,r)\) 内有 \(|f_T|\ll r\)。由于网格步长至多 \(DX/Q\)，变差估计给出 \(g_w\) 的网格平均为 \(1+o(1)\)，\(xg_w\) 的网格平均为 \(wr+o(r)\)，故 \(I_w(dl)=O(r)\) 一致成立。

让 \(d\) 在 \(D\) 的约数中等概率选取，记 \(J_w=\mathbb E I_w(d)\)。当 \(l\le Y\) 时，\(dl\) 与 \(d\) 两种分布的总变差距离至多
\[
 \sum_{p\mid l}\frac{v_p(l)}{e_p+1}\le\frac{2\log Y}{\log T}=o(1).
\]
这是将各素数处的均匀指数区间平移所得。故 \(\mathbb E I_w(dl)=J_w+o(r)\)。其余 \(l>Y\) 的权重绝对值之和为 \(O((Yr)^{-2})=o(1)\)。平均交换式于是给出
\[
 S_vJ_u=S_uJ_v+o(r),\qquad J_u-J_v=o(r).
\]
若第一种误差为 \(E\)，由非负测试函数得 \(|J_w-bwr|\le Er+o(r)\)，所以 \(2E\ge |b|(v-u)-o(1)\)。若第二种误差为 \(E'\)，则 \(|J_w-bwr|\le E'wr+o(r)\)，从而 \((v+u)E'\ge |b|(v-u)-o(1)\)。先取下极限，再令 \(u\downarrow0,\ v\uparrow1\)，两式皆证。

## 两点差与截距

设在同一网格 \(0<x\le r\) 上有
\[
 \max_{x,y}|f_T(x)-f_T(y)-b(x-y)|=o(r).
\]
取任一网格点 \(y_T\)，令 \(c_T=f_T(y_T)-by_T\)。则 \(f_T(x)=c_T+bx+o(r)\) 一致成立。因区间占比为 \(r+O(1/Q)\)，平均增长上界给出 \(|c_T|=O(Q^B/r+1)\)。减去 \(c_T(1-2\{x\})\)（整数处取零）后，增长仍为多项式，且在该区间内得到 \((b+2c_T)x+o(r)\)。若 \(|b+2c_T|\) 沿子列离零有正距离，就除以这个复系数，违反第一种误差下界。故
\[
 c_T\to-b/2,\qquad f_T(x)=2c_T(1/2-x)+o(r).
\]
这里不能将 \(c_T\to-b/2\) 自动加强成 \(c_T=-b/2+o(r)\)，例如 \(c_T=-b/2+\sqrt r\) 的锯齿函数满足同一差分条件。

## 与欧拉常数的关系

对指数导子，取 \(f_T(x)=\partial\log\Gamma(x)\) 在非整数有理点的值，整数处置零。[乘法与反射公式](gamma_cm_kubert_zh.md)给出所需的分布关系。如果期望在这些网格上有 \(f_T(x)=-x\partial\gamma+o(x)\) 一致成立，并且单层平均有多项式增长，则必有 \(\partial\gamma=0\)。这里的增长限制是额外假设。

若只要求两点差对 \(b=-\partial\gamma\) 符合上述误差，则网格上必有 \(f_T(x)\to\partial\gamma/2\) 一致成立。代入[条件性导子](gamma_cm_kubertslope_zh.md) \(f_T(x)=1/2-x\) 时，斜率条件仍等价于 \(\partial\gamma=1\)。该条件没有由有理点的乘法关系推出。
