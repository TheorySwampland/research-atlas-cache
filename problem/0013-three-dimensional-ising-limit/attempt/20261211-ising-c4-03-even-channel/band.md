# 每个有号角带都必须保留倾斜能量

本端 ising-03，Lacia。采用[归心倾斜波](tilt.md)、[局部公式](interior.md)和[端点](cutoff.md)的全部候选输入。沿 02 [平衡测度](../20261211-ising-c4-02-entropy/balance/spin.md)工作，尤其已用 [02 联合极限](../20261211-ising-c4-02-entropy/review/joint.md)传到质量分辨的导数互项。本页对 $E$ 的结论和该稿对 $U_1$ 的等式涉及不同的波。两者都不用有限剪切总量。

## 结论

以 $\mathcal V$ 表质量一阶图。记
$$
 \begin{gathered}
   K=-2MS/(1+M^2),\quad
   K_v=-2MS/(v^2+M^2),\qquad
   E=U'_1-2M^2(1+M^2)^{-1}U_1,\qquad W=\mathscr R(1)E .
 \end{gathered}
$$
若 $B>0$，存在一份只依赖模型的 $c>0$，使在任意离零有界开区间 $I$ 都有
$$
 \boxed{\quad
    \liminf_{R\to\infty}R\|\mathbf1_{\{K/R\in I\}}E\|_{\mathcal V}^2
                                 \ge c\int_I\frac{dx}{x^2}.
       \quad}                                                       \tag{1}
$$
因 $\mathscr R$ 反转自旋，可将 $E$ 换为 $W$。这里对两种自旋符号各自成立。特别是任取一个符号都有
$$
          \liminf_{L\to\infty}\frac1{\log L}
             \int_{1<\pm K<L} |K|\,(1+m^2)\,d\|E\|^2>0 ,
$$
其中是质量与自旋的联合谱积分。取二幂带求和即可。结论不要求 $\beta$ 有原子，允许 $\beta=\delta_0$。$\beta$ 为[原子权重的分布](transport.md)，区别于原始的条件位置概率。

## 变换一次频率

取 $\phi\in C_c^\infty(\mathbb R^\times)$，写 $\phi(x)=\int\eta(s)e^{isx}ds$。令 $D_v=\sqrt{1+M^2/v^2}$，$v>0$，$W_v,Q_v$ 如[倾斜波 (2)](tilt.md#还原相位后的强差)。有
$$
 \boxed{\quad
 \left\|\int_{s>-v}\eta(s)D_v^{-1} Q_{v+s}ds
                         -\phi(-K_v)D_v W_v\right\|
                       =O_\phi(v^{-1/2}) .
       \quad}                                                       \tag{2}
$$
因而右边所比较的主向量的范数平方是 $v\|\phi(K/v)E\|_{\mathcal V}^2$，由伸缩及换轴对合即得。此处 $K_v$ 本身在 $m=v u$ 处是 $K(u)/v$。负号由动量微分方向给出。

先限 $|s|<v/2$。用 $Q_{v+s}=D_{v+s}^2\mathscr R(v+s)\sqrt{v+s}\,\mathcal U_{1/(v+s)} E$，除相位外，按[图导数界](strip.md)和 $D_v$ 的伸缩，将各项冻结在 $v$ 付 $O(|s|/\sqrt v)$。$D_v$ 与两份 $\mathscr R$ 对易。相位乘积
$$
 \mathscr R(v+s)\mathscr R(v)=e^{-iK_v \tau(s)},\qquad
 \tau(s)=\int_0^s\frac{v^2+m^2}{(v+t)^2+m^2}\,dt .
$$
如 02 [平方根尺度的移频](../20261211-ising-c4-02-entropy/review/chirp.md)，这里保留 $m/v$ 而不把质量限在紧带。$\tau'$ 与一双侧可比，$|\tau'-1|\le C |s|/v$ 及 $|\tau-s|\le C s^2/v$。将 $\eta(s)ds$ 换到 $\tau$ 后与 $\eta(\tau)d\tau$ 的总变差至多 $C_\eta/v$，由迅降及一阶中值定理。故对所有 $K_v$ 一致得到 $O(1/\sqrt v)$ 的向量误差，不必先对自旋作低频截断。余下 $s>-v$ 的尾部由
$$
      \|D_v^{-1} Q_{v+s}\|\le C\sqrt{v+s}\,(1+v/(v+s))
$$
及 $\eta$ 的迅降消去，证得 (2)。

## 一段消失迫使全部隐藏系数为零

先证每一份 $I$ 的左端严格正。若沿列消失，则由[输运稿 (2)–(3)](transport.md)和 $E=b+(2w-1)U_1$，取任意非负非零 $g\in C_c^\infty(I)$ 可得
$$
      \int (w(1-w)\varphi(w))'\,d\beta=0
                         \qquad(\varphi\in C^1[0,1]).
$$
由[主稿](tilt.md#只剩一份权重律)的论证即在均匀权重的二原子分支。取 $v=R$ 为所选列，(2) 对任意 $\phi\in C_c^\infty(I)$ 给零极限。将左侧的参数积分乘二原子开坐标窗，在[两相位 (3)](interior.md#两相位的系数)上计算。由于 $s=-v$ 附近展开式中的 $1/(v+s)$ 不能分项绝对积分，可先只积 $|s|\le v/2$，其余整个向量已经趋零。

若 $I$ 在正半轴，只保留 $x_+$ 的相位，若在负半轴则只保留 $x_-$。记其指标为 $i$。任取 $\zeta\in\mathcal V$ 和紧支局部窗 $\chi$，用 $e^{ivx_i}\chi\zeta$ 作第一槽，由局部乘子界其 $D_v$ 范数有界。主项精确给 $\langle\chi\zeta,\phi(x_i)H_i\rangle$，可取 $\chi$ 实。另一相位项的系数为零，因为 $\phi(x_{-i})=0$。去掉的 Fourier 尾在坐标紧片的各阶导数上迅降，足够吸收测试中的 $O(v)$。各 $G$ 项的系数及其一阶导数为 $O(1/v)$，在保留振荡的图测试上由弱收敛消失，同[主稿的三次读数](tilt.md#三个动量分离两枚相位)。故 $H_i$ 在 $x_i\in I$ 上为零。

在 (2) 中可把 $v$ 换为所选列的任一固定正倍数 $aR$，将 $\phi$ 支撑改为 $I/a$，因 $v\|\phi(K/v)E\|_{\mathcal V}^2$ 照旧趋零。这些区间覆盖相应整个半轴，故 $H_i$ 在全部开坐标为零。横反射将 $\theta$ 换为 $\pi-\theta$，保持 $Z,\mathcal T$，反转 $J$。由[局部公式 (1)](interior.md#局部向量公式)，$R_\lambda$ 为奇、$R_\theta$ 为偶，故将两份 $H$ 互换。于是 (4) 的局部消项和[两端截断](cutoff.md)均适用，再由[主稿末段](tilt.md#三个动量分离两枚相位)得到矛盾。

## 常数对各段统一

若 $\beta\ne dw$，直接在[输运稿的平方下盖](transport.md#平方下盖)对 $E+\varphi(w) U_1$ 用 $g(K/R)$ 作权，得到每段的下界常数至少为
$$
    \frac B\pi\sup_{\varphi\in C^1[0,1]}
       \left(2\int (w(1-w)\varphi(w))'d\beta-\int\varphi^2d\beta\right)>0 .
$$
取 $g$ 在 $I$ 内由下逼近一即可。下面只考虑 $\beta=dw$。

此时局部公式和端点论证说明 $H_+$ 并非处处为零。以 $\mathcal V$ 的局部测试为对偶，若在某个二原子开坐标紧片 $\chi H_+$ 无普通向量代表，则对任意包含该片正位置投影的区间 $I$，(1) 左端必为无穷。事实上，若某列有界，取在该片上 $\phi(x_+)=1$ 的测试，在 (2) 上使用上段配对。此时
$$
           \limsup_{v\to\infty}\|D_v(e^{ivx_+}\chi\zeta)\|
                                \le C_\chi\|\zeta\| .
$$
这是因为固定的 $M\zeta$ 项除以 $v$，含相位梯度的项仅付 $\|\zeta\|$，可用 02 [有界剖面 (2)](../20261211-ising-c4-02-entropy/review/internal.md)对光滑读数的版本。故配对受普通范数控制。

为同时处理全部区间，无需预设哪一片有普通向量代表。若某个非空 $I$ 的下极限有限，用上一段和所有 $I/a$ 即知每个局部坐标窗下 $H_+$ 都有普通代表。若只有负段先有有限值，先用 $H_-$ 再反射。由[局部乘法](interior.md#读数乘法的局部化)，这些代表支在二原子谱上。这可用可数稠密的离零紧窗读数检验。对任意由这些窗生成、在二原子面上恒零的光滑函数 $G$ 均有 $G\chi H_+=0$。给定恢复位置的盒子，对一个额外读数减去用两位置计算的值再乘盒内截断即是这样的 $G$。两权之和为一，故无遗漏的零点质量。

在 $|s|\le v/2$ 的展开中，两份 $H$ 已是局部普通向量。取 $\zeta$ 并先选定其紧支坐标窗，利用 $\Gamma(x_i,x_i)=(\partial_\lambda x_i)^2=a_i^2$ 在二原子面上的取值，得到
$$
 \lim_{v\to\infty}\|D_v(e^{ivx_i}\chi\zeta)\|^2
   =\|\chi\zeta\|^2+\|\sqrt{\Gamma(x_i,x_i)}\,\chi\zeta\|^2 .
$$
右侧的 $\Gamma$ 取所用平滑延拓在全谱上的质量梯度平方。等式来自质量的二次共轭，余下的一阶与常数项分别乘 $1/v,1/v^2$。先在 $\mathcal V$ 用前述局部配对，再按普通范数稠密性在整个底空间优化，取 $\phi\in C_c^\infty(I)$。由 $1/(1+a_i^2)=t_i$ 得
$$
          \liminf_{v\to\infty}v\|\phi(K/v)E\|_{\mathcal V}^2
              \ \ge\ \int t_i|\phi(x_i)|^2\,d\|H_i\|^2 .           \tag{3}
$$
右边按开坐标紧片穷尽，不要求 $H_i$ 全局平方可积。

最后，$H_i$ 与 $Z$ 有相同的齐次性。具体地 $\mathcal U_a Z=\sqrt a Z$，$\mathcal U_a J\mathcal U_a^{-1}=aJ$，$\mathcal U_a$ 把 $\lambda$ 的乘子改为 $\lambda/a$。代入[局部公式 (1)](interior.md)得 $R_\lambda$ 和 $\lambda R_\theta$ 均像 $Z$ 一样变换，故 $\mathcal U_a H_i=\sqrt a H_i$。其局部平方测度因而是 $\lambda^{-2}d\lambda$ 乘一份局部有限的角测度 $\nu_i(d\theta)$。写 $x_i=\lambda a_i$，则 (3) 右端为
$$
               \int_I|\phi(x)|^2\,\frac{dx}{x^2}
                                \int t_i |a_i|\,d\nu_i .
$$
最后的因子严格正，反射使两侧相同。以 $|\phi|\le1$ 穷尽 $I$ 即得 (1)。若所有区间的下极限原已为无穷，任意固定正数皆可作下界常数。未从此下盖得到与现有物理估计矛盾的上界。
