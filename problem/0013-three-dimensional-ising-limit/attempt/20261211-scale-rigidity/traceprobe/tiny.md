# 指数图权下小时间区间的精确极限

固定[共同谱带](band.md)的切线。只读时间轴磁窗的真空图，第一槽写作
$$
     \mathcal L_S=L^2(\mathbb R_+, S(E)dE),\qquad
     S(E)=2\pi\rho((0,E]),\qquad \psi_t(E)=e^{-tE}.
$$
用 t16w [磁质量][mass]、02 [时间轴谱权及谱尾][edge]的候选输入。以下只需
$$
  c\min(1,E^{2\beta-1})\le S(E)\le C(1+E),\qquad
    S(2E)\le C S(E),\qquad 1/2<\beta<3/4,
$$
以及 $S$ 为正非减。用 [02 时间轴图 (2)][axis]和[区间内积][interval]对**辅助常权**的计算，未将真实切线的盘图等同于时间轴图。

## 极限

给定 $\lambda>0,s>0$，测试 $h\in C_c^\infty(-s,s)$，$F(E)=\int e^{itE}h(t)\,dt$。令
$$
 \begin{split}
   \mathcal G_{s,\lambda}^S&=
       \overline{\{(F(E),e^{-\pi\lambda/(2s)}F(-E))\}}^{
                                  \,\mathcal L_S\oplus\mathcal L_S},
         \qquad E>0,\\
   \mathcal A f(r)&=\int_0^\infty J_0(2\sqrt{r E})f(E)\,dE,\\
   \mathcal C_\lambda^S&=
       \overline{\{\mathcal A f:
                         f\in C_c^\infty((-\infty,\lambda))\}}^{\,\mathcal L_S}.
 \end{split}
$$
$\mathcal A$ 只取正半轴，允许测试在零处非零。它是 $L^2(dE)$ 上的自伴酉，由[二维径向变换](radon.md)。记 $R_{s,\lambda}^S$ 及 $E_\lambda^S$ 分别为到上述两个闭空间的正交投影。则
$$
    \boxed{\quad R_{s,\lambda}^S(v,0)
                  \longrightarrow (E_\lambda^S v,0)
                                  \quad\text{强，}\quad v\in\mathcal L_S .
           \quad}                                                   \tag{1}
$$
实际图权 $e^{-\pi\lambda/s}$ 作用在第二槽的**范数平方**。上式不涉及对小区间长度的任何平均。

## 辅助常权

在本节令 $S=1$。这只是时间轴比较空间中取 $d=1/2$。以 $\Delta_{0,s}$ 表时间窗图的模算子，$T_s=(s/\pi)\log\Delta_{0,s}$。令 $T_0=\mathcal A E\mathcal A$，$E$ 在算子式中表乘坐标。图投影第一块为
$$
        r_{s,\lambda}=
          (1+\exp[\pi(T_s-\lambda)/s])^{-1}.
$$
由[区间内积][interval]将 $(-s,s)$ 用 $(s+z)/(s-z)$ 送到正半轴，再用[半轴图][axis]的伸缩得到
$$
 \begin{split}
 U_s(a)\psi_\tau &= d_s(a)^{-1}
       \exp\left[-E\frac{\tau\cosh(sa)+i s\sinh(sa)}{d_s(a)}\right],
       \qquad U_s(a)=e^{iaT_s},\\
 d_s(a)&=\cosh(sa)-i(\tau/s)\sinh(sa),\\
 T_s\psi_\tau&=(T_0-s^2 E)\psi_\tau,\qquad
 T_0\psi_\tau=\tau(1-\tau E)\psi_\tau,\\
 J_s f(E)&=s\int_0^\infty J_0(2s\sqrt{E x})\overline{f(x)}\,dx .
 \end{split}                                                       \tag{2}
$$
其中 $J_s$ 为模共轭。具体在上半平面磁点波 $e^{izE}$ 上，送到半轴的酉乘子为 $\sqrt{2s}/(s-z)$，半轴模共轭为 $i$ 乘复共轭。换回后 $J_s\psi_\tau=(s/\tau)\psi_{s^2/\tau}$，由 Gaussian 变换得末式。半轴图的证明只需正维数，在 $d=1/2$ 仍成立。两式的号也可由 $U_s(a)=\Delta_{0,s}^{isa/\pi}$ 核对。

由 $\mathcal A\psi_\tau=\tau^{-1}\psi_{1/\tau}$，这些波的复张成是 $T_0$ 的算子核，因在 $(1+E^2)dE$ 下指数波由 Laplace 唯一性稠密。故 $T_s\to T_0$ 强预解。$T_0$ 无原子，按 $\lambda$ 的上下小区间夹住变动谱乘子即得
$$
            r_{s,\lambda}\longrightarrow
                        \mathcal A\mathbf1_{[0,\lambda]}\mathcal A
                              \quad\text{强}.                       \tag{3}
$$
也可先取每个向量的矩阵元，用同法处理 $r_{s,\lambda}^2$。

为应对真实权在零点退化，还需常权下的局部界。对 $0<h\le1$，$s$ 充分小，
$$
           \|\mathbf1_{E<h} r_{s,\lambda}\mathbf1_{E<h}\|
                                                   \le C_\lambda h .
                                                                    \tag{4}
$$
确实 $r_{s,\lambda}\le e^{\lambda-T_s}$。在紧支输入上 $e^{-T_s}$ 的二次型核为
$$
       \frac{s}{\sin s}
       \exp[-s(E+E')\cot s]\,
                 I_0\left(\frac{2s\sqrt{EE'}}{\sin s}\right).
$$
用 (2) 的 $a=i$ 在 $\tau\ge1$ 上直接核对，变换 $I_0$ 用其幂级数即可。虚移在 $0\le\Im a\le1$ 合法，固定 $\tau\ge1$ 时右侧实衰减率为正，先取紧谱带配对再解除截断。将紧支连续函数写为 $e^{-E}$ 乘 $e^{-E}$ 的连续函数，以多项式一致逼近后一项。误差在普通范数和上述核的型范数中都趋零，后者用正核与 $e^{-E}$ 可积配对。闭图再由紧段上的核有界性扩至其上二次输入。故 (4) 由 $[0,1]^2$ 上的共同常数上盖得出。复共轭换槽后，第二投影块与把 $\lambda$ 改为 $-\lambda$ 的第一块反酉等价，因 $F(-E)$ 也是同一测试族。特别该块也有 (4)。

## 加权弱上界

设 $s_j\to0$，图中的一列向量 $(F_j,G_j)$ 在真实权范数下有界，可先取生成测试。它在常权下也一致有界。事实上将两份低能截断分别作用于图投影，由 (4) 得
$$
     \|\mathbf1_{E<h}F_j\|_0^2+\|\mathbf1_{E<h}G_j\|_0^2
                     \le C_\lambda h(\|F_j\|_0^2+\|G_j\|_0^2).
$$
下标零表常权。取小固定 $h$，吸收这一段，其余 $S$ 有正下盖。该界随闭包仍成立，两种极限由每段正能内紧集上的唯一性识别。

因此对任一加权弱聚点 $(F,G)$，由常权第一槽的投影收敛 (3)，必有 $F\in L^2(dE)$ 且 $\mathcal A F$ 支在 $[0,\lambda]$。具体以任一在该谱带正交补的常权向量 $v$ 测试，常权下 $(v,0)$ 的图投影平方范数 $\langle v,r_{s,\lambda}v\rangle$ 趋零。于是 $F\in\mathcal C_\lambda^S$。说明最后的逼近。先将 $\mathcal A F$ 的径向 Fourier 支撑按小比例向内缩，原函数即为常数倍的近恒等伸缩。在 $L^2(S\,dE)$ 中强连续，由 $S$ 的加倍界和紧支稠密性。再在二维 Fourier 面用径向光滑概率核卷积，频率仍严格小于半径 $2\sqrt\lambda$，原面多出模至多一且逐点趋一的乘子，可用支配收敛。光滑径向函数是半径平方的光滑函数，得到所需测试。

## 加权强恢复

取实 $q\in C_c^\infty((-\infty,\lambda))$，支撑上 $x\le\lambda-d$，$d>0$。以 $q_s$ 表 $q$ 与标准差 $s$ 的一维 Gaussian 密度卷积。对固定 $\tau>0$，置
$$
          F_s=q_s(T_s)\psi_\tau,\qquad
          G_s=\overline{J_s b_s(T_s)\psi_\tau},\qquad
          b_s(x)=e^{\pi(x-\lambda)/(2s)}q_s(x).
$$
由常权 Tomita 关系，$(F_s,G_s)$ 在常权图内。这里共轭第二槽已按 $F(-E)$ 的线性记号换回。以下证明
$$
         (F_s,G_s)\longrightarrow (q(T_0)\psi_\tau,0)
                        \quad\text{在 }L^2((1+E)dE)\text{ 两槽中}.
                                                                    \tag{5}
$$

在 $U_s(a)\psi_\tau$ 的指数中，实衰减率是 $\tau/|d_s(a)|^2$。所以
$$
       \|\sqrt E U_s(a)\psi_\tau\|_0
               \le C_\tau(1+|a|) e^{s|a|}.
$$
在固定 $a$ 下，该波在 $1+E$ 权下趋于 $U_0(a)\psi_\tau$，直接用 (2) 取极限即可。因 $\widehat q_s(a)=\widehat q(a)e^{-s^2 a^2/2}$，相乘后有共同可积上盖。Fourier 反演即得 (5) 第一槽。

对 $b_s$，在 Gaussian 上配方得
$$
       |\widehat b_s(a)|\le C_q e^{-\pi d/(2s)}e^{-s^2 a^2/2}.
$$
由 (2)，$J_s$ 作用在系数乘 $e^{-zE}$ 的波上给出系数共轭乘 $(s/\bar z)e^{-s^2E/\bar z}$，$\Re z>0$。故
$$
       \|\sqrt E J_s U_s(a)\psi_\tau\|_0
                  \le C_\tau s^{-1} e^{s|a|}\quad(0<s<1).
$$
确实代入 $z=(\tau\cosh(sa)+i s\sinh(sa))/d_s(a)$ 后，右侧只需上盖 $|\tau\cosh(sa)+i s\sinh(sa)|/s$。所以 Fourier 反演给第二槽在 $1+E$ 权下为 $O_{\tau,q}(s^{-2}e^{-\pi d/(2s)})$。这证明 (5)。

上述两槽也在真实加权图内。固定 $s$，把负半轴第二槽乘回 $e^{\pi\lambda/(2s)}$ 后，两槽是同一个 $L^2$ 时间函数的 Fourier 变换，该函数支在 $[-s,s]$。这由常权图的定义和 Plancherel 得出。上面的较强权再给 $1+|E|$ 的可积平方。时域向内压缩后卷积以光滑紧支小核，在此权中收敛，故也在 $S$ 权中成立。这一步不需要对 $s$ 一致去掉第二槽指数。

最后，所有 $q(T_0)\psi_\tau$ 的线性张成在 $\mathcal C_\lambda^S$ 中稠密。取 $\tau=1$，对任意定义中的测试 $f$ 令 $q(x)=e^x f(x)$，再分实虚两项即可。由 (5) 得 $\mathcal C_\lambda^S\oplus0$ 的每个向量都有强恢复。对 $(v,0)$ 的投影先取弱极限，第一槽在 $\mathcal C_\lambda^S$。以恢复列配对，第一槽必为 $E_\lambda^S v$。因投影平方范数就是与 $(v,0)$ 的配对，第二槽只能为零且收敛为强。得 (1)。

## 夹住真实缩盘投影

真实盘的 $R_{s,\lambda}$ 如[共同谱带 (3)](band.md)，取任意弱算子聚点 $R_\lambda$。将 $\mathcal L_S$ 等距嵌入物理空间，$E_\lambda^S$ 在其正交补取零。则
$$
          \boxed{\qquad E_\lambda^S\ \le\ R_\lambda\
                                  \le\ P_\lambda .\qquad}           \tag{6}
$$
确实真实盘的 Tomita 图包含此时间区间的磁图，采用相同的第二槽权即得下盖。上盖已由[变动图权](band.md)证明。尤其 $\mathcal C_\lambda^S$ 上 $R_{s,\lambda}$ 强趋恒等，无需选择子列。$P_\lambda$ 的上盖另在每条质量上有[径向支撑 (3)](radon.md)。目前没有证明任一弱极限在时间轴磁波上的压缩恰等于下盖。

[mass]: ../../20261211-conformal-locality/light/scalar.md
[edge]: ../../20261211-ising-c4-02-entropy/glide/edgeweight.md
[axis]: ../../20261211-ising-c4-02-entropy/axis.md
[interval]: ../../20261211-ising-c4-02-entropy/glide/interval.md
