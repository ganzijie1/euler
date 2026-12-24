# 用指数分量的常值判据区分无理性和超越性

令 \(F=\operatorname{Ein}(1)\)，\(G=eE_1(1)=e(F-\gamma)\)。使用 [Fischler 与 Rivoal，命题 3.1](https://arxiv.org/pdf/2610.16603#page=6)的环单射 \(\Phi_0\)，并将其延伸到分式域。取任意数域 \(K\subset\mathbb C\)，也允许 \(K=\overline{\mathbb Q}\)。定义
\[
 L_K=\{v\in K(e,F): \Phi_0(v)\text{ 是常值亚纯函数}\}.
\]
初稿中的分式判据需要补入一类例外。先取多项式环，定义 \(P_K=L_K\cap K[e,eF]\)。则
\[
 P_K=\begin{cases}K & \gamma\notin K,\\ K[G]&\gamma\in K.\end{cases}
\]
因此 \(P_{\mathbb Q}=\mathbb Q\) 等价于无理性，\(P_{\overline{\mathbb Q}}=\overline{\mathbb Q}\) 等价于超越性。以下还将完整描述分式域中出现的例外。

## 证明

[分量计算](gamma_ein_winding_zh.md)给出
\[
 \Phi_0(e)(z)=e^z,\qquad
 \Phi_0(F)(z)=\gamma+G e^{-z}.
\]
不能直接由右侧的分解把任意 \(K\) 系数多项式恒等式当作在 \(\gamma\) 上的多项式恒等式，因为 \(\gamma\) 与 \(e,F\) 间的代数关系正是未知量。下面避开这一点。

将独立坐标取为 \(X=e,\ Y=eF\)，有 \(Y=\gamma X+G\)。\(X,Y\) 在代数数上代数独立，见[多参数轨道](gamma_ein_value_orbit_zh.md)。若某非常数 \(v=P(X,Y)/Q(X,Y)\) 的像为常数，则该常数等于 \(v\)，因为代 \(z=1\) 恢复原值。因此
\[
 P(t,\gamma t+G)-vQ(t,\gamma t+G)\equiv0
\]
在不定元 \(t\) 上成立。这里 \(P,Q\in K[X,Y]\) 互素，\(v\) 在 \(K\) 上超越。取两者次数最大值 \(d\)，比较 \(t^d\) 的系数，得到 \(P_d(1,\gamma)=vQ_d(1,\gamma)\)。此式本身不足以断定 \(\gamma\in K\)。

更强的是整条直线 \(Y=\gamma X+G\) 是 \(P-vQ\) 的因子。于是 \(\gamma,G\) 在 \(K(v)\) 上代数。可用 \(X\) 取两个不同的有理值说明这一点，避开使 \(P-vQ\) 恒为零的有限多个值，每次得到 \(\gamma X+G\) 在 \(K(v)\) 上代数。故若 \(L_K\ne K\)，必有
\[
 \operatorname{trdeg}_K K(\gamma,G)=1 .
\]
这里下界 1 来自 \(X,Y\) 独立且 \(Y=\gamma X+G\)。

## 分式域可能多出的直线束

取非常数 \(v=R(X,Y)\)。对 \(R(t,\gamma t+G)\) 关于 \(t\) 求导并在 \(t=X\) 处取值可得
\[
 \gamma=-R_X(X,Y)/R_Y(X,Y).
\]
若分母为零，则因 \(X,Y\) 独立，两个偏导都恒为零，不可能。故 \(\gamma,G\in K(X,Y)\)。若 \(\gamma\) 在 \(K\) 上代数，则因纯超越域中基域相对代数闭，必有 \(\gamma\in K\)。此时 \(X,G\) 代数独立，直接在 \(K(G)(X)\) 内对 \(X\) 求导即得 \(L_K=K(G)\) 及 \(P_K=K[G]\)。

若 \(\gamma\) 超越，令 \(B(U,V)\in K[U,V]\) 是 \((\gamma,G)\) 的不可约关系，由上一节可知它存在。多项式 \(B(U,Y-UX)\) 在 \(K[X,Y,U]\) 中不可约，因为这是可逆多项式换元。其 \(U\) 次数等于 \(B\) 的总次数，因为最高齐次项在 \((1,-X)\) 处不恒为零。它在 \(K(X,Y)\) 上有根 \(\gamma\)，故由 Gauss 引理只能为一次。因此
\[
 G=\alpha\gamma+\beta,\qquad \alpha,\beta\in K.
\]
反之此时 \(\gamma=(Y-\beta)/(X+\alpha)\)，直接代入 \(\Phi_0\) 得它的像为常数。由 \(X,\gamma\) 独立，同样求导得 \(L_K=K(\gamma)\)。而任何非常数多项式 \(P(X,Y)\) 的像不恒定，因为其最高次系数 \(P_d(1,\gamma)\ne0\)。故仍有 \(P_K=K\)。

综上，初稿需要修正的是把整个分式域的常值判据直接当作无理性判据。准确判据可用多项式环，或者用局部化 \(K[X,X^{-1},Y]\) 时另需排除 \(\alpha=0\) 的情形。尚无独立证明 \(P_{\mathbb Q}=\mathbb Q\)。
