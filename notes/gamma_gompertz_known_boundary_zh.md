# 欧拉常数与 Gompertz 常数的已知无条件边界

令
\[
 \delta=eE_1(1)=\int_0^\infty\frac{e^{-x}}{1+x}\,dx.
\]
定义 E-函数
\[
 \mathcal E(z)=\sum_{n\ge1}\frac{(-1)^n z^n}{n\,n!}
\]
以及 \(e^{-z}\)。由指数积分的展开可得
\[
 \mathcal E(1)=-\gamma-\frac{\delta}{e}.
 \tag{1}
\]

\(\mathcal E(z)\) 与 \(e^{-z}\) 在 \(\mathbb Q(z)\) 上代数独立。Siegel–Shidlovskii 定理于是给出
\[
 e^{-1},\ \mathcal E(1)
\quad\text{代数独立}.
\tag{2}
\]
如果 \(\gamma\) 和 \(\delta\) 都是代数数，那么 (1) 会给出 \(\mathcal E(1)\in\overline{\mathbb Q}(e^{-1})\)，与 (2) 矛盾。因此
\[
 \boxed{\gamma,\delta\text{ 至少有一个是超越数}.}
\]

这正是 Rivoal–Pilehrood–Pilehrood 的无条件结果。它不能判断哪一个超越，更不能推出 \(\gamma\) 无理。

## 对当前路线的意义

这条结果已经完成了一半的“联合周期”任务。一个 E-函数方向 \(\mathcal E(1)\) 与一个指数积分方向 \(E_1(1)\) 之间存在明确线性关系，且 E-函数方向与 \(e^{-1}\) 的联合独立性已知。

要得到 \(\gamma\) 本身的无理性，还需要排除以下分支：

* \(\gamma\) 代数而 \(\delta\) 超越
* \(\gamma\) 超越而 \(\delta\) 代数

现有方法只能排除两者同时代数。指数周期猜想对欧拉动机给出的二维群维数，正好同时排除这两种分支，并进一步给出 \(\gamma\) 与 \(2\pi i\) 的代数独立性。
