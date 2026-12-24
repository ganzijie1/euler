# 用任意多对列得到混合逼近的逐点指数

记 \(D=N!,\ T=\sum_{l<N}(-1)^ll!\)，固定 \(a\in\mathbb Q,\ F=\operatorname{Ein}(1)-a\)。对任意固定 \(1/2<\sigma<1\)，
\[
 \min_{\substack{(u,v)\in\mathbb Z^2\setminus\{0\}\\
             |u|,|v|\le D^\sigma,\ v\equiv Tu\bmod D}}
 |v-eFu|=D^{1-\sigma+o(1)}.
\]
上界来自余体积为 D 的格与面积估计。若 \(\gamma\) 有理，则取 \(a=\gamma\) 得到 \(eF=g=eE_1(1)\) 的同一下界。这个特例要求同时满足全部充分大 N 的逐点估计。

## 固定对数层数

固定整数 \(m\ge2\)，考虑非零整数行 \((u_i,v_i)_{0\le i<m}\)，高度至多 \(D^\sigma\)，每一对均满足 \(v_i\equiv Tu_i\bmod D\)。则
\[
 \max_{0\le i<m-1}|u_{i+1}+v_i/e-Fu_i|
 \ge D^{\beta_m(\sigma)-o(1)},\qquad
 \beta_m(\tau)=\frac{m-(m+1)\tau}{m-1}.
\]
只令第一对非零，再对每个固定 m 先令 N 趋于无穷。因
\(\beta_m(\sigma)=1-\sigma-(2\sigma-1)/(m-1)\)，得到开头的下界。此处无需任何对 m 一致的估计。同理，对任意固定长度的序列，可以在尾部补零，得到包括末项 \(|v_{m-1}/e-Fu_{m-1}|\) 的最大误差下界 \(D^{1-\sigma-o(1)}\)。

## 辅助多项式

取 \(\sigma<\tau<1,\ J=\lceil\tau N\rceil,\ n=N-J\)，令
\[
 k=\left\lfloor\frac{m(J-n)}{m-1}-\frac{N}{\sqrt{\log N}}\right\rfloor .
\]
设 \(q_i\) 次数至多 J，\(p_i=[q_i\widehat F]_{\ge0}\)，其中 \(\widehat F=\sum_{l\ge0}(-1)^ll! x^{-l}\)。要求
\[
 p_i-q_i\widehat F=O(x^{-n-1}),\quad 0\le i<m,
\]
\[
 L_i=xq_{i+1}+e^{-x}p_i-x(\operatorname{Ein}(x)-a)q_i
       =O(x^k),\quad 0\le i<m-1.
\]
阶乘基的 \(m(J+1)\) 个未知数满足 \(mn+(m-1)k\) 个方程。按[四列证明](gamma_quantum_four_zh.md)逐对清分母，方程系数为 \(\exp(O_{a,m}(N))\) 以内。由抽屉原理得非零整系数解，阶乘基高度为 \(\exp(o(N\log N))\)。

若 \(q_0=0\)，则 \(p_0=0\)，故 \(q_1\) 从 \(k-1\) 次开始。因 \(k>J-n+2\)，[二项式矩阵论证](gamma_quantum_four_zh.md)以至多 n 个形式余项方程迫使 \(q_1=0\)。逐项得到全部为零，矛盾。

## 对数项给出满秩

下标为负的项均记为零。行微分算子取
\[
 \widetilde q_i=(\theta+1)q_i-iq_{i-1},\qquad
 \widetilde p_i=(\theta-x)p_i+xq_i-ip_{i-1}.
\]
若 \(U_i=p_i-q_i\widehat F\)，则
\[
 \widetilde U_i=(\theta-x)U_i-i U_{i-1},\qquad
 \widetilde L_i=\theta L_i-i L_{i-1}.
\]
记 \(A_i=xq_i,\ B_i=e^{-x}p_i-xq_i E_1(x)\)。对 \(Y=A,B\) 两族分别作变换
\[
 Z_i(Y)=\sum_{l=0}^i\binom il(-\log x)^{i-l}Y_l .
\]
变换可逆，提升对应 \(\theta Z_i(Y)\)。第一族的非零线性组合是非零多项式与对数幂的组合，最高对数幂系数为非零常数乘 \(A_0\)。第二族指数衰减，乘 \(e^x\) 后为含对数的 Laurent 渐近展开。若取非零组合中最大下标 i，最高对数幂的系数为非零常数乘 \(p_0-xe^xE_1(x)q_0\)，其形式展开非零，否则阶乘级数是有理函数。按 x 次数取首个非零对数多项式便知组合不恒零。故全部 \(2m\) 个标量函数线性独立。

前 \(2m\) 行的行列式因 Wronski 判据而非零。零点换入 \(m-1\) 个 L 列，消失阶至少 \((m-1)k\)。无穷远换入 m 个 U 列，次数至多 \(m(J-n)+O_m(1)\)。两者之差为 \(o(N)\)，故在 1 处能在 \(o(N)\) 次提升内取到 \(2m\) 条独立行。

## 两端比较

乘 \(J!\binom NJ\) 后各对满足所需同余。每个负次余项系数在乘 \(J!\) 后都有 \(J!n!\) 因子，提升只用整数倍和移位，截断至 N 即可。每行高度至多 \(D^{\tau+o(1)}\)，每个 L 值至多 \(D^{\tau-k/N+o(1)}=D^{\beta_m(\tau)+o(1)}\)。这里 \(o(N)\) 次提升的额外代价为 \(\exp(o(N\log N))\)，零点尾和由阶乘分母求和。

加入待测行并选 \(2m-1\) 条辅助行组成非零行列式，绝对值至少 \(D^m\)。实数处将前 \(m-1\) 个 v 列换成相应线性形式，行列式只多出常数因子。因
\[
 (m+1)\tau+(m-1)\beta_m(\tau)=m,
\]
沿待测行展开，普通列贡献至多 \(D^{m+\sigma-\tau+o(1)}\)。误差列的余子式至多 \(D^{m-\beta_m(\tau)+o(1)}\)。这给出下界，令 \(\tau\downarrow\sigma\) 即证。

[整数复算](verify_gamma_quantum_even.py)在 \(m=2,\ldots,8\) 共 84 组参数中均于第 \(2m-1\) 次提升取得满秩，且每一步的全部同余和零点消失条件都成立。

## 高度超过阶乘模数

开头的单对结论对每个固定 \(\sigma\ge1\) 仍成立。此时改用 \(2m-1\) 列，只保留 \(q_0,\ldots,q_{m-1}\) 和 \(p_0,\ldots,p_{m-2}\)。取 \(\tau>\sigma,\ B=J-N\)，对每个保留的 p 列按[大高度插值](gamma_cm_dickmanpairmixedwide_zh.md)加一个自由多项式
\[
 p_i=[q_i\widehat F]_{\ge0}+s_i,\quad\deg s_i\le B .
\]
只需零点条件，未知数为 \(m(J+1)+(m-1)(B+1)\)，取 \(k=\lfloor mJ/(m-1)+B-N/\sqrt{\log N}\rfloor\)。若 \(q_i=0\)，则 \(p_i=s_i\)。对 \(i<m-1\)，由 \(L_i\) 在 \(J+2,\ldots,k-1\) 次的条件，\(e^{-x}s_i\) 的系数乘 \((-1)^ll!\) 后是关于 l 的至多 B 次多项式，零点超过 B 个。因此 \(s_i=0,\ q_{i+1}=0\)。

最后一个 p 列的自由项不进入零点条件，删除此列可避免退化解。其余列的微分封闭，满秩证明照旧。行列式次数上界 \(mJ+(m-1)B+O_m(1)\)，消失阶至少 \((m-1)k\)。乘 \(J!\) 后有 \(m-1\) 组同余，因 \(J!/B!\) 被 \(N!\) 整除。辅助行高度指数为 \(\tau\)，误差指数为 \(1-m\tau/(m-1)\)。两者分别乘 m 和 \(m-1\) 后求和为 \(m-1\)，故行列式比较给出单对误差指数下界 \(1-m\sigma/(m-1)\)，再令 m 增大即得结论。
