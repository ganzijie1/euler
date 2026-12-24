# 带指数坐标的变量变换刚性

设 \(\psi,S\in\mathbb Q(t,z)\) 在 \((0,1)\) 正则，沿 \(z=e^t\) 有 \(\psi(0)=0,\ \psi'(0)=1,\ S(0)=1\)。定义
\[
 G=\psi\circ(f/S)^{\langle-1\rangle},\qquad f(t)=t\exp(-\operatorname{Ein}(t)).
\]
若对每个固定 \(d\ge1\)，无穷多个素数 p 满足
\[
 p!p[y^{p+d}]G\equiv d(1+p)[y^d]G\pmod{p^2},
\]
则 \(S=1,\ \psi\in\mathbb Q(t)\)。若再有[正矩条件](gamma_cm_dickmantwist_zh.md)，则 G 的实端点等于原端点。

## 从同余得到微分恒等式

记 \(\delta=z\partial_z,\ U=\psi(g,e^g),\ V=S(g,e^g)\)。用 \(\delta U,\delta V\) 表示先作用于二元函数再代入。沿用[第二位变换](gamma_cm_dickmanjet_zh.md)，只取 X 的零阶和一阶，则
\[
 \mathcal T(U)=U(Y)+pX(\delta U)(Y),\qquad
 \mathcal T(V)=V(Y)+pX(\delta V)(Y)\pmod{p^2}.
\]
这是由 \(e^g\) 多出因子 \(1+pX\) 及有理函数代入得到的。对第一式作用 \(D+pX\partial_X\)，其中 \(D=y\partial_y\)，得到
\(\mathcal T(DU)=(1+pX)(DU)(Y)+pX(D\delta U)(Y)\)。

在[反演公式](gamma_cm_dickmantwist_zh.md)的 \((DU)V^{p+d}\) 中代入这两式。相对原第二位同余，新增项为
\[
 p[y^d]V^d\left((DU)(\log V+\delta V/V)+D(\delta U)/d\right).
\]
因为 \([y^d]D(V^d\delta U)=d[y^d]V^d\delta U\)，括号中最后一项可换为 \((1-D\log V)\delta U\)。对固定 d，所取有理数被无穷多个素数整除，故为零。

记替换后的括号为 W。由 \([y^d]V^d(1-D\log V)=0\) 及逐阶三角性得到 \(W=c(1-D\log V)\)，其中 \(c=W(0)\)。写 \(L=\partial_t+z\partial_z\)，由 \(Dg=g e^g\) 得
\[
 tz (L\psi)(\log S+\delta S/S)+(1-tz LS/S)(\delta\psi-c)=0
\]
沿 \(z=e^t\) 成立。

## 排除乘因子

上式表明 \(\log S\) 等于某个有理函数 R 沿指数曲线的值。故 \(LR=LS/S\) 是二元有理函数恒等式，因为 \(e^t\) 在 \(\mathbb Q(t)\) 上超越，可沿正实轴比较最大指数项证明。

若不可约多项式 P 满足 \(P\mid LP\)，由次数知 \(LP=\lambda P\)，按 z 次数比较各系数 \(a_j'+j a_j=\lambda a_j\)，可知 P 只能是 z 的常数倍。对其他不可约 P，若 R 沿 P 有极点，则 LR 的极点至少二阶，而 \(LS/S\) 至多一阶。因此 R 沿这些 P 都正则，S 在这些 P 处也不得有零极点。于是 \(S=z^a\)，其中 a 为整数，常数因子由归一化确定。

代回得二元恒等式
\[
 z(1+at^2z)\partial_z\psi+at z(t+1)\partial_t\psi=c.
\]
取 \(t=0\) 得 \(\partial_z\psi(0,z)=c/z\)，由有理函数导数无留数知 \(c=0,\ \psi(0,z)=0\)。比较 t 的一次项，令 \(b(z)=\partial_t\psi(0,z)\)，则 \(b'+ab=0,\ b(1)=1\)。非零有理函数的对数导数在无穷远趋零，故 \(a=0\)。此时 \(\delta\psi=0\)，结论成立。
[精确反演核验](verify_gamma_cm_dickmanexpchange.py) 用四组包含指数的变换核对 2324 个系数。脚本还检查了 q 大于 1 的相同修正项乘 \(q d^{q-1}\) 的公式，它由保留全部 X 次数得到。

## 代数函数的扩展

允许 \(\psi,S\) 为 \((0,1)\) 处的解析代数函数芽，假定在 \(t,z-1\) 的展开系数有理且分母只含固定有限集素数。例如由有理多项式方程在简单有理根处隐式确定的函数满足此条件，按总次数递推只需再除以该点的偏导数。结论相应为 \(S=1\)，且 \(\psi\) 代数于 \(\mathbb Q(t)\)。

同余计算仍成立。代数函数芽的非零元素沿 \(z=e^t\) 不会恒零，因为取最小多项式的常数项即会导致指数的代数关系。所以上文构造的代数函数 R 满足 \(LR=LS/S\)。两个导子 L 与 \(\delta\) 交换，故
\[
 L(\delta R-\delta S/S)=0.
\]
沿指数曲线限制后为常数，故二元芽本身等于某常数 h。于是
\[
 \partial_t(R+ht)=\partial_t S/S.
\]
对一般的固定 z 考虑 t 的代数函数。若亚纯函数的微分等于另一非零亚纯函数的对数微分，且二者同在一条紧黎曼曲线上，则二者都为常数。因为后者的每个零极点都会给出非零留数，前者的微分留数为零。应用于这里的代数函数的共同紧化，得 S 与 \(R+ht\) 都只依赖 z。

再对 z 应用 \(d(R+ht)=dS/S+h\,dz/z\)。在共同紧化上右边至多有简单极点，左边如有极点则至少二阶。因此左边处处正则且 \(R+ht\) 为常数，得到 \(S=z^{-h}\)。取 z 的零点处留数得 \(h\in\mathbb Q\)。归一化取定了局部分支。

令 \(a=-h\)，上述关于 \(\psi\) 的二元方程不变。取 \(t=0\) 后仍由留数排除 \(c\ne0\)，再由 \(db/b=-a\,dz\) 排除 \(a\ne0\)，这里 b 表示一次项系数。故 \(\psi\) 与 z 无关。[有限代数变换的端点论证](gamma_cm_dickmantwist_zh.md)仍适用。
