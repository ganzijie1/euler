# 两组余项排除三尺度单位输出的稀疏例外

取 \(b_1,b_2,b_3=1,2,4\)，沿用[三尺度阈值](gamma_cm_dickmanpairmixedthreshold_zh.md)的记号。设 \(a+1\le M\le 3a\)，整数权重最大绝对值为 \(H\ge1\)，满足
\[
 S_i=\sum_{d=a}^M w_{id}V_d(b_i),\qquad
 S_1+S_2+S_3=1,\qquad S_2+2S_3=0 .
\]
则
\[
 \log H\ge\frac{3a-M}{5}\log a-O(a\sqrt{\log a}).
\]
因此对任意固定 \(\epsilon>0\)，当 \(M\le(3-\epsilon)a\) 时，高度 \(e^{O(a)}\) 的解对一切充分大的起点均不存在。结合此前上界，这给出区间长度比例的阈值 3。

## 两组形式级数

由[局部格](gamma_cm_dickmanpairmixedtriple_zh.md)，置 \(z=S_3,\ U=(Y_1,-Y_2,4Y_3)\)。向量
\[
 Z=(z,1,U_1,U_2,U_3)
\]
在实处高度至多 \(H e^{O(a)}\)，在 2 处分母至多 \(e^{O(a)}\)。这也可直接用初值递推及 \(P_d,Q_d\) 的分母整除 \((d-1)!\) 得到。对奇素数 \(p\)，有
\[
 (M-1)!z\in\mathbb Z_p,\qquad
 U_i-(z+\mathbf1_{i=1})\alpha_i(1)\in a!\mathbb Z_p ,
 \quad \alpha_i(x)=\sum_{k\ge1} k!(-1/b_i)^k x^{-k}.
\]
这里 \(Y_i\) 是对初值解 \(Q_d(b_i)\) 取相同权重的和。级数在无穷远按形式计算，在 \(x=1\) 按各奇素数进收敛解释。

对多项式行 \(R=(P_0,P_*,P_1,P_2,P_3)\)，定义
\[
 A=P_0+\sum_{i=1}^3 P_i\alpha_i,\qquad B=P_*+P_1\alpha_1.
\]
置 \(L=\lceil a/\sqrt{\log a}\rceil\)，取
\[
 h=\left\lceil(M+2a)/5\right\rceil,\qquad
 r=M+a-h-L,\qquad s=a-h .
\]
取 \(P_i=\sum_{j=0}^h c_{ij}x^j/j!\)（\(1\le i\le3\)），\(P_0,P_*\) 唯一选到消去非负次幂。要求 \(A,B\) 分别消去 \(x^{-1}\) 至 \(x^{-r},x^{-s}\) 的各项。除去 \(m!\) 后，\(P_i\alpha_i\) 的 \(x^{-m}\) 系数为
\[
 \sum_{j=0}^h c_{ij}\binom{m+j}j(-1/b_i)^{m+j}.
\]
所以 \(r+s\) 个条件可写成系数为 \(e^{O(a)}\) 以内的整数方程，未知数多出 \(L+O(1)\)。用抽屉原理便有非零整数解，大小至多 \(\exp O(a\sqrt{\log a})\)。乘 \(h!\) 后所有 \(P_i\) 都有整数系数，另两列只需再清除 \(2^{O(a)}\) 的分母，因为非负次幂 \(x^\ell\) 对应 \((j-\ell)!/j!\)。全部列乘这个公共因子后，实系数至多 \(h!\exp O(a\sqrt{\log a})\)。

## 五行满秩

记 \(\theta=x\,d/dx\)。由 \(\theta\alpha_i=1+(1+b_ix)\alpha_i\)，定义行操作
\[
 \mathcal D R=(\theta P_0+\sum_iP_i,\ \theta P_*+P_1,\
 ((\theta+1+b_ix)P_i)_{i=1}^3).
\]
两个余项便分别变为 \(\theta A,\theta B\)。三个 \(P_i\) 都非零。否则 \(A\) 的负次系数除以 \(m!\) 后是至多两项 \((-1/b_i)^m\) 乘次数至多 \(h\) 的多项式之和。它满足阶至多 \(2(h+1)\) 的常系数递推，而 \(r>2(h+1)\) 对充分大的 \(a\) 成立。故全部项为零，按互异底数分离并用二项式基的独立性得到所有 \(P_i=0\)，矛盾。相同论证表明 \(A,B\) 在常数域上线性无关，因 \(P_2\) 只出现在第一组。

令 \(\Delta=\det(\mathcal D^jR)_{0\le j\le4}\)。行列式前两列分别换为两个余项列，再把后三列各乘 \(xe^{b_i x}\)，得五个对象
\[
 A,\quad B,\quad xP_1 e^x,\quad xP_2 e^{2x},\quad xP_3 e^{4x}
\]
的 \(\theta\)-Wronskian。这里严格地在 \(\mathbb C((x^{-1}))((E))\) 中运算，\(E\) 为形式变量，\(\theta E=xE\)，以上 \(e^{b_i x}\) 表示 \(E^{b_i}\)。常数域为 \(\mathbb C\)，因为 \((\theta+kx)f=0\) 在 \(k\ne0\) 时无非零形式 Laurent 解，比较最高次即可。因此五列常数线性无关，Wronskian 非零。

仅作前两列换列，按无穷远次数估计得
\[
 0\le\deg\Delta\le 3h+10-r-s-2=L+O(1).
\]
前三个多项式因子所用的行序号之和至多 \(4+3+2\)，上式取宽松的 10。令 \(m_0\) 为 \(\Delta\) 在 1 的零阶。对行列式求 \(\theta\) 导数等于逐行用 \(\mathcal D\) 替换再求和，减去行操作的零阶矩阵迹乘原行列式。迭代至 \(m_0\) 后可知 \(0\le j\le m_0+4\) 的行 \((\mathcal D^jR)(1)\) 张成五维。因 \(Z\ne0\)，其中某行与 \(Z\) 的配对 \(J\) 非零。

## 乘积公式

沿用乘了 \(h!\) 与 2 幂的整数行。每次行操作都保持整系数，系数高度至多放大 \(O(a)\) 倍。故
\[
 0<|J|\le H h!\exp O(a\sqrt{\log a}).
\]
在每个奇素数处，两个余项经任意次 \(\theta\) 作用后在 1 的值分别属于 \(h!(r+1)!\mathbb Z_p\) 与 \(h!(s+1)!\mathbb Z_p\)。这是由于每项原有的 \(m!\)，求导只多出整数因子 \((-m)^j\)。配对中前一余项乘 \(z\)，后一余项乘 1，另外三项是整数乘 \(a!\mathbb Z_p\) 的元素。于是 \(J\) 在奇素数处的赋值至少为
\[
 \min\{v_p(h!(r+1)!/(M-1)!),\ v_p(h!(s+1)!),\ v_p(a!)\}.
\]
因 \(h+s=a,\ h+r=M+a-L\)，相对 \(a!\) 的所有赋值亏损乘 \(\log p\) 后求和为 \(O(a+L\log a)\)。确实，第二项损失至多 \(\log\binom ah\)，第一项可用
\[
 \frac{(M-1)!a!}{h!r!}
 =\frac{\binom{h+r}h}{\binom{M-1+a}a}
   \frac{(M-1+a)!}{(h+r)!}
\]
的分子估计。2 处只损失 \(O(a)\)。故 \(\log|J|\ge\log(a!)-O(a\sqrt{\log a})\)，与实上界比较即得结论。

这给出单位输出所需的区间长度。还要另行控制同一批权重的调和项和实积分余量，才能讨论欧拉常数的无理性。

## 更靠近边界的估计

保持 \(h,s\)，允许 \(1\le L=o(a)\)。可以先显式满足第一组条件，只对第二组使用抽屉原理。具体地，写 \(t_i=-1/b_i\)，取
\[
 F(z)=\frac{z^r U(z)}{\prod_i(1-t_i z)^{h+1}},
 \qquad \deg U\le 3h+2-r .
\]
分成三个极点的真分式后，第 \(i\) 个部分可唯一写成
\[
 \sum_{m\ge1}z^{m-1}t_i^m
 \sum_{j=0}^h c_{ij}t_i^j\binom{m+j}j .
\]
这是因为 \((1-t_i z)^{-\ell-1}\) 在 \(z^{m-1}\) 处的系数为 \(t_i^{m-1}\binom{m+\ell-1}\ell\)，而后一二项式等于 \(\binom{m+\ell}\ell-\binom{m+\ell-1}{\ell-1}\)，\(\ell=0\) 时只留首项。故第一组条件自动成立。

从 \(U\) 的普通系数到所有 \(c_{ij}\) 的线性变换，公共分母和清分母后的系数都至多 \(e^{O(a)}\)。事实上对 \(U=z^v\)，在 \(y=1-t_i z\) 处取
\[
 ((1-y)/t_i)^{r+v}\prod_{l\ne i}(1-t_l/t_i+(t_l/t_i)y)^{-h-1}
\]
的前 \(h+1\) 个系数。只涉及固定非零有理数的 \(O(a)\) 次幂及 \(O(a)\) 阶二项式，所有分母统一整除固定整数的 \(O(a)\) 次幂。上面转换到二项式基只再用差分和 \(t_i\) 的幂。

现在 \(U\) 有 \(s+L+O(1)\) 个系数，第二组仅 \(s\) 条方程。选择整数 \(U\) 再清上述公共分母，得到非零解
\[
 \log\max |c_{ij}|\ll a(1+s/L).
\]
五行论证中行列式次数、求导次数和有限处损失不变。取 \(L=\max(1,\lceil\sqrt{as/\log a}\rceil)\)，得
\[
 \log H\ge s\log a-O(a+\sqrt{as\log a}).
\]
因此对固定 \(C\)，若 \(H\le e^{Ca}\)，必有 \(s\log a=O_C(a)\)，即
\[
 M\ge3a-O_C(a/\log a).
\]
与[上侧构造](gamma_cm_dickmanpairmixedthreshold_zh.md)比较，尚余宽度 \(O_C(a/\log a)\) 的区域。此估计在边界附近有效，未把全区间主项的余量统一降到 \(O(a)\)。

[有理数复算](verify_gamma_dickmanpairmixedfive.py)覆盖 306 组参数，在 1 处均只需前五行即可满秩。
