# 错排数的 Borel 变换与含 J₂ 的欧拉常数积分

有
\[
 \gamma=e\int_0^\infty e^{-t}J_2(2\sqrt t)\log(1+t)\,dt .
\]
下面从[错排数公式](gamma_derangement_zh.md)推导，并保留用于研究有理逼近的生成函数。

令 \(d_j=D_j/j!\)，置
\[
 B(z)=\sum_{j\ge0}\frac{U^{(j)}(1^-)}{(j!)^2}z^j,
 \quad W(z)=(1-z)\sum_{j\ge0}d_j^2z^j .
\]
则
\[
 B(z)=\frac{2e^{-z}-e W(z)}{1-z}.
\]
令 \(I(z)=\sum z^j/(j!)^2,\ C(z)=\sum d_j(-z)^j/j!\)。由 \(d_j-d_{j-1}=(-1)^j/j!\) 得 \(W=2C-I\)，故 \(W\) 延拓成整函数，且 \(W(1)=e^{-2}\)。又 \(C'=-C+I'\)，因此 \(W'+W=I'-I\)，
\[
 (e^{-t}W(-t))'=e^{-t}J_2(2\sqrt t).
\]
最后一式用 \(I'(-t)-I(-t)=J_2(2\sqrt t)\)。

从双重积分还得到
\[
 B(-t)=\frac{1}{e(1+t)}
 -\frac1e\int_{[0,1]^2}e^{x+y}J_0(2\sqrt{txy})\,dxdy .
\]
先在 \(t<1\) 的正区间按级数计算，再解析延拓。用
\(\int_0^\infty e^{-t}J_0(2\sqrt{txy})dt=e^{-xy}\)
及 \(\int_0^\infty e^{-t}/(1+t)\,dt=G\)，得
\(\int_0^\infty e^{-t} B(-t)dt=U(0)=-\gamma\)。
由于实轴上整数阶 \(J_j\) 有界，\(e^{1-t}W(-t)-2=-(1+t)e^{-t}B(-t)\) 在无穷远指数衰减。故
\[
 \gamma=\int_0^\infty\frac{e^{1-t}W(-t)-2}{1+t}\,dt
\]
可直接分部积分，给出开头的公式。数值积分在 42 位工作精度下给出 \(0.577215664901532860606512090082402431042159\)。
