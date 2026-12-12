# 菱形的楔实空间交不能承载所需相位

ising-c4-02，Lacia。以下为 [扇区传播](sector.md) 的适用边界。只用 t13v 的[谱条件、楔模数据](../../20261211-ising-kac-fold/modular/wedge.md)及任意小菱形的真空循环性。假设均按上游候选处理。

## 一般障碍

对固定菱形 $D$，区分
$$
 K_{\rm alg}(D)=\overline{\mathcal A(D)_{\rm sa}\Omega}^{\,\mathbb R},
 \qquad
 K_{\cap}(D)=\bigcap_{\overline D\subset W}
                   \overline{\mathcal W(W)_{\rm sa}\Omega}^{\,\mathbb R}.
$$
前者包含于后者，本文不把 $\mathcal A(D)$ 的楔代数交识别搬到闭实空间上。令 $H$ 为时间生成元，$M^2=H^2-\mathbf P^2$ 为非负质量平方，$\Pi_\delta=\mathbf1_{[\delta,\infty)}(M)$。则对任意 $\delta>0$ 与任意实 $T$，
$$
 \overline{\operatorname{span}_{\mathbb R}
   \{U(te_0)K_\cap(D):t>T\}}
                       \ \supset\ \Pi_\delta\mathcal H .            \tag{1}
$$
右端是整个复子空间。

确实，$\Pi_\delta$ 与每一楔的模酉和反酉模共轭都对易，因为前者实现推移后的 Lorentz 推进，后者实现推移后的楔反射，质量对此不变。由楔标准实空间的 Tomita 不动性，$\Pi_\delta$ 保持 $K_\cap(D)$。设 $u$ 对 (1) 左端满足内积虚部为零。则对 $w\in K_{\rm alg}(D)$，
$$
                     b(t)=\langle u,U(te_0)\Pi_\delta w\rangle
$$
是支在 $[\delta,\infty)$ 的有限复测度的 Fourier 变换，且 $b-\bar b$ 在 $t>T$ 为零。后一函数的 Fourier 变换在 $(-\delta,\delta)$ 上为零。半轴支撑及该空隙迫使它恒为零。可将原函数左移 $T$ 后取下半轴上的 Fourier–Laplace 变换，在上半平面解析，并在该空隙与另一侧的零函数拼接。多作若干次原函数后用连续边值的解析拼接即可。于是 $b=\bar b$，再由相反谱支撑分离得 $b=0$。特别 $u\perp\Pi_\delta K_{\rm alg}(D)$，复循环性给 $\Pi_\delta u=0$。对闭实线性空间取两次内积虚部的正交补恢复自身，得到 (1)。

## 只保留磁单场仍有障碍

令 $\mathcal H_1$ 是所有单磁场真空波的复闭张成。若将 (1) 左边的 $K_\cap(D)$ 改成 $K_\cap(D)\cap\mathcal H_1$，右边可改为 $\Pi_\delta\mathcal H_1$。相同证明中令 $w=\phi(g)\Omega$，$g$ 是支在 $D$ 的实光滑窗。这些向量在 $\mathcal H_1$ 中复全，因消灭它们的向量给一个正能量分布，边界在开集为零则处处为零。$\mathcal H_1$ 对平移约化，故质量截断也在其中。

在这里实际切线的 $\mathcal H_1$ 无零质量部分。由标量两点的 Källén–Lehmann 表示，三维欧氏零质量分量若存在，会给 $G_X(r)$ 贡献正的 $c/r$，违背 $2\alpha>1$ 的远端上界。零动量常数项也由该界排除。等价地，零质量壳上的 Lorentz 不变测度只有零向量原子和光锥面不变测度，后者在轴上给 $\int_0^\infty e^{-rE}\,dE$。故让 $\delta\downarrow0$ 已得到整个 $\mathcal H_1$。

因而 [条件 (P)](condition.md) 若将未来区域内的自伴元磁测试放大成固定菱形楔实空间交沿未来时间的平移，甚至只取它与 $\mathcal H_1$ 的交，则 $e^{i\pi d}\xi_f$ 对全部 $\mathcal H_1$ 的虚部配对为零，迫使 $\xi_f=0$。此障碍在任意有限起始时间后都在。它同样适用于要求对每个实向量各有一个有限延迟的版本，因为对固定 $u$，各整数延迟给闭实线性条件，可在闭实空间上用 Baire。

## 尚可使用的缩小

若只要求在 $K_{\rm alg}(D)$ 上检验相位，与检验 $\mathcal A(D)$ 完全等价，由实闭包与线性即可。因被测源 $\xi_f$ 属于 $\mathcal H_1$，也等价于在 $\overline{P_1 K_{\rm alg}(D)}^{\,\mathbb R}$ 上检验，其中 $P_1$ 为磁单场复正交投影。此空间仍包含于 $K_\cap(D)\cap\mathcal H_1$，因为单场对各楔的模群和反酉均约化。但仅在 $K_{\rm alg}(D)\cap\mathcal H_1$ 上检验通常更弱，这里未得从该交回到投影像的论证。
