# 三列系统的加权高度与相邻长度

设 \(F=n!\)，沿用[最短关系指数](gamma_hp_half_zh.md)中的假设。若非零整数关系
\(xU+yV+z=0\) 有 \(|z|\le F^{v+o(1)},\ 1/2\le v<1\)，则
\[
 H=\max(|x|,|y|)\ge F^{1-v-o(1)} .
\]

## 不等次数

取 \(v<\nu<1\)，\(r\ge2\) 固定，\(q=r+1\)，令
\[
 0<\lambda<\min(\nu,q(1-\nu)/(r-1)),\quad
 m_0=\lfloor\nu n\rfloor,\quad m=\lfloor\lambda n\rfloor,\quad
 L=\lfloor m_0+2rm/q-\delta n\rfloor.
\]
辅助三列中 \(A\) 次数上限为 \(m_0\)，\(B,C\) 为 \(m\)。取 \(\delta\) 固定充分小，则 \(L\le n+m\)。[插值消失阶](gamma_hp_krylov_zh.md)中取节点 \(j=m_0+1+x\)，
\[
 l=L-m_0-1,\quad k=2m+2-l,\quad n'=n+m-m_0 .
\]
对角矩阵中的 \(H_{n-1-x},H_{m+1+x}\) 分别换为 \(H_{n'-1-x},H_{m_0+1+x}\)。差分证明中相邻系数的 \(1/x\) 项不变。仍有 \(l>(r-1)k+\Omega(n),\ n'>rk+\Omega(n)\)，所以最高参数项非零。

递推后 \(B,C\) 的更新不涉及 \(A\)，故各自次数的增加至多为递推步数。在轨道秩为 \(d\) 时，满阶子式次数上界变为 \(q m_0+(d-q)m+d(d-1)/2\)。同前得到满秩，至多 \(q\delta n+O_r(1)\) 步即可在 1 取到所需行。行列式给出
\[
 F^{\nu+2r\lambda/q-\delta-o(1)}
 \le F^{4q\delta+o(1)}(F^{v+2\lambda}+H F^{\nu+\lambda}).
\]
先取 \(\nu\) 固定，再取任意 \(\lambda<1-\nu\)，取 \(r\) 足够大及 \(\delta\) 足够小，使
\(2\lambda/q+(1+4q)\delta<\nu-v\)，从而第一项可以忽略。依次令 \(\delta\downarrow0,\ r\to\infty,\lambda\uparrow1-\nu,\nu\downarrow v\)，得到结论。
## 推论

每个最短关系的前两坐标最大范数均为 \(F^{1/2+o(1)}\)。由[两坐标反解](gamma_hp_uniform_window_zh.md)，对应的 \(D'=xq_n+yn^2q_{n-1}\) 满足 \(|D'|=F^{3/2+o(1)}\)。由[尾项的上、下界](gamma_hp_tail_linear_zh.md)，
\[
 F^{-5/2-o(1)}\le |X_c-E'/D'|\le F^{-1+o(1)}.
\]
所以最短关系发生变化的区间倍数可降至任意 \(\lambda>5/2\)。[变化候选的一致估计](gamma_hp_uniform_window_zh.md)也适用于该范围。

在[各素数处的同时逼近](gamma_hp_adelic_zh.md)中，同样的论证将 \(d\ge1+\min(w,1)/4\) 提高至
\[
 d\ge1+\min(w,1)/2.
\]
确实令 \(u=\min(w,1)\)，若 \(d<1+u/2\)，则 \(v=d-u<1\)。当 \(v<1/2\) 时全部坐标违反主项下界，否则由加权估计得到 \(d-1\ge1-d+u\)，矛盾。故当 \(b=F^{1+o(1)}\) 且误差至多 \(b^{-2}\) 时，\(C_n(a,b)\le F^{3/2+o(1)}\)。
