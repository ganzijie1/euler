# 整系数端点多项式达到相同误差阶

对[端点问题](gamma_cm_endpoint_zh.md)再加 \(c_j\in\mathbb Z\)，最小值仍为 \(\Theta(\log N/N^2)\)。只需给出上界。

## 预留取整余量

取二次幂 \(H=2^h\) 使 \(96H\le N<192H\)。写 \(e_j=x^{j-1}, T_a e_j=e_{aj}\)，令
\[
 B=(h+1)e_H-h e_{2H},\qquad W=10 e_H(1-x).
\]
用空间 \(V\) 表示 \((T_a-I)(e_j-e_H)\) 的实线性包，其中 \(a=2,3,\ H\le j\le32H\)。所有 \(P\in B+V\) 都满足端点和对数条件。令 \(\lambda=\min J(P)\)，约束 \(P\ge W\)。除去 \(e_H\) 后 \(B-W\) 严格为正，因 \(1-x^H\ge1-x\)。最小值存在，因非负多项式的 \(J\) 控制其一范数，固定有限维空间中各范数等价。

存在正测度 \(\nu\) 使
\[
 J(v)=\int(v/e_H)d\nu\quad(v\in V),\qquad
 \lambda=J(B)-\int((B-W)/e_H)d\nu.
\]
事实上在 \(V+\mathbb R(B-W)\) 上令泛函取 \(J(v)+t(J(B)-\lambda)\)。当 \(v+t(B-W)\ge0\) 时在 1 处可见 \(t\ge0\)，若 \(t>0\) 使用 \(B+v/t\) 可行性，若 \(t=0\) 使用 \(J(v)\ge0\)，故为正。除去 \(e_H\) 后使用严格正的序单位 \((B-W)/e_H\) 做保正延拓即可。因该单位至少为 1，\(\nu\) 总质量至多 \(J(B)=O(h/H)\)。

## 两个伸缩

令
\[
 G(z)=\int x^{z-H}d\nu-\int_0^1 x^{z-1} F(x)dx .
\]
在 \(\Re z>H\) 上全纯有界，在整数 \(H\) 处指数零时按常数 1 取值。对 \(a=2,3\)，\(G(aj)-G(j)=b_a\) 在 \(H\le j\le32H\) 恒定。[两伸缩估计](gamma_cm_loglinear_zh.md)中把起始尺度换成 \(2H\)，所需插值中心在 \([2H,16H]\)，圆盘半径 \(H/2\)，所需整数关系均在上述范围。因此
\[
 G(j)=a_0+b\log j+O(e^{-cH}),\quad H\le j\le4H,\qquad b=b_2/\log2.
\]
这里从 \([2H,8H]\) 回到较小下标仅用 \(G(2j)-G(j)=b_2\)。由 \(B\) 的端点和对数条件，
\[
 a_0=-\lambda+10\int(1-x)d\nu+O(h e^{-cH}).
\]
比较 \(H,H+1\) 两项得 \(\int(1-x)d\nu=O(H^{-2})-b\log(1+1/H)\)，指数小误差已吸收。

取[端点测试核](gamma_cm_endpoint_zh.md)中的 \(d=\lfloor\epsilon H\rfloor\)。对 \(P=e_H(1-x)K\)，对偶积分非负，端点为零，\(J(P)=O(H^{-4})\)，对数矩至多 \(-c_1/H^2\)。故 \(b\le O(H^{-2})\)。对 \(P=e_H K\)，有 \(J(P)=O(H^{-2})\)，对数矩 \(L\) 满足 \(\log H\le L\ll\log H\)，前者因 \(K\le1\)。代入得
\[
 \lambda\le O(H^{-2})+b(L-10\log(1+1/H))
 \ll H^{-2}\log H .
\]

## 取整

记 \(m=31H\)。所有 \(e_j-e_H\) 的线性包有一组基
\[
 Q_i=e_H x^{m-i}(1-x)^i,\quad 1\le i\le m .
\]
写最优解为 \(B+\sum_{a,i}u_{a,i}(T_a-I)Q_i\)，把 \(u_{a,i}\) 就近取整。因 \(\sum_i Q_i\le e_H(1-x)\)（提出 \(1-x\) 后用二项式定理），及 \(\sum_i T_a Q_i\le a e_H(1-x)\)，总扰动至多 \((2+1+3+1)e_H(1-x)/2\le W\)。所以所得整系数多项式非负，代价增加 \(O(H^{-2})\)。这一步只保证各系数为整数，调和数线性组合的分母仍可很大。
