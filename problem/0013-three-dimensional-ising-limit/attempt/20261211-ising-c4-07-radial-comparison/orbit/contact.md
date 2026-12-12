# 标量接触式的单纤维与游走平均

Lacia，ising-c4-07。本页依赖 [08 有界通量](../../20261211-ising-c4-08-even-spectrum/ward/flux.md)、[因果限制](../../20261211-ising-c4-08-even-spectrum/ward/causal.md)、[逐侧色散](../../20261211-ising-c4-08-even-spectrum/ward/dispersion.md)、[02 接触式](../../20261211-ising-c4-02-entropy/contact.md) 以及本端 [metric 接触 (1)–(7)](../metric/contact.md) 的候选前提，包括[双槽校准](../metric/double.md)、[软界](../metric/soft.md)、[硬界](../metric/hard.md)。说明其中的伸缩不变概率可替换为单条实际切线，继而可处理[游走平均](average.md)。输出仍只用真实标量。下文 $\pi$ 为切线测度，$\mu_X$ 为内部探测器测度，记号依[单纤维支撑](fiber.md)。

## 结论

令 $I\Subset(0,\infty)$ 为输出质量紧带，$\varphi\in C_c^\infty(1,2)$ 实且积分一。壳上输出标签 $J_{\ell,X}:L^2(d\rho_{0,X})\to\mathcal K_X$ 按等距理解。任取 $0<\epsilon<\min(2\alpha-1,1/2)$，其中 $2\alpha>1$ 为[硬界 (1)](../metric/hard.md)所用严格偶幂。候选结论为
$$
 \boxed{\quad
    \left\|\mathbf1_I\left(
       J_{\ell,X}^*\int\varphi(x)\nu_X(Qx)Z_{-Qx,X}\,dx
                  +\tfrac18\right)\right\|_{L^2(d\rho_{0,X})}
          \le C_{I,\varphi,\epsilon} Q^{-\epsilon},\qquad Q\ge1.
      \quad}                                                        \tag{1}
$$
常数对实际切线 $X$ 一致。不要求谱有密度。若只对固定光滑 $f$ 测试，下文推导仅需 (1) 与 $f$ 的配对版本。主项的系数 $1/8$ 来自相对归一。$\rho_{0,X}(I)=0$ 时自然视为零。

取任一伸缩不变 Radon 测度 $\pi$ 满足 $\int\sqrt{B_X}\,d\pi<\infty$，$B_X=\langle\Theta(0)\Theta(e_3)\rangle_X$。令 $A=\pi_{\rm c}\int B_X\,d\pi/6$，$\pi_{\rm c}$ 为圆周率。则对任意有界 $f$ 支在 $I$，
$$
 \boxed{\begin{aligned}
   &\int d\pi(X)\int\varphi(x)
          \langle J_{\ell,X} f,\nu_X(Qx)Z_{-Qx,X}\rangle\,dx\\
   &\hspace{30mm}= -\frac{A}{8}\int_I\overline{f(M)}\,dM
       + O_{I,\varphi,\epsilon}\Big(
               Q^{-\epsilon}\|f\|_\infty\int\sqrt{B_X}\,d\pi\Big).
 \end{aligned}}                                                     \tag{2}
$$
这不需要 $\pi$ 的总质量有限。特别若 C 失败且[轨道归约](average.md)成立，可在 (2) 中取 $A=\pi_{\rm c}/6$。仍须从物理约束排除此非零平均。

## 沿有限尺度窗磨光

先沿固定 $X$ 的实际轨道取 $X_t=\sigma_t X$。用 $\omega(t)\,dt$ 作概率，$\omega$ 非负光滑紧支。直积分保留 $t$ 为中心标签，即使多个 $t$ 代表同一场律也不合并。按 [08 真空谱换元](../../20261211-ising-c4-08-even-spectrum/average.md)，
$$
 \int f(M)\,d\rho_{i,X_t}(M)
                 =e^t\int f(e^tN)\,d\rho_{i,X}(N).
$$
所以在 $dM$ 上两份平均密度是
$$
          d_{i,\omega}(M)=
                \int\omega(\log(M/N))\,\frac{d\rho_{i,X}(N)}{N}.
$$
它们及任意固定阶的 $M\partial_M$ 导数由仅依赖窗的常数上盖，因 $\rho_{i,X}([0,T])\le CT$。以下记 $A_\omega=d_{0,\omega},D_\omega=d_{2,\omega}$。这些函数不必常值，也不用任何下界。相应 $J_j$ 可从 $L^2(dM)$ 有界送到直积分内部空间，$J_\ell^* J_\ell=A_\omega$，$J_t^*J_t=J_w^*J_w=D_\omega$ 均为乘法。

逐项核对改变平均后所需步骤。

* [08 增广实空间](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)的实空间、代数、Tomita 图和各半侧模平移按纤维分解。只用 Poincaré 群的步骤保持原样。这里不在此概率上定义保持真空的伸缩。参考投影比较可用 [fiber (1)](fiber.md)，也可直接用平均 $J_j$ 的有界性，在 [08 截锥 (7)](../../20261211-ising-c4-08-even-spectrum/parabola.md) 的三线证明中把等距收缩改成有界算子。于是平均下还可原样使用参考 $h_j$ 的范数上盖，乘常数 $C_\omega$。
* [推进荷 (6)](../../20261211-ising-c4-08-even-spectrum/ward/charge.md) 的远端弱零仍成立。远端固定形状的流真空波按所有动量换 $p'=Rp$。其范数平方在 $dM$ 参考测度中的全体系数与 Jacobian 抵消，只另有 $A_\omega(M'/R)$ 或 $D_\omega(M'/R)$，一致有界。因此全范数有界，且在任意固定正能量门槛以上趋零。向量无真空部分，给弱零。同理[通量 (4)–(8)](../../20261211-ising-c4-08-even-spectrum/ward/flux.md) 的动量积分及远盖均可用密度上盖。$h_j$ 的导数始终作用在参考系数，再经 $J_j$，不对密度求导。由此得到[内部交换测度](../../20261211-ising-c4-08-even-spectrum/ward/measure.md)的输入。取覆盖实轴的一列这样的窗可先得几乎处处纤维结论。任意两条 $X,X_t$ 之间有实际尺度换元酉，搬运增广网和各模算子，故线性与交换性由任一成立的 $t$ 回送到 $X$。所需连续族可先取可数稠密窗并按有界剖面的上盖延拓。
* [因果限制的输出光滑性](../../20261211-ising-c4-08-even-spectrum/ward/causal.md#变量与测试) 对三个真实应力仍成立。在所有动量一同伸缩时，配对变成同一分布以 $\omega(t-u)$ 平均，再乘规定的量纲因子，$u$ 为对数伸缩量。任意次沿伸缩群求导只增加窗的导数和常数倍。这些仍为有限阶分布，在紧片内由共同能量界控制。用两项 Lorentz 方向及这一项伸缩方向张成开类时锥的切空间，照该稿的分部积分即可。分裂使用[硬界及双槽校准](../metric/double.md)，其修正仅需有限个局部线性运算。也可用校准后的协变性，对窗再作同一求导。这里共同实标架变换仍保持 $db\,dv\,dM/b$。
* 跳跃、Cauchy 减项和 $r$ 的插值只需上述有界 $J_j$ 与共同因果分裂。代入 $\chi_{\rm reg}(r)$ 时真空波范数平方由 $C_\omega|r|^5$ 上盖。输出读 $J_\ell^*$ 而非除以 $A_\omega$；因此 $[v_r]_\ell=0$。对标量而言，[02 交换式 (4)](../../20261211-ising-c4-02-entropy/contact.md) 的分离插值只需 [fiber (7)](fiber.md) 的上盖，完全不使用伸缩不变性。

## 标量多项式与硬界

以 $U_{\ell,\omega}$ 表示在该概率读取的物理共同边值，按 [metric (1)](../metric/contact.md) 的共同常数归一。$S_{\ell,\omega}=r^2J_\ell^*\nu(q)Z_r$。同一份校准分裂在交换后不变，故 $U_{\ell,\omega}$ 对称；$S_{\ell,\omega}$ 由 02 交换式也对称。于是 $U_{\ell,\omega}-S_{\ell,\omega}$ 是对称联合多项式。软界的 $c_*=1/4$ 可在任一不变概率用 $D>0$ 按 [metric (5)](../metric/contact.md) 校准。它是全光线 Fourier 与因果分裂的共同数值常数，独立于这次的平均，故
$$
  U_{\ell,\omega}=S_{\ell,\omega}
      +\frac{A_\omega(M)}{16}[3(q^2+r^2)+4qr-M^2]+q^2r^2 K_\omega.
$$
这里 $K_\omega$ 为对称联合多项式，先在输出正紧带读。由 [fiber (7)](fiber.md)，取 $q=Qx,r=v-Qx$，对 $x,v$ 在 [metric 硬界](../metric/hard.md) 的开集内作紧测试，$S_{\ell,\omega}$ 在该质量带的二次范数为 $O_\omega(Q^{5/2})$。若 $K_\omega$ 非零，按 $q,v$ 展开后的最高次至少给 $Q^4$，故硬界使 $K_\omega=0$。

以下取 $v$ 窗 $\chi$ 光滑紧支在该开集中，积分为一。对支在 $I$ 的光滑 $f$ 读输出。硬界实际给
$$
 \left|\int dx\,dv\,dM\,
   \varphi(x)\chi(v)\overline{f(M)}\,U_{\ell,\omega}(M;Qx,v-Qx)\right|
   \le C Q^{2-\epsilon}\int\omega(t)\|f\|_{L^2(d\rho_{0,X_t})}\,dt . \tag{3}
$$
说明常数与 $\omega$ 及 $f$ 的导数无关。采用[硬界 (1)–(2)](../metric/hard.md)时先在每个纤维的有界输出能带上作共同分裂与一阶修正，再读真实应力输出。对任意给定正质量紧片，修正只用有限个固定测试、有限次总动量乘法和第一 Ward 的固定线性运算，常数一致。以静止系附近的共同标架光滑平均补足外变量。换元至实际输出 $p$ 和内动量 $k/Q$ 的坐标后，测试由一枚输出向量和光滑系数组成。前者取为 $J_{\ell,X_t}f$ 乘固定的外部紧窗，后者含 $\varphi,\chi$、共同标架窗、极化与 Jacobian。系数在固定盒中，全部所需的 $p,k/Q$ 导数一致有界。可将系数单独在 $p$ 上展开 Fourier 级数，紧支延零后任意多次分部。单项测输出仅在原向量上乘单位模指数，光滑系数余下的 $k/Q$ 半范数按各阶迅降。因此可用硬界的向量范数版本逐个积分求和，得到该纤维的右端，再取平均。这个论证不要求固定纤维的共同值在精确质量上光滑。光滑性的使用只在平均后辨认已测试的输出。

除以 $Q^2x^2$，在 (3) 中只须将 $\varphi$ 换为 $\varphi(x)/x^2$。在单纤维有 $\|\partial_r v_r\|\le C|r|^{-1/2}$，$\|\nu(Qx)Z_{-Qx}\|\le C\sqrt Q$，因此可把 $r$ 换为 $-Qx$、$r^2/(Qx)^2$ 换为一，误差在单纤维范数为 $O(Q^{-1/2})$。多项式项除后为 $A_\omega(M)/8+O_I(Q^{-1})A_\omega(M)$。后项测 $f$ 用 $\rho_{0,X_t}(I)\le C_I$。记
$$
    L_X(f,Q)=
       \int\varphi(x)\langle J_{\ell,X}f,\nu_X(Qx)Z_{-Qx,X}\rangle\,dx
               +\tfrac18\int\overline f\,d\rho_{0,X}.
$$
综上，
$$
          \left|\int\omega(t)L_{X_t}(f,Q)\,dt\right|
                \le C Q^{-\epsilon}
                      \int\omega(t)\|f\|_{L^2(d\rho_{0,X_t})}\,dt . \tag{4}
$$
左边是先平均再取模，右边的常数与尺度窗无关。

## 回到每个纤维

由真实换元，$a=e^t$ 的内部酉从 $X_t$ 到 $X$ 送
$$
   J_{\ell,X_t}f\mapsto\sqrt a J_{\ell,X} f(a\,\cdot),\qquad
   \nu_{X_t}(q)Z_{r,X_t}\mapsto\sqrt a\,\nu_X(q/a)Z_{r/a,X}.
$$
第一式见 [08 截锥 (4)](../../20261211-ising-c4-08-even-spectrum/parabola.md) 的量纲计算，第二式由增广网、交换测度的协变性和 [fiber (6)–(7)](fiber.md) 的截断定义得出。于是对光滑 $f$、固定 $Q$，(4) 两端被积函数在 $t=0$ 连续。对第二式先截小长度，取连续极限后由 (7) 的逐段估计解除截断。令 $\omega$ 趋于零点的近似单位即得 (4) 的单纤维式。先允许 $f$ 支在稍大正紧带，再按 $\rho_{0,X}$ 的二次范数逼近任意支在 $I$ 上的测试，包含可能的端点原子。由对偶性即得 (1)。

最后由 $k_{0,X}(u)=2\pi_{\rm c}\int_u^\infty r b_X(r)\,dr$ 及质量谱，
$$
             B_X=\frac1{4\pi_{\rm c}}\int M^4 e^{-M}\,d\rho_{0,X}.
$$
故 $\|f\|_{L^2(d\rho_{0,X})}\le C_I\|f\|_\infty\sqrt{B_X}$。由非负性和伸缩不变性，[08 质量谱 (1)](../../20261211-ising-c4-08-even-spectrum/average.md) 的标量推导同样给 $\int\rho_{0,X}\,d\pi=A\,dM$，无须涉及剪切。逐纤维将 (1) 配 $f$ 后积分即得 (2)。本页不声称已验证实时间及 Ward 上游，也未得到 $A=0$。
