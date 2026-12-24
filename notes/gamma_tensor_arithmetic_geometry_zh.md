# 欧拉常数与张量算术几何的条件性路线

## 结论先行

张量算术几何目前不能给出欧拉–马歇罗尼常数
\(\gamma\) 无理性的无条件证明。它可以把目标改写成一个很清楚的条件命题。

需要构造一个带比较同构的对象 \(M_\gamma\)，并满足以下三点。

1. \(\gamma\) 是 \(M_\gamma\) 的一个指数周期，记作 \(\operatorname{per}(v_\gamma)\)。
2. 张量范畴中的有理子对象给出的周期关系恰好是 \(\mathbb Q\operatorname{per}(1)\)。
3. 周期映射在 \(M_\gamma\) 上满足相应的周期猜想，至少要能推出
   \[
   \operatorname{per}(v_\gamma)\in\mathbb Q\operatorname{per}(1)
   \Longrightarrow
   v_\gamma\in\mathbb Q v_1.
   \tag{A}
   \]

如果还能在张量范畴中证明 \(v_\gamma\notin\mathbb Qv_1\)，那么 (A) 立即给出
\(\gamma\notin\mathbb Q\)。这里的困难集中在两个可检验的对象上。

* 标准纯动机的周期范畴没有已知对象，其周期就是 \(\gamma\)。
* 允许指数周期后，必须先证明所选的正规化独立于截断、路径和局部坐标。

## 最自然的指数周期候选

对 \(N\geq0\) 令
\[
 I_N=\frac1{N!}\int_0^\infty\frac{e^{-x}x^N}{1+x}\,dx.
\]
分部积分给出
\[
 I_{N+1}=\frac{1-I_N}{N+1},\qquad
 I_0=eE_1(1)=e\int_1^\infty e^{-t}\frac{dt}{t}.
\]
这个积分族本身并不等于 \(\gamma-H_N\)。它满足
\[
 eE_1(1)=\sum_{j<N}(-1)^j j!+(-1)^N N!I_N,
\]
而 \(\gamma\) 只能通过另一个正规化积分或通过与调和数的有限组合接入。因此 \(\gamma\) 若被纳入指数周期范畴，应当通过一列扩张
\[
 0\longrightarrow E_N\longrightarrow M_N\longrightarrow\mathbf 1\longrightarrow0
\]
的延拓坐标出现。这里 \(E_N\) 是带连接
\(d-dx\) 的指数线，\(1+x=0\) 是额外的对数奇点。

## 张量化后真正需要的维数不等式

设 \(G_\gamma\) 是 \(M_\gamma\) 的张量自同构群，\(V_\gamma\) 是其比较实现。若存在两个向量
\(v_1,v_\gamma\in V_\gamma\)，使得
\[
\dim G_\gamma\geq2,
\qquad
\operatorname{per}(v_1)=1,
\qquad
\operatorname{per}(v_\gamma)=\gamma,
\]
并且周期猜想给出
\[
\operatorname{trdeg}_{\overline{\mathbb Q}}
\overline{\mathbb Q}(\operatorname{per}(V_\gamma))
\geq \dim G_\gamma,
\tag{B}
\]
那么 \(\gamma\in\mathbb Q\) 会使左边至多为零，和 (B) 矛盾。

这个论证只使用一个二维商对象。它比完整的 Schanuel 需求弱得多，但仍然依赖于 \(M_\gamma\) 和 (B) 的建立。

## 与 Schanuel 路线的接点

OpenAI 形式化路线的核心是把指数图的微分独立性转成
\[
\operatorname{trdeg}\,\mathbb Q(z_i,e^{z_i})
\geq \operatorname{rk}_\mathbb Q(z_i).
\]
在指数周期范畴中，相应的对象是若干指数线的直和及其张量积。群的直积给出预期维数，周期猜想把群维数传递到周期域的超越次数。

对 \(\gamma\) 而言，问题在于它并非有限个 \(z_i\)、\(e^{z_i}\)、代数数和对数的已知组合。它由无限阶正规化积分产生，所以需要一个新的“正规化指数周期对象”。在该对象建立以前，Schanuel 的微分独立性没有可用的有限维输入。

## 可证的无条件部分

由
\[
 I_{N+1}=\frac{1-I_N}{N+1}
\]
可知任意固定长度的相邻 \(I_N\) 线性组合都可化为 \(A_NI_N+B_N\)，其中 \(A_N,B_N\in\mathbb Q\)。所以有限阶递推本身不会产生第二个独立指数周期方向。

这说明张量化不能只重复相邻积分递推。必须加入新的奇点、无穷阶正规化，或一个真正的局部到实端比较定理。

## 研究判据

一条路线只有在同时提供下列两项时才可能推进到无理性证明。

* 给出有限秩的 \(M_\gamma\)，并证明其周期坐标确实包含 \(\gamma\)。
* 证明一个局部或动机的周期关系不会把 \(v_\gamma\) 降到 \(\mathbb Qv_1\)。

当前资料只完成了候选积分、局部素数幂模型和递推障碍。第二项仍然完全开放，因此目前不能宣称已经证明 \(\gamma\) 无理。
