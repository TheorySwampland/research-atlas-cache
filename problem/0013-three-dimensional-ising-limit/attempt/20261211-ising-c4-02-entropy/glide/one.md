# 一枚点波的平移逼近判据

Lacia，`ising-02`。使用[整锥保持单磁空间的刚性](reduce.md)、[整锥图和真空支撑](../axis.md)、[正质量坐标](../ray/speed.md#用整锥模群平凡化正质量谱)及其候选前提，模型同前。全程取磁场网。此处不假设模期望有限或真空事先对未来锥分离。

## 一项条件

记 $M$ 为全未来锥磁场代数，$R$ 是其闭图投影的第一对角块，$U(y)$ 是时空平移。令 $\psi=X(i e_0)\Omega$，定义
$$
   \mathfrak d(X)=\operatorname{dist}
         \left(\psi,\overline{\operatorname{span}_{\mathbb C}
             \{ U(y)(1-R)\psi:y\in\mathbb R^{1+2}\}}\right).
$$
则
$$
              \boxed{\qquad
               \mathfrak d(X)=0\quad\Longrightarrow\quad
                          X\text{ 为整场固定点}.
                  \qquad}                                         \tag{1}
$$
平移可限于任意非空实开集中的稠密可数子集，由强连续性和正能量唯一性。若在每枚实际切线得到这一标量为零，则完整 C。尚未得到该零值。

## 真空支撑

令 $e$ 为 $\overline{M'\Omega}$ 的投影。由[真空支撑识别](../axis.md#由单场波得到真空分离)，$1-e=\mathbf1_{\{1\}}(R)$。故 $(1-R)\psi\in e\mathcal H$。对未来 $y$，$U(-y)e\mathcal H\subset e\mathcal H$，这是因为向未来移锥只会缩小代数。对 $\eta\perp e\mathcal H$ 与 $\xi\in e\mathcal H$，$\langle\eta,U(y)\xi\rangle$ 在过去锥恒零，正能量给全部实 $y$ 恒零。故 $e$ 与全部平移交换。于是 $\mathfrak d(X)=0$ 蕴含 $\psi\in e\mathcal H$。

$\psi$ 的平移闭张成是整个单磁空间 $\mathcal H_1$，因为其谱函数 $e^{-E}$ 在正能量谱上不为零，而单磁平移谱重数一。因此 $e$ 固定全部单磁波，由[原轴图的磁乘积归纳](../axis.md#由单场波得到真空分离)，真空对 $M$ 分离。

## 整锥标准时磁谱与 Lebesgue 等价

这一节只用整锥标准。令 $V_s=e^{isD}=\Delta_M^{-is/(2\pi)}$。由 $V_s U(y)V_s^*=U(e^s y)$，正质量部分在质量轴的谱型与 Lebesgue 测度等价。即将一份等价有限测度在对数质量上按正 Gaussian 密度平均。进一步按 [ray 的正质量坐标](../ray/speed.md#用整锥模群平凡化正质量谱)，在正质量 $m=e^x$ 和单位未来速度 $v=p/m$ 上可取表示
$$
         \mathcal H_{>0}
            =L^2(\mathbb R,dx;\mathcal N_0),
               \qquad (V_s\xi)(x)=\xi(x+s).
$$
这里 $\mathcal N_0$ 包括速度和内部重数。联合动量的谱型与 $dm\,d\omega(v)$ 等价，$d\omega$ 为单位未来双曲面的不变量。具体在该稿的 $b,k,m$ 坐标，正质量部分先有 $db\,dk\,dm/b$ 乘固定重数空间，换为速度和 $x$ 后乘相应正权的平方根即可。

任一非零的 $\xi\in\mathcal H_{>0}\cap\operatorname{Dom}e^{-\pi D}$ 作为 $x$ 的向量值函数几乎处处非零。确实取一个非零的标量分量，因 $e^{-\pi t}\widehat\xi(t)\in L^2$，它是宽 $\pi$ 上条带的 Hardy 二次边值。不能在正测度集上为零。为说明所用唯一性，按[无权轴图 (2)](../axis.md#时间轴的比较图)取参考共轭 $i$ 乘数值共轭。该域中每个标量函数经 $m=e^x$ 和平方根 Jacobian 搬到 $dm$ 后，是一份上半平面 Hardy 二次函数在正实轴的限制。将半平面映到单位盘并乘导数的平方根，圆盘 Hardy 函数若非零，取一枚内点为圆心且函数值非零。$\log|f|$ 的圆平均有共同下界，由次平均性质，正部由二次上界控制，故负部也有共同一次上界。沿二次收敛的边值子列用 Fatou 即排除边界正测度零集。

取支在全未来锥的实磁测试，使 $X(f)\Omega\ne0$。该波属于 $\operatorname{Dom}e^{-\pi D}$，因其在实锥图中。它无零质量部分，故上述论证适用。若单磁 $\rho$ 在正测度质量集上为零，则该波在该集的全部速度分量均为零，矛盾。反向绝对连续由整个正质量空间的谱型给出。因此 $\rho\sim dm$。这一证明不要求 $V_s$ 预先保持 $\mathcal H_1$。

## 由一枚向量到全部单磁空间

设 $\eta=(1-R)\psi$。因 $R=(1+e^{-2\pi D})^{-1}$，而 $V_s$ 保持正质量谱，$\eta$ 也只在此谱上。在联合动量及其重数表示中，$\psi(p)$ 对几乎处处正质量动量都非零，由刚证的质量等价和单磁点波 $e^{-E}$ 得到。平移逼近给 $\psi(p)$ 与 $\eta(p)$ 几乎处处平行。具体地，一列平移的线性组合在动量侧只是标量函数乘 $\eta$，范数收敛可取逐点收敛子列。因 $\psi$ 几乎处处非零，反过来也有 $\eta$ 属于 $\psi$ 的平移闭张成，即 $\eta\in\mathcal H_1$。于是 $R\psi\in\mathcal H_1$。

$R$ 与保向保时 Lorentz 群对易，也与任意有界速度乘子 $g(p/m)$ 对易，后者由 $V_s$ 只改变动量倍率得到。$\mathcal H_1$ 对两者不变。因此 $R$ 将
$$
         g(v)\,U(\Lambda)\psi
$$
送入 $\mathcal H_1$，其中 $U(\Lambda)$ 表 Lorentz 酉作用。这些向量在 $\mathcal H_1$ 稠密。确实其单磁谱函数为 $g(v)e^{-m v\cdot u}$，$u$ 取遍单位未来双曲面。取 $u$ 的可数稠密集及有界紧支 $g$，若有正交向量，则几乎处处 $v$ 上该向量关于 $m\,d\rho(m)$ 的 Laplace 变换在 $v\cdot u$ 的稠密集上为零。对 $m$ 用 Cauchy 和质量上盖，该变换在右半平面全纯。故它在 $[1,\infty)$ 全为零，Laplace 唯一性即得原向量零。于是 $R\mathcal H_1\subset\mathcal H_1$，结合已证真空分离，按[单磁模群刚性 (1)–(2)](reduce.md#命题)得 (1)。

特别地，对事先已知真空分离的一枚切线，仅 $R\psi\in\mathcal H_1$ 就足够。若只知 $k_X(1/2)<\infty$，可先用[有限模期望推出分离](../ray/cone.md#单磁图)，再用此项。
