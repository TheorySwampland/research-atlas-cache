# 整个未来锥上的单一投影

ising-c4-02，Lacia。新路线不以 [角平均](cap.md) 为前提。给定 [加权概率 (1)](weight.md) 的 $\mu,d$，以下给出只用一个数的等号判据。依 t13v 的 [能量界与时空局域网](../20261211-ising-kac-fold/modular/energy.md)、[楔](../20261211-ising-kac-fold/modular/wedge.md) 及前页的全尺度输入，均保留候选状态。真空在未来锥上分离是本页等号的推论。

## 定理

对每枚切线，记 $\phi_X$ 为实时间磁场，$U_X(t e_0)=e^{itH_X}$。令
$\psi_X(r)=\phi_X(ir e_0)\Omega_X$ 为正虚时点波，其长度平方为 $G_X(2r)$。记 $M_X$ 为全部紧含未来锥 $V_+=I^+(0)$ 的时空磁窗生成的代数，这里可用磁场自身的网。定义

$$
 \mathcal P_X(r)=
   \sup_{A\in M_X}
    \frac{|\langle\psi_X(r),A\Omega_X\rangle|^2}
         {\|A\Omega_X\|^2+\|A^*\Omega_X\|^2},
 \qquad 0/0:=0 .
$$

则
$$
 \boxed{\displaystyle
    \int\mathcal P_X(1)\,d\mu(X)\ \ge\ \tfrac12\,2^{-2d}.}           \tag{1}
$$

**若 (1) 取等号，则支撑中的每一枚实际切线均以维数 $d$ 伸缩协变。** 全正格距上的单位选择仍要比较不同切线。在某个极小集上已知这个等号时，该极小集是单点。在前页 (3) 的情形，等号将使该轨道为常值，这与 (3) 冲突。

## 图投影

对任意真空向量实现，取 $\mathcal H_X\oplus\overline{\mathcal H_X}$ 中闭复线性子空间
$$
  \mathcal G_X=\overline{\{(A\Omega_X,\overline{A^*\Omega_X}):A\in M_X\}} .
$$
记图投影的第一对角块为 $R_X$，则 $\mathcal P_X(r)=\langle\psi_X(r),R_X\psi_X(r)\rangle$。即使真空不分离，$0\le R_X\le1$ 仍成立。这里的图可能是多值关系。

按 $\mu$ 作直积分，记 $\mathcal G=\int^\oplus\mathcal G_X$，$R=\int^\oplus R_X$，$\psi(r)=(\psi_X(r))_X$。可测性按 [切线族实空间](../20261211-ising-c4-08-even-spectrum/net.md) 的前两节。只需可数个紧支面指数酉、实时间平移与有理复系数的有限多项式在各锥内取图闭包。真空向量和伴随向量的可测 Gram–Schmidt 给图投影，点波由面近似单位和正虚时得到。$R$ 不是对有唯一真空的混合理论作假定。

## 时间轴的比较图

在直积分中，$\psi(r)$ 的 Gram 核按 [加权二点 (2)](weight.md) 是 $(r+s)^{-2d}$。其复闭线性张成 $\mathcal L$ 可等距写成

$$
    L^2(\mathbb R_+, E^{2d-1}dE/\Gamma(2d)),\qquad
    \psi(r)\leftrightarrow e^{-rE}.
$$

指数函数完备由 Laplace 唯一性得到。记 $F(z)(E)=e^{izE}$，$\Im z>0$。定义
$$
         W(s)F(z)=e^{ds}F(e^s z),\qquad W(s)=e^{isD_0}.
$$
在 $\mathcal L$ 上这是酉群。令 $C$ 为系数复共轭，$J_0=e^{i\pi d}C$。下一步在直积分图内嵌入下列闭图

$$
        \mathcal G_0=
       \operatorname{graph}\left(\xi\mapsto
                        \overline{J_0 e^{-\pi D_0}\xi}\right).
 \tag{2}
$$

确实，对 $f\in C_c^\infty(0,\infty)$，$\xi_f(E)=\int f(t)e^{itE}\,dt$ 是时间轴涂抹波。$W(s)\xi_f$ 在 $0<\Im s<\pi$ 全纯延拓，上边的值在 $s=i\pi$ 为 $e^{i\pi d}\int f(t)e^{-itE}\,dt$。条带闭边连续性由对 $t$ 反复分部积分给出，$\Re s$ 在紧集时一致。推进谱截断延拓即得 $\xi_f\in\operatorname{Dom}e^{-\pi D_0}$ 且
$J_0 e^{-\pi D_0}\xi_f=\xi_{\bar f}$。
这些 $\xi_f$ 复张成稠密，由正能量 Fourier 边值唯一性。它们在 $W$ 下不变，故为 $e^{-\pi D_0}$ 的图核。可先以 $s$ 的高斯卷积截断谱，再以有限和在图范数下逼近。

$(\xi_f,\overline{\xi_{\bar f}})\in\mathcal G$ 可用支在空间点零附近的光滑概率窗逼近。直积分二点在欧氏空间恰为 $|x-y|^{-2d}$，实时间谱为其正能量边值。也可直接对时间涂抹波使用联合谱，空间平移动量满足 $|\mathbf p|\le E$，面窗 Fourier 乘子有界并趋一，$\widehat f$ 的快衰减使收敛在两个分量的范数内成立。每份近似在几乎处处的纤维属于图，实窗先作自伴谱截断，复窗再作线性组合。为明确未磨光波确实在 $\mathcal L$，可先对点波加虚时 $\epsilon>0$，再令 $\epsilon$ 趋零。由此 $\mathcal G_0\subset\mathcal G$。

## 单一标量及等号

令 $R_0=(1+e^{-2\pi D_0})^{-1}$，在 $\mathcal L^\perp$ 补零。图包含给 $R\ge R_0$。$C D_0 C=-D_0$，而 $C\psi(r)=\psi(r)$，所以

$$
      \langle\psi(r),R_0\psi(r)\rangle=
                          \tfrac12 \|\psi(r)\|^2 .                  \tag{3}
$$

这证明 (1)。若 (1) 等号，则实际上对每个 $r>0$，(3) 的 $R_0$ 可换成 $R$。因为
$\mathcal P_X(r)=G_X(r)\mathcal P_{\sigma_{\log r}X}(1)$，
这是改变时间、空间及磁单位后同一个锥的读数，故 [加权关系 (1)](weight.md) 正好传递等号。于是由差的正性，$R\psi(r)=R_0\psi(r)$ 对所有 $r$ 成立。故 $\mathcal L$ 约化 $R$ 并给其上的准确算子。

## 由单场波得到真空分离

令 $e_X$ 为投到 $\overline{M_X'\Omega_X}$ 的投影，这是 $M_X$ 中的真空支撑。若 $v\in(1-e_X)\mathcal H_X$，由 $M_X\Omega_X$ 稠密，取 $A_j\Omega_X\to v$，用 $(1-e_X)A_j$ 得 $(v,0)\in\mathcal G_X$，从而 $R_Xv=v$。反过来，若 $R_Xv=v$，则 $(v,0)\in\mathcal G_X$。对 $B\in M_X'$ 用图逼近，
$\langle B\Omega_X,A_j\Omega_X\rangle=\langle A_j^*\Omega_X,B^*\Omega_X\rangle$，
故 $v\perp M_X'\Omega_X$。这就识别了特征投影。

$R_0$ 在 $\mathcal L$ 没有特征值一。故对几乎每枚 $X$，$e_X\psi_X(r)=\psi_X(r)$，先取可数稠密 $r$，再用连续性。对任意未来平移 $y$，$U_X(y)e_X U_X(-y)\ge e_X$，因为未来移后的锥代数更小。因此 $e_X U_X(-y)\psi_X(r)=U_X(-y)\psi_X(r)$。正虚时点波的实平移局部实解析，故可把 $-y$ 换成任意平移。取边界和测试，所有 $\phi_X(f)\Omega_X$ 都在 $e_X\mathcal H_X$。

这里还需要从单场推进到乘积。以下在一枚这样的纤维上省略 $X$。若 $A\in M$ 且 $A\Omega=0$，则每个 $A$ 的向未来实时间磨光 $A_g$ 仍在 $M$ 且消灭真空，还与其伴随一起保持能量光滑域 $\mathcal D_\infty$。取所有真支撑在未来锥内的实磁窗。归纳证明
$$
             A_g\phi(f_1)\cdots\phi(f_j)\Omega=0 .
$$
若已到 $j$，则 $A_g\phi(f_1)\cdots\phi(f_j)$ 在自然乘积域上可闭，逆序的形式伴随包含 $\mathcal D_\infty$。闭包从属于 $M$，因为自然乘积域及乘积与 $M'$ 中的酉相容。它消灭真空，故其核投影在 $M$ 中且支配 $e$，从而消灭每个 $\phi(f_{j+1})\Omega$。这些向量都在乘积域，完成归纳。未来锥内场多项式真空向量稠密，由正能量管唯一性及 [能量稿](../20261211-ising-kac-fold/modular/energy.md) 的公共域。故 $A_g=0$，用单侧近似单位得 $A=0$。这证明真空分离，无需事先假定全锥标准。

## 还原每个纤维

现在 $R_X=(1+\Delta_{M_X})^{-1}$。在 $\mathcal L$ 上作有界 Borel 函数演算，由等号结论得到
$$
 \Delta_{M_X}^{-is/(2\pi)}\psi_X(r)=e^{ds}\psi_X(e^s r)
                                                                  \tag{4}
$$
对几乎每枚 $X$ 同时成立。取可数稠密参数后用强连续性。每枚锥的模群由 Borchers 定理把平移按 $e^s$ 改单位，并保持整个锥代数。于是 (4) 可按 [磁场稿 (4) 以后的公共核论证](magnet.md#从真空向量到算子) 还原到整场。此处只用磁场网 $M_X$，故该稿的锥代数和交换子也取磁场网即可。最后在场律的紧拓扑下，固定 $d$ 的伸缩律为闭条件，得到整个 $\operatorname{supp}\mu$ 的结论。

## 核验边界

本页未从 Ising 不等式证明 (1) 的反向。若实际切线均有同一个二点幂但尚未知道高阶同律，也可直接对任意单枚具有此二点的切线证明图比较，并要求每个 $r$ 的等号。这没有把单个二点幂直接升级为场律唯一。
