# 短区间内截断组合的二进消元与零关系

沿用[相邻尺度的截断](gamma_bernoulli_trim_pair_zh.md)。固定 \(m=N\) 或 \(2N\)，\(N=2^k\)。设整数 \(l<r\) 满足 \(l,r=N+o(N)\)。写 \(U_i=U_{m,2i}\)，\(\nu=\log_2 m\)，则
\[
 v_2(U_i)=-a_i,\qquad a_i=2i\nu+2+v_2(i).
\]
由 von Staudt–Clausen 定理，最后一个修正项有此赋值。因为 \(i\le2N\)，相邻的 \(a_i\) 至少相差 \(2\nu-\log_2(2N)>0\)，且在 \(i\ge1\) 时超过初始调和项的分母指数，故最低项唯一。

## 整数权重的消元

给定 \(0\le s<a_l\)，令
\[
 \Lambda_s=\{w\in\mathbb Z^{r-l+1}:v_2(\sum_i w_i U_i)\ge-s\}.
\]
令 \(D\) 为各 \(U_i\) 分母奇数部分的最小公倍数，\(u_i=D2^{a_i}U_i\) 为奇整数。令 \(T_r=w_ru_r\)。从 \(i=r\) 下降至 \(l+1\)，要求
\[
 2^{a_i-a_{i-1}}\mid T_i,\qquad T_{i-1}=T_i/2^{a_i-a_{i-1}}+w_{i-1}u_{i-1}.
\]
最后要求 \(2^{a_l-s}\mid T_l\)。这恰好描述 \(\Lambda_s\)。其指数为 \(2^{a_r-s}\)，因为最高项的单位 \(u_r\) 可逆。由上至下构造三角基，每列首次出现的非零坐标依次为 \(2^{a_i-a_{i-1}}\) 或 \(2^{a_l-s}\)，以下各坐标按对应模数取最小绝对值代表。故最后的同余条件可能带来远大于前面各步的代价。

## 消元后还能保留多少独立信息

令 \(B(w)=\sum w_i,\ V(w)=\sum w_iU_i,\ \sigma=2(1+\log(\pi m/N))\)。令 \(D_\Delta\) 是 \(U_i-U_{i-1},\ l<i\le r\) 分母的奇数部分的最小公倍数。则
\[
 \log D_\Delta=o(N).
\]
事实上高次素数幂的额外代价为 \(O(\sqrt N\log N)\)，见前文。一次素因子 \(\ell\) 满足 \(\ell-1\mid 2i\)。对固定 \(\epsilon>0\)，\(\ell\le\epsilon N\) 的贡献至多 \((\epsilon+o(1))N\)。其余素数的 \(2i/(\ell-1)\) 取有限多个值，每个值只给出长度 \(o(N)\) 的区间。素数定理给出总贡献 \(o_\epsilon(N)\)，再令 \(\epsilon\downarrow0\)。

若 \(w\in\Lambda_s,\ B(w)=0,\ V(w)\ne0\)，则
\[
 \log\|w\|_1\ge \sigma N-s\log2-o(N).
\]
因为 \(V(w)\) 可用相邻差整数线性表示，故非零绝对值至少 \(2^{-s}/D_\Delta\)。实端由余项界至多为 \(\|w\|_1e^{-\sigma N+o(N)}\)。

若 \(w,w'\in\Lambda_s\) 在映射 \(w\mapsto(B(w),V(w))\) 下线性独立，将上式用于 \(B(w')w-B(w)w'\) 得
\[
 \log(\|w\|_1\|w'\|_1)\ge\sigma N-s\log2-o(N).
\]
特别地，当 \(s\log2\le(\sigma-\epsilon)N\) 时，所有对数大小为 \(o(N)\) 的消元结果，在该映射下至多给出一条直线。若有一个非零质量，则所有非零质量的短解给出完全相同的 \(V/B\)。
