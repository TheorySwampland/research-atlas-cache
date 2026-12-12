# 从高频平移差读出整锥剩余群的谱

Lacia，ising-06。采用[时间平均稿 (1)–(3)](averaged.md)、07 [整锥标准部分及两伸缩的差 (6)](../../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)、08 [适配偏振 (4)–(5)](../../20261211-ising-c4-08-even-spectrum/parabola.md#三类独立的质量波)及其上游候选。07 的标准实空间分解和两群交换律只取其一般部分，不用迹的有限模期望。下文仍允许 $m$ 总量无穷。写 $J=J_w$，$\|\cdot\|_0$ 为参考 $L^2(d\mu)$ 范数，沿用前稿全部记号。

## 结论

选一枚实非负光滑紧支的 $\psi_0$，积分一且一阶矩非零。取任意 $\psi\in C_c^\infty(\mathbb R;\mathbb C)$，记
$$
       c_\psi=\int\psi(t)dt,\qquad
       h_\psi(\alpha)=\int(e^{it\alpha}-1)\psi(t)dt .
$$
假设存在一段非空开区间 $I$ 使
$$
         \liminf_{R\to\infty}\int_I\|d_{R,\psi_0}(x)\|^2dx<\infty .
                                                                    \tag{1}
$$
则存在 $z\ge0$ 及 $\mathbb R\setminus\{0\}$ 上的正测度 $\rho$，
$$
 \boxed{\qquad
       \int \min(1,\alpha^2)d\rho(\alpha)<\infty,\qquad
       d\rho(-\alpha)=e^{-2\pi\alpha}d\rho(\alpha)
                                         \quad(\alpha>0).
       \qquad}                                                      \tag{2}
$$
对每一紧支光滑 $F$ 及每一 $\psi$ 有
$$
 \boxed{\begin{aligned}
  \|(1-P)JF\|^2 &=z\|F\|_0^2,\\
  \|D_\psi F\|^2
      &=\left(z|c_\psi|^2+
                \int|h_\psi(\alpha)|^2d\rho(\alpha)\right)\|F\|_0^2 .
 \end{aligned}}                                                      \tag{3}
$$
这里只有差在全中心二次空间。特别没有额外的 $|\int t\psi(t)dt|^2$ 项。若 $m$ 不含任何有限正测度的不变片，则 $\rho$ 没有原子。若 $B>0$，$z,\rho$ 不能同时为零。

对任一非负连续紧支 $\eta$ 有
$$
 \boxed{\quad
   \liminf_{R\to\infty}\int\eta(x)\|d_{R,\psi}(x)\|^2dx
      \ \ge\
        \left(z|c_\psi|^2+\int |h_\psi|^2d\rho\right)\int\eta(x)dx .
       \quad}                                                       \tag{4}
$$
$m$ 有限时无需 (1)，$\rho$ 是有限测度，(4) 有极限且取等。各公式也能按 $\psi$ 极化，(4) 的一般下界按矩阵的半正定序读，即对任意固定线性组合使用。

## 从一枚差得到有界列

令 $V(t)=e^{itD_{\rm g}}$ 为变更真实物理单位的酉群，按中心 $\sigma_t$ 搬运，$V(t)JF=JF_t$。后一式在固定中心读数即可。由[整锥标准部分](../../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)，$V$ 与 $P,U$ 对易，在 $P$ 上
$$
             W(t)=U(t)V(-t)=e^{itL}
$$
与平移和正时向 Lorentz 群对易。$L$ 是两伸缩的联合谱差，模共轭 $\mathcal J_+$ 保持 $W(t)$，故反转 $L$。这些关系来自整锥及其复直和部分在换单位下不变、标准部分的 Borchers 关系和实中心乘法。对可无穷的 $m$ 在物理二次空间直接使用直积分，换单位的中心作用等距，逐纤维的整锥图与模数据按此换元。此步不要求剪切列本身平方可积。

写 $Z=(1-P)J$ 和
$$
   Y_\psi F=P D_\psi F
           =\int\big(U(t)P JF_{-t}-P JF\big)\psi(t)dt .
$$
由 (1)、[时间平均 (2)](averaged.md#结论)，$D_{\psi_0}F$ 有限，先对 $\log(M^2/b)$ 落在 $I$ 内的紧支测试成立，再按同稿最后一节用 $R$ 的固定倍数和平滑分割扩至所有测试。于是 $Z F,Y_{\psi_0}F$ 都在全中心二次空间。

这两列各自的范数平方是 $\|F\|_0^2$ 的常数倍。对 $\mathbf1_E(L)Y_{\psi_0}$ 也一样，$E$ 是任意 Borel 集。为证此点，记其中一列为 $Q$。在光滑紧支测试上 $Q$ 交织动量乘法，因为 $U(t)$ 将动量乘子 $f(p)$ 换为 $f(e^t p)$，和 $F_{-t}$ 的换元相消。它也交织保持适配偏振的推进、零旋转和真实换单位。这些等式对 $Y_{\psi_0}$ 先在逐中心的积分内验证，差在整个二次空间后再取 $L$ 谱投影。于是
$$
                       \|QF\|^2=\int |F|^2d\nu_Q
$$
对一份局部有限正测度成立。可取紧片上为一的光滑测试，读其像向量的动量谱，按交织性在相交片上相容。推进 $b\mapsto e^s b$、零旋转 $k\mapsto k+\beta b$ 先给 $d\nu_Q=db\,dk\,d\nu_*(M)/b$。具体在 $b,M$ 给定时先用 $k$ 平移不变性，随后用 $\log b$ 平移不变性。因 $\|QF_t\|=\|QF\|$，有 $\nu_*[e^t f(e^t\,\cdot\,)]=\nu_*[f]$，所以 $d\nu_*$ 为常数倍 $dM$。这给 (3) 首行及一份有限正测度 $\gamma$，
$$
            \|\mathbf1_E(L)Y_{\psi_0}F\|^2=\gamma(E)\|F\|_0^2 .      \tag{5}
$$
取一枚单位测试就知对 $E$ 的可数可加性。由此这些列都有对整个参考空间的有界延拓。

## 去掉零谱和共同滤波

若 $W(t)v=e^{it\alpha}v$，则中心函数 $\|v_X\|^2$ 在 $\sigma_t$ 下不变，因为 $U(t)$ 逐纤维酉而 $V(-t)$ 按物理中心等距搬运。每枚正阈值以上的集合因此都是有限不变片，这里只须模零意义下对每个 $t$ 不变。若需严格不变代表，可对该中心函数沿流用光滑紧核平均，再取其对所有有理时间平移相等且沿轨道连续的满测集。故当 $m$ 没有有限不变片时，$L$ 没有特征向量。

一般情形，任一 $L$ 的零向量都能用有限不变片上的零向量在范数中逼近。限于这样的片，$P JF$ 在二次空间，$Y_{\psi_0}F=h_{\psi_0}(L)P JF$，与零向量正交。因而 $\gamma(\{0\})=0$。若将一个全中心未必存在的 $P JF$ 直接放进谱公式，就会漏掉这一步。

$h_{\psi_0}(\alpha)$ 只有零点 $0$，且是一阶零点。对任意允许的 $\psi$，$h_\psi/h_{\psi_0}$ 在零点光滑可去，在无穷处是 $c_\psi$ 加 Schwartz 函数。因此存在有限测度 $\lambda_\psi$，由 $c_\psi\delta_0$ 和 Schwartz 密度组成，满足
$$
   \frac{h_\psi(\alpha)}{h_{\psi_0}(\alpha)}
       =\int e^{it\alpha}d\lambda_\psi(t),\qquad
   \psi\,dt-c_\psi\delta_0
           =\lambda_\psi*(\psi_0\,dt-\delta_0).
$$
于是
$$
            Y_\psi F=\frac{h_\psi}{h_{\psi_0}}(L)Y_{\psi_0}F .
                                                                    \tag{6}
$$
说明无穷测度下的卷积。右边先在二次空间对 $W(t)Y_{\psi_0}F$ 积分。限制到任一有限物理中心集后，逐中心将 $W(t)$ 和 $Y_{\psi_0}$ 展开为 $U(t+s)P JF_{-t-s}$ 的测度卷积。所有被积真波的单中心范数由 $\|J_{\sigma_{-t-s}X}F\|\le C_F$ 共同控制，所以可换序。按有限中心集穷尽即得 (6)。现在置
$$
              d\rho(\alpha)=|h_{\psi_0}(\alpha)|^{-2}d\gamma(\alpha)
                                         \qquad(\alpha\ne0).
$$
由 $|h_{\psi_0}|\asymp\min(1,|\alpha|)$ 得 (2) 第一项。按 $D_\psi F=Y_\psi F-c_\psi Z F$ 的正交分解得到 (3)。$m$ 有限时可直接在 $P JF$ 上使用 (5) 的证明，再去掉原点得到有限 $\rho$，无需预置 (1)。

## 模条带的反射

取紧支于未来锥内部的实光滑时空测试 $f$，
$$
       F(p)=i b^2 M\widehat f(p),\qquad
       F_v(p)=e^v F(e^v p),\qquad G=F_{i\pi}=-\bar F .
$$
$\widehat f$ 取正号，沿用[模条带稿的实波](profile.md#宽度为-pi-的模条带)。$JF$ 为整锥实波，$JF_{-t}$ 对每个实 $t$ 也是。$Y=Y_{\psi_0}$ 的有界延拓在这些测试上仍是原来的单中心公式，因在外参数及质量上截至光滑紧片时，$J_X$ 在这些输入的误差对 $X$ 一致趋零。这由 $D_X([0,r])\le C r$、正能谱上的迅降和 $b^2 M$ 的小端幂得到。于是因 $\psi_0$ 实，$YF$ 属于整锥标准部分的实空间。

依 (5) 与换单位协变，$V(t)YF=Y F_t$，故 $e^{-\pi D_{\rm g}}YF=YG$。实际可对参考的 $F_v$ 在 $0\le\Im v\le\pi$ 用 $f$ 的前向支撑和反复分部得局部一致的迅降上盖，再在紧 $D_{\rm g}$ 谱间按解析延拓及闭图取值。另一方面标准实空间给 $e^{-\pi D_+}YF=\mathcal J_+YF$。两份伸缩强对易，故联合谱给
$$
                     e^{-\pi L}YG=\mathcal J_+YF .                 \tag{7}
$$
因 $\mathcal J_+$ 反转 $L$，在 (7) 两边取 $E$ 谱投影的平方，用 (5) 及 $\|F\|_0=\|G\|_0\ne0$，得到
$$
                   \int_E e^{-2\pi\alpha}d\gamma(\alpha)
                                        =\gamma(-E).
$$
可选非零 $F$，因非零紧支测试的 Fourier 变换不能在整个正时间样谱消失。$|h_{\psi_0}|$ 是偶函数，证 (2) 第二项。

## 频带下极限

把 (3) 代入时间平均稿的下界。令 $x=\log(M^2/b)$，则 $d\mu=M\,db\,dk\,dx/(2b)$。取 $F=(2b/M)^{1/2}\chi(b,k)u(x)$，$\chi$ 在 $db\,dk$ 下归一。得 (4) 对 $\eta=|u|^2$ 成立。对非负连续紧支 $\eta$，可在其正值集的紧片上从下光滑逼近其平方根，穷尽即得 (4)。$m$ 有限时，上下近似及稍大紧片的共同积分上盖给等号。若 $z,\rho$ 同时为零则 $D_{\psi_0}F=0$ 对所有允许测试成立。按[整锥极限的 Fourier 论证](averaged.md#整锥极限)便排除 $B>0$。

**范围。** (1) 只要求一枚固定时间窗和一枚尺度子列。若它对某一枚 $\psi_0$ 在每段都失效，对应的非负积分在每段都趋于正无穷。未由此判定实际模型属于哪一种，也未把 (4) 在无穷中心上写作等号。
