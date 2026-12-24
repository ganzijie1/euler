# 一个显式的权空间 (p)-进 Mellin 积分

## 定义

固定奇素数 (p)。令 (psi:mathbf Z_p	ooldsymbolmu_p) 是由 Dwork splitting function 给出的加法特征，令 (omega:mathbf Z_p^{\times}	ooldsymbolmu_{p-1}) 是 Teichmüller 特征，并写

\[
x=\omega(x)\langle x\rangle,
\qquad \langle x\rangle\in1+p\mathbf Z_p.
\]

对 (a=0,\ldots,p-2)，在 (s\in p\mathbf Z_p) 的邻域定义

\[
\mathcal G_{p,a}(s)
=\int_{\mathbf Z_p^{\times}}
\psi(x)\,\omega(x)^{-a}\,\langle x\rangle^s\,dx,
\]

其中 (dx) 是总质量为 (1) 的 Haar 测度，且

\[
\langle x\rangle^s=\exp\bigl(s\log_p\langle x\rangle\bigr).
\]

因为 (log_p\langle x\rangle\in pmathbf Z_p)，这个积分在 (s=0) 附近定义一个 (p)-进解析函数。

## 特殊值

(psi) 只依赖 (xmod p)，所以每个剩余类 (r+pmathbf Z_p) 上的积分质量是 (p^{-1})。于是

\[
\mathcal G_{p,a}(0)
=\frac1p\sum_{r=1}^{p-1}
\psi(r)\omega(r)^{-a}
=\frac1p\tau_p(\bar\omega^{-a}).
\]

Gross--Koblitz 公式因此给出

\[
\mathcal G_{p,a}(0)
=-\frac1p\pi^a
\Gamma_p\left(\frac a{p-1}\right).
\]

这一步是严格的有限层识别，原始公式见
[Gross--Koblitz](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/gross_koblitz.pdf#page=2)。

## 权空间斜率

对 (s) 求导可以在积分号内进行，得到

\[
\mathcal G'_{p,a}(0)
=\int_{\mathbf Z_p^{\times}}
\psi(x)\omega(x)^{-a}\log_p\langle x\rangle\,dx.
\]

由于 Gauss 和不为零，可以定义归一化斜率

\[
\mathcal L_{p,a}
:=\frac{\mathcal G'_{p,a}(0)}{\mathcal G_{p,a}(0)}.
\]

这是一个真正的权空间导数，而不是把离散参数 (a) 做形式差分。它是当前 (p)-进比较中可以直接计算和检验的局部量。

## 与 (Gamma_p) 导数的准确缺口

Gross--Koblitz 公式只确定 (mathcal G_{p,a}(0)) 的值。它没有自动确定

\[
\mathcal L_{p,a}
\stackrel{?}{=}
\text{某个 }
\frac{\Gamma_p'}{\Gamma_p}
\text{ 的特殊值}.
\]

要得到这样的等式，必须证明 (smapstomathcal G_{p,a}(s)) 是同一个 Dwork (F)-crystal 在权空间中的解析延拓，并且该延拓与 Gross--Koblitz 的特殊化相容。这个证明需要控制角色族的过收敛半径和边界项，目前尚未建立。

## 与 Euler 扩张坐标的目标关系

如果 (M(\gamma)) 的 filtered-φ 比较对象能被上述权空间族实现，那么最具体的目标是证明

\[
u_p=\mathcal L_{p,a}+c_{p,a}
\]

或证明 (u_p) 是有限个 (mathcal L_{p,a}) 的代数线性组合，其中 (c_{p,a}) 是 Tate 归一化项。此后才可以利用 (Gamma_p) 的对数导数或 Bharadwaj 的剩余类差值结果。

目前这份构造的确定成果是：

\[
\boxed{
\text{有限 Dwork 特殊值已识别，权空间导数已定义，二者与 }u_p	ext{ 的比较仍待证明}
}
\]
