# Siegel–Shidlovskii 在欧拉常数问题中的确切作用

令
\[
 A=\int_0^1\int_0^1e^{-xy}\,dx\,dy,
 \qquad
 B=\int_1^\infty\int_1^\infty e^{-xy}\,dx\,dy=E_1(1).
\]
Fresán–Jossen 的周期矩阵给出
\[
 A=\gamma+B.
 \tag{1}
\]

## 已知的无条件结果

展开积分得到
\[
 A=\sum_{n\ge0}\frac{(-1)^n}{n!(n+1)^2}.
\]
它是一个非平凡的 E-函数在代数点 \(1\) 的取值。Siegel–Shidlovskii 定理因此给出
\[
 A\notin\overline{\mathbb Q}.
\]

## 为什么不能推出 \(\gamma\) 无理

由 (1)，若假设 \(\gamma\in\overline{\mathbb Q}\)，只能得到
\[
 B=A-\gamma,
\]
所以 \(B\) 也是超越数。这与现有结果完全相容。

要产生矛盾，至少需要下列之一。

* 证明 \(A\) 与 \(B\) 之间不存在代数平移关系。
* 证明 \(B=E_1(1)\) 的取值与 \(A\) 的联合超越次数至少为二。
* 直接证明周期矩阵中的 \(\gamma\) 与 \(2\pi i\) 代数独立。

Siegel–Shidlovskii 只控制 E-函数族的函数域关系和相应的特殊值。\(E_1\) 在零点有对数奇点，因此不属于 E-函数类。它不能处理 (1) 中两个不同类型的周期之间的差。

## 与指数周期猜想的关系

指数周期猜想正是把这一步补成联合结论的猜想。对欧拉动机 \(M(\gamma)\)，它预测
\[
\operatorname{trdeg}_{\overline{\mathbb Q}}
\overline{\mathbb Q}(\gamma,2\pi i)=2.
\]
所以当前的无条件进展是 \(A\) 超越，条件性进展是 \(\gamma\) 超越，中间缺少的是指数周期的联合超越性。
