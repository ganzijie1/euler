# 相邻幂次的调和数加权逼近

取 \(c>0\) 固定，\(n\to\infty\)，选 \(b\sim(\log n)/c\) 为整数，令 \(a=b-1\)。在 \(M=bn+j,\ 0\le j<b\) 上定义
\[
 S_M=\sum_{au+bv=M}\frac1{u!v!},\quad
 R_M=\frac1{S_M}\sum_{au+bv=M}\frac{bH_u-aH_v}{u!v!},
\]
其中 \(u,v\) 为非负整数，\(H_0=0\)。则
\[
 \log\max_{0\le j<b}|R_{bn+j}-\gamma|=
 -\left(\frac{2\pi^2 c^2 e^c}{(1+e^c)^2}+o(1)\right)\frac{n}{(\log n)^2}.
\]
两侧的最大偏差分别具有同一对数渐近。这是一组直接由有理数算出的逼近。约分前可以取对数为 \(O_c(n)\) 的公共尺度清除单个逼近的分母。

## 分支与整数系数

令 \(f(z)=\int_0^1(1-e^{-tz})\,dt/t\)。由 \(e^z f(z)=\sum H_l z^l/l!\)，有
\[
 S_M(R_M-\gamma)=[w^M] e^{w^a+w^b}
 (b f(w^a)-a f(w^b)-\gamma).
\]
取 \(x>0,\ y=x^{a/b}\) 使 \(x+(a/b)y=n\)，于是 \(y/x\to e^{-c}\)。在 \(|w|=x^{1/b}\) 上取 Cauchy 积分，令 \(b\arg w=2\pi l+t\)，\(t\in[-\pi,\pi]\)，其中 \(l\) 取以 0 为中心的 \(b\) 个连续剩余类。设 \(\alpha=a/b,\ \delta=2\pi/b\)。指数的两个自变量为 \(x e^{\mathrm it}, y e^{\mathrm i(\alpha t-l\delta)}\)。取两个主辐角都小于固定小常数 \(\epsilon\) 的区域。由 \(f(z)=\gamma+\log z+E_1(z)\)，括号为
\[
 -2\pi\mathrm i l+O(b e^{-\kappa n}).
\]
此处 \(t,\alpha t-l\delta\) 就是主辐角。其余区域中，利用
\(|e^z f(z)|\le |z|e^{\max(0,\Re z)}\)
和 \(x,y\asymp n\)，总贡献在除掉半径因子后至多为 \(e^{x+y-\kappa' n}\)。常数允许依赖 \(c,\epsilon\)。

## 两个最靠近的非主分支

置
\[
 F_l(t)=x e^{\mathrm it}+y e^{\mathrm i(\alpha t-l\delta)}-\mathrm i nt,\quad
 Q=x+\alpha^2 y,\qquad D=\frac{xy\delta^2}{2Q}.
\]
主分支 \(l=0\) 的贡献给出
\[
 S_M=\frac{x^{-M/b}e^{x+y}}{b\sqrt{2\pi Q}}(1+o(1))
\]
一致于 \(0\le j<b\)。确实主分支在零点是驻点，高斯积分外的部分有二次衰减。对其他分支，在小辐角区域内指数模的损失至少为
\[
 (1-O(\epsilon^2))(x t^2+y(\alpha t-l\delta)^2)/2
 \ge (1-O(\epsilon^2))l^2 D .
\]
故 \(|l|\ge2\) 的各段合计相对于主项为 \(O(e^{-3D})\)。

对 \(l=1\)，由隐函数定理有驻点
\[
 t_*=\alpha y\delta/Q+O(\delta^2),\qquad
 \Re F_1(t_*)=x+y-D+O(n\delta^3).
\]
为核对复值积分不消失，将固定短实区间沿虚轴平移至通过该驻点，连接的短边损失固定比例的指数。因 \(\Re F_1''\le -c'n\) 在该邻域成立，横线上有统一高斯上界。在 \(|t-t_*|\le n^{-2/5}\) 内三阶余项为 \(o(1)\)，故高斯因子为 \(\sqrt{2\pi/Q}(1+o(1))\)。偏移 \(j\) 带来的 \(e^{-\mathrm i jt/b}\) 在这里为 \(1+o(1)\)，剩余的分支因子是 \(e^{-2\pi\mathrm i j/b}\)。负分支取共轭，得到
\[
 R_{bn+j}-\gamma
 =4\pi e^{\Re F_1(t_*)-x-y}
 \left(\sin(\Im F_1(t_*)-2\pi j/b)+o(1)\right).
\]
因 \(b\to\infty\)，正弦的两侧极值都可逼近。代入 \(D\) 即得结论。

## 有理分母

令 \(m=\lfloor M/a\rfloor\)，则 \(u+v\le m\)，故 \(m!/(u!v!)\) 是整数。可取分母为 \(m! S_M\operatorname{lcm}(1,\ldots,m)\)。由 \(u+v\ge n,\ m-n=O(n/b)\)，每个整数权重至多为 \(2^m m^{m-n}\)，总分母的对数为 \(O_c(n)\)。这仍比误差负对数大约两个对数因子。
