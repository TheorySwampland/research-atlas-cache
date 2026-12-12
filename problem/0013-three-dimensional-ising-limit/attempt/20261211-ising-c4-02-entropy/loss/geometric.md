# 两个离散步上的几何判据

ising-c4-02，Lacia。保留 [磁二点加权](../weight.md) 和 [磁标量谱比较](../scalar.md) 的输入。本页的伸缩取**已知的几何换元酉**。不要求二阶速度饱和、一阶对易子的自伴实现、法向能量可比或整锥标准性。末段说明与 [单条径向轨道](oneway.md) 的关系。两个离散步的衰减在实际磁场上待证。

## 结论

在内部 Hilbert 空间记
$$
      H=M^2/2,\quad Q=\Lambda^2,\quad T=H+Q/2,\quad F=e^{-Q/2}.
$$
$T$ 由非负闭型之和定义，要求 $\mathcal V=\operatorname{Dom}\sqrt H\cap\operatorname{Dom}\sqrt Q$ 在 $\operatorname{Dom}\sqrt H$ 图范数下稠密。几何换元 $V_r$ 满足
$$
            V_r H V_r^{-1}=r^2 H,\qquad
            V_r Q V_r^{-1}=r^{-2}Q \qquad(r>0).
$$
对 $s\ge0$ 定义收缩半群
$$
     R_s= V_{e^s}\exp[-(e^{2s}-1)Q/2],\qquad
         u(t)=F V_{e^t} v= R_t Fv .
$$
取一枚磁波
$$
             v=J[M^{d-1} e^{-M^2/2}],\qquad \delta=d-1/2 .
$$
若对某个 $\alpha>\delta$ 有
$$
 \boxed{\displaystyle
      \|(R_s-e^{-sT})u(n)\|\le C e^{-\alpha n}
            \qquad(s=1,\sqrt2,\quad n=0,1,\ldots),}                  \tag{1}
$$
则 $K_*=0$，$\operatorname{supp}\mu$ 上每条切线都按维数 $d$ 伸缩。反之若 $K_*=0$，则有 (1)，可取 $\alpha=\delta+2$。$\sqrt2$ 可换为任意正无理数。

## 慢谱上的精确等号

先对任意 Hilbert 向量 $v$ 作论证，假定 (1) 成立，取 $0<\beta<\min(\alpha,1)$。令 $P=\mathbf1_{[0,\beta)}(T)$，$r_n=u(n+1)-e^{-T}u(n)$。令
$$
              a=P u(0)+\sum_{j\ge0}e^{(j+1)T}P r_j .
$$
按 $\alpha>\beta$ 范数收敛。低谱求尾和，高谱用 $\|e^{-T}(1-P)\|\le e^{-\beta}$ 求几何和，得
$$
             \|u(n)-e^{-nT}a\|\le C_\beta e^{-\beta n}.               \tag{2}
$$
令 $\mathcal P_0$ 是 $a$ 在 $T$ 谱演算下的闭循环空间，$K=T|_{\mathcal P_0}$。对 $s=1,\sqrt2$，由 (1)–(2) 有
$$
                \|(R_s-e^{-sT})e^{-nT}a\|\le C' e^{-\beta n}.
$$
故
$$
                    R_s|_{\mathcal P_0}=e^{-sK} .                    \tag{3}
$$
确实与任意向量配对后，左边向量的配对是 $x=e^{-T}$ 上一份有限复测度的矩，该测度支在 $[e^{-\beta},1]$，在左端无原子。矩为 $O(e^{-\beta n})$，其 Cauchy 变换的 Laurent 级数从 $|z|>1$ 延拓到 $|z|>e^{-\beta}$。在实轴开段 $(e^{-\beta},\infty)$ 的上、下边值相同，由 Poisson 近似单位得该段测度为零。因此对任意有界谱函数作用后的 $a$ 仍有 (3)，稠密即可。

(3) 对参数可相加，且若成立于 $s_1>s_2$，则也成立于 $s_1-s_2$，因为 $e^{-s_2K}$ 在 $\mathcal P_0$ 上有有界逆，$R_{s_1}=R_{s_1-s_2}R_{s_2}$。正整数加减组合稠密及强连续性给全部 $s\ge0$ 的 (3)。

## 两个 Gamma 谱

本段记 $U_s=V_{e^{-s}}$，$U_s=e^{isD_0}$，所以 $U_s Q U_s^*=e^{2s}Q,\ U_s H U_s^*=e^{-2s}H$。由 (3)，对 $w\in\mathcal P_0$ 有
$$
                 U_s e^{-sK} w=e^{-(e^{2s}-1)Q/2}w
                                        \qquad(s\ge0).               \tag{4}
$$
取内积并换 $l=e^{2s}$，
$$
        \langle w,e^{-(l-1)Q}w'\rangle=\langle w,l^{-K}w'\rangle
                                  \qquad(l\ge1).
$$
这给参数 $K$ 的 Gamma 谱压缩，$K=0$ 读作原点原子。特别 $w\in\operatorname{Dom}Q$，$Q$ 在该带上的各阶矩有界。由 (4) 的右导数得 $w\in\operatorname{Dom}D_0$ 和 $iD_0 w=(K-Q)w$。又 $w\in\operatorname{Dom}T$，由 $\mathcal V$ 是 $\sqrt H$ 型核，得 $w\in\operatorname{Dom}H$，且 $H w=K w-Qw/2$。于是
$$
                      (K+iD_0)w=2H w.
$$
对 $s\in\mathbb R$ 微分 $U_s e^{sK}w$，得其导数为 $2e^{-2s}H U_s e^{sK}w$。先在 $H$ 的每个有界谱段上解得
$$
                 U_s e^{sK}w=e^{(1-e^{-2s})H}w .                    \tag{5}
$$
同理 (4) 延至全实 $s$。对 (5) 取 $s\le0$，得 $2H$ 在同一最低带上的同一份 Gamma 谱压缩。

令 $\mathcal H_<$ 为 $U_s\mathcal P_0$ 对全部实 $s$ 所张成的闭空间。由 (4)–(5)，它既是 $Q$ 的谱函数作用在 $\mathcal P_0$ 上的闭张成，也是 $H$ 的相应闭张成。这里一边包含可用有界谱段穷尽，另一边只需 $e^{-nQ}$ 或 $e^{-nH}$ 按 $n\ge0$ 整数的多项式稠密。因此它约化 $H,Q,U_s$。按 [双重表示 (3)–(4)](mass.md#双重-Gamma-谱) 的证明，除去 $\ker K$ 上的零质量空间，便有质量与长度两份表示及 Gaussian 变换
$$
     \mathcal B_K[M^{K-1/2} e^{-zM^2}w]
        =(2z)^{-K}R^{K-1/2}e^{-R^2/(4z)}w .                          \tag{6}
$$
此处几何角因子为恒等，因为径向 $U_s$ 就是 $V_{e^{-s}}$。本段未用 $H,Q$ 的对易子。

## 短长度与磁场

记 $P_>$ 为 $\mathcal H_<^\perp$ 投影。由 (2)，
$$
        \|e^{-e^{2n}Q/2}P_>v\|=\|P_>u(n)\|
                                  \le C_\beta e^{-\beta n} .
$$
按 $\lambda$ 取相邻整数，得
$$
       \|\mathbf1_{\{\Lambda\le\lambda\}}P_>v\|
                          \le C_\beta'\lambda^\beta
                         \qquad(0<\lambda\le1).                      \tag{7}
$$
现在对磁波取 $\delta<\beta<\min(\alpha,1)$。由 [一枚波覆盖磁通道](oneway.md#一枚波覆盖整个磁通道) 的三角分段，(7) 给 $\Phi(P_>v)=0$，即
$$
                 \|P_>J[M^{d-1}e^{-M^2/4}]\|^2=0 .
$$
$H$ 谱演算使 $P_>J=0$。由 [最低权选择式 (2)](spin.md#任意幂的选择式)，(6) 中在磁波方向上 $K=\delta$，故 $\Lambda L=LR$。由 [Mellin 精确式 (4) 后](../mellin.md#复核后的精确式) 及 [点波判据](../charge.md#判据) 即得所述结论。

反向若 $K_*=0$，则 $\Lambda L=LR$。此时 $J$ 的像同时约化 $Q,H$，$v$ 在长度坐标为 $R^{d-1}e^{-R^2/2}$，$Tv=\delta v$。直接换元得
$$
        u(t)=e^{-\delta t}e^{-e^{-2t}Q/2}v
                 = e^{-\delta t}v+O(e^{-(2+\delta)t}).
$$
以 $R_su(t)=u(t+s)$ 即证反向。

## 偶通道与微分版本

在 [接触项 (7)](../contact.md#大动量剩下的极限) 的应用中，若 (1) 对相应的每个 $v=(J_t\pm iJ_w)f$ 成立，$\alpha>1/2$，则取 $\beta=1/2$。在 $\mathcal H_<$ 上 [选择式 (2)](spin.md#任意幂的选择式) 对这两个通道都无允许值，因为 $K$ 的谱投影不含上端点。故 $P_>v=v$，(7) 给所需上盖。

也可将 (1) 替成微分残差。对磁场取 $u(t)=F V_{e^t}v$，它在 Hilbert 范数光滑。若某个 $\alpha>\delta$ 有
$$
    \int_0^\infty e^{2\alpha t}
       \|(1+T)^{-1}(\partial_t+T)u(t)\|^2dt<\infty ,                 \tag{8}
$$
则同样有 $K_*=0$。式中 $(1+T)^{-1}T$ 是有界算子，(8) 无需 $u(t)$ 在型域中。取 $\delta<\beta<\min(\alpha,1)$，对 $[0,\beta)$ 和 $[\beta,\beta+1]$ 的谱按 [单边证明](oneway.md#通用版本) 作常数变易。对 $x>\beta+1$ 的谱值，乘 $e^{\beta t}$ 后的卷积核 $(1+x)e^{-(x-\beta)t}\mathbf1_{t\ge0}$ 的一阶积分一致有界。逐谱用 $L^2$ 卷积不等式及谱积分，初值项也可积，于是存在 $a\in\mathbf1_{[0,\beta)}(T)\mathcal H$ 满足
$$
              \int_n^{n+1}\|u(t)-e^{-tT}a\|^2dt
                                        \le C e^{-2\beta n}.
$$
对固定 $s>0$，用 $u(t+s)=R_s u(t)$，得 $(R_s-e^{-sT})e^{-tT}a$ 在同一时间窗的同一上盖。对该窗积分，重复 (3) 的矩论证，额外的 $\int_0^1 e^{-\tau T}d\tau$ 在低谱带有有界逆。故 (3) 仍成立。因 $\|P_>u(t)\|=\|e^{-e^{2t}Q/2}P_>v\|$ 单调不增，其时间窗平方积分上盖仍得 (7)。

若使用 08 的 [型饱和 (2)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/radial.md#一阶型) 并在同一网和同一加权下得到内部版本，记 $D_{\rm rad}$ 为该一阶型，$D_{\rm geom}$ 为 $V_{e^t}$ 的生成元。此时由 [Gaussian 恒等式 (3)](flow.md#Gaussian-的型恒等式) 和几何微分，
$$
          (\partial_t+T)u(t)
               =F H V_{e^t}v+i(D_{\rm rad}+D_{\rm geom})u(t).       \tag{9}
$$
右端第一项范数至多 $e^{-2t}\|Hv\|$。第二项可按 $\mathcal V^*$ 读，$u(t)\in\operatorname{Dom}D_{\rm geom}$ 由 $V$ 的显式换元得到。故若能证明 (8) 中角向余项的加权平方积分有限，就足以使用本页结论。只知它与有界光面剖面对易尚未给出这一衰减。
