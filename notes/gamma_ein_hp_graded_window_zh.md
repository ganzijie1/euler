# 三倍区间的整数关系判据

沿用[候选误差的分级估计](gamma_ein_hp_graded_shift_zh.md)。若 \(c=a/b\in[0,1]\)，\(\log b=o(n\log n)\)，取任意最短整数关系
\[
 x U_n+y V_n+w=0,\qquad
 (U_n,V_n)^t=V(1)-cU(1).
\]
则前两个系数本身就满足
\[
 \log\max(|x|,|y|)=(1/2+o(1))n\log n.
\]

## 分配两个次数

固定 \(0<\alpha<1/2,\ \alpha<\beta<1-\alpha\)。令前文 \(p\) 关于 \(z\) 次数至多 \(m=\lfloor\alpha n\rfloor\)，\(r\) 的次数至多 \(M=\lfloor\beta n\rfloor\)。若 \(p_*\ne0\) 是一个关于 \(z\) 次数至多 \(m\) 的二元多项式行，则 \(\deg(p_*U)>M\)。否则归一化的次数至多 \(2m+1\) 的非零多项式在 \(M+1,\ldots,n+m\) 的 \(n+m-M>2m+1\) 个点全为零。

固定 \(D\)，取
\[
 L=\left\lfloor M+\frac{2(D+1)}{D+2}m-n/\sqrt{\log n}\right\rfloor .
\]
取 \(D\) 足够大使 \(L>2m+1\)。未知数有 \(2(D+1)(m+1)+(D+2)(M+1)\) 个，原抽屉估计仍适用。前文最高次系数、平移和 Wronskian 的证明保持有效。第 \(i\) 次递推后两块次数至多 \(m+i,M+i\)，因为第二块只额外接收第一块的系数。故对实际次数 \(d\) 有
\[
 (d+2)L\le 2(d+1)m+(d+2)M+O_D(1).
\]
仍有 \(d=D\)，取值时只需 \(o_D(n)\) 步。各块高度分别至多 \(m!,M!\) 乘 \(\exp(o_D(n\log n))\)。这里第二块可接收较小的第一块，第一块的递推与第二块无关。

用两行与目标关系拼成非零行列式，记 \(X=\max(|x|,|y|)\)。按目标行展开给出
\[
 L!\le \exp(o_D(n\log n))\big(Xm!M!+|w|(m!)^2\big).
\]
已知 \(|w|\le(n!)^{1/2+o(1)}\)。取 \(\beta>1/2\)，再取 \(D\) 足够大，使 \(\beta-2\alpha/(D+2)>1/2\)，末项便可吸收。得到 \(\liminf \log X/\log(n!)\ge \alpha D/(D+2)\)。先让 \(D\) 趋于无穷，再让 \(\alpha\) 从下方趋近 \(1/2\) 且相应选取 \(\beta\)，得到开头的结论。

## 改进有理投影的末端精度

采用[区间估计](gamma_ein_hp_window_zh.md)的记号
\[
 d_n=xq_n+y n^2q_{n-1},\quad f_n=xs_n+y n^2s_{n-1},\quad
 J_n=q_nV_n-n^2q_{n-1}U_n.
\]
由
\[
 d_nU_n=-q_nw-yJ_n,\qquad d_nV_n=-n^2q_{n-1}w+xJ_n
\]
以及 \(J_n\sim(n!)^2/e\)，取含较大系数的等式，其右端绝对值为 \((n!)^{5/2+o(1)}\)，故 \(|d_n|=(n!)^{3/2+o(1)}\)。这不要求 \(c\) 与 \(\gamma\) 分离。

由[留数修正项](gamma_ein_hp_gap_zh.md)，令 \(Z_c=e(\operatorname{Ein}(1)-c)\)，则
\[
 |Z_c-f_n/d_n|
 =\frac{e}{|d_n|}|-w+xT_n+y(n^2T_{n-1}-1)|
 \le(n!)^{-1+o(1)} .
\]
反向用[统一有理投影估计](gamma_ein_hp_projection_zh.md)，方向取 \((b,-a)\)，有
\[
 |Z_c-f_n/d_n|\ge C_\varepsilon^{-1} b^{-1-C_\varepsilon}|d_n|^{-2-\varepsilon}.
\]
因此对任意固定 \(\lambda>3\)，若整段 \([N,\lfloor\lambda N\rfloor]\) 的最短关系都经相邻递推成比例，则 \(f_n/d_n\) 不变，其起点下界与末端上界矛盾。具体地只需 \((3/2)(2+\varepsilon)<\lambda\)。

## 纯整数判据

固定有理数 \(\lambda>3\)。取 \(B=2^{\lfloor\sqrt N\rfloor}\)，令
\[
 L_N(\lambda)=\min_{\substack{0\le a\le b\le B\\(a,b)=1}}
 \max_{N\le n\le\lfloor\lambda N\rfloor}
 \frac{\rho_n(a/b)^2}{\operatorname{den}(2H_n-a/b)nq_n}.
\]
则 \(\gamma\) 无理等价于无穷多个 \(N\) 满足
\[
 8\lfloor\lambda N\rfloor^2 B^2 L_N(\lambda)\ge1.
\]
确实，若 \(\gamma\) 有理则取该候选，上式左端至多为 \(O_\lambda(N^2 B^2 e^{-4\sqrt N})\)，趋于零。若无理，则[最佳分数严格改进](gamma_ein_hp_candidate_free_zh.md)给出无穷多个平方数 \(N\)，全部候选距离至少 \(1/(4B^2)\)。由上文得到不平行的相邻关系，代入[相邻叉积估计](gamma_ein_hp_window_zh.md)，区间最大值至少为距离除以 \(2(\lambda N)^2\)。该估计的证明直接用末端整数 \(\lfloor\lambda N\rfloor\) 作下标上界即可。所有候选取最小值得证。

无距离条件时相同论证仍保证
\[
 L_N(\lambda)\ge \exp(-(4\sqrt\lambda+o(1))\sqrt N).
\]
这与有理假设的上界并不矛盾。

[精确检验](verify_gamma_ein_hp_graded.py)另取 \((n,m,M)=(24,8,14),(32,12,18)\)，各取 \(D=1,2,3\)。六组不同次数的消失阶、递推、满秩与整除检验通过。
