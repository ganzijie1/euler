# 主和、尾项与同一个关系格

使用[投影比值](gamma_cmf_ratio_zh.md)中的正整数下参数，按 \(A_1\le A_2\le\cdots\) 排序，取
\[
 g=A_2-A_1,\quad N_i=B_i+A_2,\quad N=\min_i N_i,\quad \Delta_l=A_l-A_2 .
\]
这里 \(\Delta_1=-g\)，且 \(N>g\)。下参数最小值至少出现两次。本文把投影比值的既约分母下界统一到
\[
 \log b_n\ \ge\ \left(\frac{\max(N,2g)}{2r}-o(n)\right)\log n .
\]
当 \(2g\ge N\) 时由[尾项证明](gamma_cmf_tail_zh.md)得到。当 \(g=0\) 时由[重根证明](gamma_cmf_repeated_zh.md)将 \(m\) 改为 \(\lfloor\lambda N\rfloor\) 即可，其中 \(\lambda<1/(2r)\)。在最高活动下标 \(i\) 的检验中，只需 \(J(t-i)\) 与该项内的 \(U(t-h),\ h<i\) 互素，因为 \(N_l+i-h>g\)，不同 \(N_l\) 的间距无需大于 \(m\)。

## 完整系数

下面设 \(0<2g<N\)。记
\[
 w(t)=g!W(A_2-t)/W(A_1),\qquad
 Q_j=w(j),\quad P_j=w'(j)+\gamma w(j).
\]
由端点阶数，整数 \(j\) 在 \([0,N]\) 外时两项均为零。设 \(Q,P\) 为以这些数为系数的多项式。\(Q_j=0\) 对 \(j<g\) 成立，且此区间 \(P_j=-g!\kappa t_j\) 沿用[尾项记号](gamma_cmf_tail_zh.md)。在 \(j\ge g\) 时，令 \(u=j-g\)，有
\[
 \frac{Q_j}{j!}=\frac{\prod_i\binom{N_i-g}u}
 {\binom jg\prod_{l\ge2}\binom{\Delta_l+g+u}u},\qquad
 \frac{P_j}{Q_j}=\sum_i H_{N_i-j}-\sum_l H_{\Delta_l+j}.
\]
因此两组系数除以 \(j!\) 后都有 \(e^{O(n)}\) 的高度和统一公分母。系统为
\[
 U(T)=\prod_l(T+\Delta_l),\quad J(T)=\prod_i(N_i-T),\quad
 D=U(\theta)-zJ(\theta),\quad DQ=0,\quad DP=-D'Q.
\]
这是将 \(U(t)w(t)=J(t-1)w(t-1)\) 及其导数逐项代入的结果。\(Y=(1,(\theta^lQ)_{l<r},(\theta^lP)_{l<r})^t\) 的维数为 \(d=2r+1\)。

## 用尾项的零点补足移位计数

取 \(m=\lfloor\lambda N\rfloor\)，使 \(g/N<r\lambda<1/2\)。若存在次数至多 \(m\) 的行关系，写成
\[
 c(z)+\sum_{i=0}^m z^i(u_i(\theta)Q+v_i(\theta)P)=0,
\]
其中 \(u_i,v_i\) 次数小于 \(r\)。令
\[
 R_i(t)=\prod_{h=0}^{i-1}U(t-h)\prod_{h=i+1}^m J(t-h),
 \qquad w_*(t)=w(t)/\prod_{h=1}^mJ(t-h).
\]
由 Gamma 递推，\(w(t-i)=R_i(t)w_*(t)\)。约去可去点后，\(w_*\) 的分母中原先的 \(\Gamma(1+N_l-t)\) 换为 \(\Gamma(1+N_l+m-t)\)。定义
\[
 A=\sum_i(u_i(t-i)R_i+v_i(t-i)R_i'),\qquad
 B=\sum_i v_i(t-i)R_i .
\]
则对 \(m<j\le N+m\) 有
\(A(j)w_*(j)+B(j)(w_*'(j)+\gamma w_*(j))=0\)。
若 \(j<g\)，\(w_*\) 在此有单零，故 \(B(j)=0\)。若 \(j\ge g\)，则 \(A(j)+B(j)c^*_j=0\)，其中调和数式把 \(N_i\) 换为 \(N_i+m\)。

消去 \(c^*\) 的相邻差分式为
\[
 -A(t+1)B(t)+A(t)B(t+1)
 =B(t)B(t+1)\left(-\sum_i\frac1{N_i+m-t}-\sum_l\frac1{t+1+\Delta_l}\right).
\]
清分母时用所有因子的乘积。它在 \(m<j<N+m\) 处均成立。对 \(j+1<g\) 用连续两个 \(B\) 零点，对 \(j=g-1\) 用左侧清分母因子为零且右侧含 \(B(g-1)\)。故次数至多 \(2rm+O_r(1)\) 的恒等式成立。由无穷远处的 \(1/t\) 系数知 \(B=0\)。又 \(A\) 至少有 \(N-\max(0,g-m-1)>rm+r-1\) 个零点，故也为零。按最高活动下标消去各项，得到低次独立性。
## 有两个正权列时的秩

按前篇的基本矩阵，除 \(Y\) 外每个标量解 \(f\) 对应两列函数块 \((f,-f\log z),(0,f)\)，列中还要包含各自的欧拉导数。两个正权列来自 \(f=Q\)，权均为 \(g\)。令 \(p\) 是次数至多 \(m\) 的非零行，\(L=\operatorname{ord}_0 pY\)，\(s\) 为行轨道秩。若 \(L>g+rm+r\)，则
\[
 L\le sm+s(s-1)/2 .
\]

为验证这一点，先看 \(p\) 在 \(P\) 块的分量是否非零。若非零，则 \((0,Q)\) 的输出非零且阶数至多 \(g+rm+r-1\)。实际上对 \(Q/z^g\) 使用[尾项证明](gamma_cmf_tail_zh.md)中的单块系数多项式，平移 \(U,J\) 的自变量 \(g\)，得到次数上界 \(rm+r-1\)，且中心区间长度 \(N-g>rm+r\) 对充分大 \(n\) 成立。另一正权列输出含非零对数项，对数系数是前者的负值。所以两正权列与 \(Y\) 的输出在常数域上线性无关。若 \(P\) 块分量为零，则仅可能剩下一个非零正权列，它的输出仍服从同一阶数界。

把这些列乘以前 \(s\) 个递推行组成的矩阵，得到的非零列是同一个 \(s\) 维系统的解。因此常数域上的独立性保证在形式函数域上仍独立。选最大权基时，可以先选全部非零正权列，接着选 \(Y\)。与[尾项证明](gamma_cmf_tail_zh.md)同样，剥离后的所有极大子式至少消失 \(L\) 阶，故有上述秩界。

## 关系高度

令 \(d=2r+1,\ L_0=\lfloor(d-\epsilon)m\rfloor\)。取固定充分小的 \(\epsilon>0\)。由 \(r\lambda>g/N\) 知 \(L_0>g+rm+r\)。如[等参数行列式估计](gamma_ein_hp_all_a_zh.md)，构造非零行 \(p=\sum i! b_i z^i\)，其中整数系数 \(b_i\) 高度至多 \(e^{O_\epsilon(n)}\)，使 \(L\ge L_0\)。上面秩界迫使行轨道秩满。递推至 \(\epsilon m+O_r(1)\) 次足以在 1 处张成全空间，各行与解列的配对乘统一小公分母后均被 \(L_0!\) 整除。因 \(Y\) 第一项为 1，任意非零整数关系 \(BY(1)=0\) 满足
\[
 \log\|B\|_\infty\ge\log L_0!-(d-1)\log m!
  -O_r(\epsilon m\log n)-O_\epsilon(n).
\]
令 \(\epsilon\to0,\lambda\to1/(2r)\)。由 \(V(X)=P_v(A_2-X)\) 的比值公式
\[
 \frac{[V(\theta)P+V'(\theta)Q](1)}{[V(\theta)Q](1)}
\]
及固定有理投影的收敛性得开头的下界。更一般地，非零整数投影的高度若为 \(H\)，则 \(\max(|a_n|,b_n)H\) 满足相同对数下界，其中 \(a_n/b_n\) 是相应的既约比值且分母非零。
