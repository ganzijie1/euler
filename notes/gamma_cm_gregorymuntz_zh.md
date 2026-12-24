# 端点的整数逼近与余维

用[加权计数](gamma_cm_gregoryweightedcodim_zh.md)的记号，有
\[
 2\delta\le\liminf r_N/\sqrt N\le\limsup r_N/\sqrt N\le 2\delta+2 .
\]
去掉 S 整和 \(S=0\) 的要求，仍保留 \(L=0\) 与消去对数，余维除以 \(\sqrt N\) 的极限正好是 \(2\delta\)。

## 把对数条件移到中部

取 \(D=\lfloor N/\log^2N\rfloor,\ m=\lceil(\delta+\varepsilon)\sqrt N\rceil\)。保留 \(j_a=\min(a-1,N-a-1)\ge m\) 且 a 不是大于 \(N/2\) 的素数的所有下标。删除大素数不改变消对数的格，因为这些列在各自素数行上唯一非零。

记 \(e_a\) 为第 a 列，质量与对数的共同像用 \((1,\log a)\) 表示。中部 \([N/8,3N/4]\) 的列可以实现 \((1,0),(0,\log q)\) 对所有 \(q\le N/2\) 的素数 q。具体取 \(w=2^h\in[N/8,N/4]\)，置 \(Z=e_{2w}-e_w\)，则 \(e_w-hZ\) 给出前者。选最小 \(i\ge0\) 使 \(2^iq\ge N/8\)，用 \(e_{2^iq}-(e_w-hZ)-iZ\) 实现后者。由此定义整投影 \(\Pi\)，从每列减去其中部代表，使质量与对数都为零。投影各列绝对值和为 \(O(\log^2 N)\)，其像维数至少为 \(d-2m-2\)。

## 两端的实数逼近

分别从两端用 \(s=(1-t)/t\) 或其倒数作变量。忽略列的正负号，H 的第 a 列为 \(s^{j_a}/(1+s)^{N-2}\)。在同一端取允许指数集合 \(I\subset[m,D]\)。写 \(b=100D/N\)。对 \(j\in I\) 取
\[
 F_j(s)=s^j+\sum_{l\in I,\ l>j} f_l s^l
\]
使 \(\int_0^1 F_j(bx)^2dx\) 最小。对各列的内积矩阵 \(1/(u+v+1)\) 用 Cauchy 行列式，或用正交投影的 Gram 行列式比值，得
\[
 \|F_j(bx)\|_2=\frac{b^j}{\sqrt{2j+1}}
 \prod_{l\in I,\ l>j}\frac{l-j}{l+j+1}.
\]
由 Markov 不等式，最大值点附近长度至少 \(1/(4D^2)\) 上模长不低于最大值一半，故一致范数至多 \(4D\) 倍此值。

对 \(m\le j\le A\sqrt N\)，其中 A 是任意固定大常数，右侧至多 \(\exp(-j\log N+O_A(j\log\log N))\)。事实上仅用 \(l\ge2j\) 的因子，取对数得上界
\[
 j\log b-2j\log(D/j)+O(j).
\]
其中缺失的大素数列在每个倍增段 \([u,2u]\) 至多有 \(O(u/\log u)\) 个，由 [Brun–Titchmarsh 不等式](https://encyclopediaofmath.org/wiki/Brun-Titchmarsh_theorem) 得到，故缺失的倒数和为 \(O(1)\)。

由 \(\|F_j(bx)\|_{[0,1]}\le4D\)，移位 Chebyshev 展开给系数绝对值和 \(\le e^{5D}\)（递推时每步至多乘 7，展开系数至多 \(8D\)）。当 \(s\ge b\)，
\[
 |F_j(s)|(1+s)^{2-N}\le e^{5D}(s/b)^D(1+s)^{2-N}\le e^{-40D},
\]
因为右侧在此区间递减。原 s 变量的系数和至多 \(e^{5D}b^{-D}=e^{o(N)}\)。

## 三角取整

实际仅对 \(j\le A\sqrt N\) 使用以上 \(F_j\)，更高次取 \(F_j=s^j\)。从小到大处理 \(l>j\)，给当前多项式加上不超过半个单位的 \(F_l\) 的实倍数，使 l 次系数成为整数。已处理的次数不再改变。单项式在 \(l>A\sqrt N\) 时的加权范数至多 \(\exp(-(A/2+o(1))\sqrt N\log N)\)，由二元熵界得到。故端点整数列的加权范数至多
\[
 \exp\bigl(-(\min(j/\sqrt N,A/2)-o(1))\sqrt N\log N\bigr).
\]
取整后的系数和仍为 \(e^{o(N)}\)。将列的正负号还原，首项取原列符号。对两端作此整数三角变换，中间不动，最后作用 \(\Pi\)。因修正均在中部，新增的区间范数至多 \(e^{-cN}\)。投影前变换整可逆，投影后仍张成原像。这已证明不要求 S 整时的极限。

## 加入截断和的整性

任取一组投影后的独立列张成该像。令 \(u=\sqrt N\log N\)，每列允许的整数系数从 0 到
\[
 \left\lfloor\exp\bigl((\min(j_a/\sqrt N,A/2)-\delta-o(1))u\bigr)\right\rfloor ,
\]
其中趋零量取到能吸收列数与上文误差，且 \(A>2\delta+8\)。把所有组合按 S 模 1 分类，至多 \(\exp(N\log N+O(N))\) 类。最大类内部作差，所得小向量有 S 整，因 \(L=0\) 而自动 \(S=0\)。

若差向量的秩比所取列数少 r，则按[加权计数](gamma_cm_gregoryweightedcodim_zh.md)的单射坐标方法，最小的 r 个允许系数范围的对数和至多为 \(N\log N+O(N)\)。即使补回所有被跳过的端点指数，最小的 \(\lfloor c\sqrt N\rfloor\) 个对数和在 \(0<c<4\) 时也是
\[
 (\varepsilon c+c^2/4+o(1))N\log N
\]
（取 \(0<\varepsilon<1\)）。故 \(r\le(2+o(1))\sqrt N\)。再加最初两端删列并令 \(\varepsilon\) 趋零，得所述上界。
