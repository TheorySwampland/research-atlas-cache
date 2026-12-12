# 无端点差的反向零旋转

本页用[双楔代表 (1)–(9)](twin.md)、[应力波 (1)–(7)](packet.md)、[双磁软输出 (1)](../light/vertex.md)及 07 的[反向零旋转 (3)–(6)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md)为候选输入，仍在有限轨道窗及一枚实际切线上作计算。此处只使用 07 所列的局部流恒等式和双代表的计算，不假定其不变概率版本中全部极限都已传至单枚切线。问题见 07 的[局部推进配对 (1) 后](../../20261211-ising-c4-07-radial-comparison/wave/boost.md#范围)。

## 结论

取实 $g\in C_c^\infty(\mathbb R)$，$\int g=0$，$l$ 为满足
$$
                         l'(y)=y g'(y)-g(y)
$$
的紧支函数。要求 $g'$ 在两枚横窗邻域为零，不要求 $g$ 在两窗取同一个常值。记 $Z$ 为 [双楔稿](twin.md) 中 $u=v=0$ 的中心化双磁波。令 $a,b,-k$ 为 $u,v,y$ 平移生成元，$B$ 为纵向推进生成元，$N$ 为
$$
       (u,v,y)\mapsto (u+t y+t^2 v/2,\ v,\ y+t v)
$$
的生成元。对同稿的 $\xi=A\Omega$ 以及[应力波稿 (3)](packet.md#从有界代表到应力柱)的 $\xi(F)$，有某个 $\gamma>0$ 使
$$
 \boxed{\quad
      \left|\left\langle\big([N,H_g]-[a,H_l]\big)\xi,\
                           e^{-\epsilon a} Z\right\rangle\right|
                         \le C_\xi\epsilon^\gamma .
       \quad}                                                       \tag{1}
$$
此处 $H_f=bG_f$，配对展开为
$$
 \langle H_g\xi,N e^{-\epsilon a}Z\rangle
   -\langle H_g N\xi,e^{-\epsilon a}Z\rangle
   -\langle H_l\xi,a e^{-\epsilon a}Z\rangle
   +\langle H_l a\xi,e^{-\epsilon a}Z\rangle .
                                                                    \tag{2}
$$
不要求 $H_g\xi$ 在 $N$ 的算子域。末节给出 07 的内部 $D_g^0$ 在同频调和波上的直接版本，不用乘任何端点差。

## 零旋转在双磁波上的作用

取 $2\beta-1<s<1/2$，$E=1+a+b$。有
$$
             Z\in\mathcal E_{-s},\qquad NZ\in\mathcal E_{-1-s}.
                                                                    \tag{3}
$$
第一项见[双楔稿](twin.md#未涂抹纵坐标)。第二项在反轴标架 $N=aY$，两点核记为 $\zeta_\eta$ 时，由[横向位置插值 (1)](profile.md)可写为
$$
                     NZ= a_y Z_{y\eta}+a_z Z_{z\eta}
$$
此式 $Z_\eta=Z$，下标为端点测试，$a_y,a_z$ 是[单腿稿](../marginal/axis.md)中对应两个区间的位移荷。先在反轴的外变量 $a$ 正紧带使用，再由 $a_i:\mathcal E_{1+s}\to\mathcal E_s$ 的图界得到 (3)。反轴的 $Y$ 对 $k$ 的微分固定 $a$。紧带解除可先在紧支动量、群光滑测试上作，或用光滑 $a$ 窗，因 $[a,N]=0$。将 $Z$ 换成 $e^{-\epsilon a}Z$，后者与 $N$ 作用后均在 $\mathcal E_{-s}$。事实上 $e^{-\epsilon a}a_i$ 保持该图，先在 $\mathcal E_0$ 和 $\mathcal E_{1/2}$ 用 $a_i\le a$ 和保图估计，或直接在 $a$ 纤维用 $aG_\chi$ 的一阶图界再乘 $e^{-\epsilon a}$，损失至多 $C(1+\epsilon^{-1})$。负阶用对偶。下面估配对时亦可始终用 (3) 并将全部 $a$ 磨光移到另一槽。

## 两份法向卷积

取[双楔稿 (9)](twin.md#去掉代表的平移和法向平均)前所用的实 Gevrey 窗 $\lambda_\delta$，令
$$
 \begin{split}
    F_\delta&=\int \lambda_\delta(t)e^{ita}H_g e^{-ita}\,dt,\\
    K_\delta&=-\int \lambda'_\delta(t)e^{ita}H_l e^{-ita}\,dt,\\
    \mathcal R_\delta(x)
       &=-i\langle F_\delta x,N Z\rangle
              +i\langle F_\delta N x,Z\rangle
              -\langle K_\delta x,Z\rangle .
 \end{split}                                                        \tag{4}
$$
因为第一槽反线性，末项所扣的是 $i[a,H_l]$ 的法向平均。设 $\|x\|_*=\|E^5x\|+\|E^5 Nx\|$。有
$$
 \begin{split}
    |\mathcal R_\delta(x)|&\le C\delta^{-1/2-s}\|x\|_*,\\
    \mathcal R_\delta(x)
       &=-i\left\langle ([N,H_g]-[a,H_l])x,\
                       \int\lambda_\delta(t)e^{-ita}Z\,dt\right\rangle
                  +O(\delta^{1/2-s}\|x\|_*).
 \end{split}                                                        \tag{5}
$$
右端仍按 (2) 展开。这里先对平移和群光滑测试核验。

具体地，$F_\delta$ 的作用从 $E^5$ 至 $\mathcal E_{1/2}$ 有共同界，至 $\mathcal E_{3/2}$ 有 $C\delta^{-1}$ 界。后者多出的 $b$ 直接移给输入，多出的 $a$ 写成交换子及输入 $a$，交换子将 $\lambda_\delta$ 换成其导数乘常数。故至 $\mathcal E_{1+s}$ 的费用至多 $C\delta^{-1/2-s}$。若 $F_\delta$ 的输入在积分中改为 $(1-e^{ita})x$，同样两条界都多出 $\delta$，求导落在该差上时直接用 $a x$ 即可。这也证明可以把 $e^{-ita}x$ 换成 $x$ 而在 $\mathcal E_{1+s}$ 只损失 $C\delta^{1/2-s}\|E^5 x\|$。对 $K_\delta$ 先将导数换回 $i[a,H_l]$，在配对中用前述同一 $\mathcal E_{1+s}$ 估计支付 $a$。$N$ 与 $a$ 对易，其余各项至多需要相同费用，得到 (5)。

令 $x_\delta,x_{0,\delta},A_\delta,D'_\delta$ 仍取[双楔稿 (5)–(6)](twin.md#移动的两楔代表)的扩楔代表。由 07 [反向旋转 (3)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#两种截断)的同一计算，这里纵向过渡取宽度 $\delta$，有 $\|x_{0,\delta}-\xi\|_*=O(\delta)$，故 (4) 可先用 $x_{0,\delta}$，以后只付 $O(\delta^{1/2-s})$ 的差。

## 远尾与一次旋转

沿用双楔稿的大窗 $\omega(v/L)$，$L=d_0/\delta$，局部流为
$$
 \begin{split}
      F^{\rm loc}&=\int\lambda_\delta(u)\omega(v/L) g(y)T_{vv},\\
      K^{\rm loc}&=-\int\lambda_\delta(u)\omega(v/L) l'(y)T_{yv}.
 \end{split}
$$
测度均为 $du\,dv\,dy$。写 $r^F_\pm,r^K_\pm$ 为分别将 $\omega(v/L)$ 换成 $\mathbf1_{\{\pm v>0\}}(1-\omega(v/L))$ 的真空尾。对 $r=r^K_\pm,N r^F_\pm$，
$$
 \begin{aligned}
   \|r\|&\le C,\qquad \|E^s r\|\le C_s\delta^{-s},\\
   \|E^s\mathbf1_{\{b>U\delta\ {\rm 或}\ a>U/\delta\}}r\|
                      &\le C_n\delta^{-s}U^{-n},\qquad U\ge1 .
 \end{aligned}                                                       \tag{6}
$$
$r^F_\pm$ 本身各有额外因子 $\delta$。对 $K$，$T_{yv}$ 的振幅至多 $C b\sqrt{ab}$，纵向尾给 $C_N b^{-1}(1+b/\delta)^{-N}$。$N$ 的轨道部分是 $i(k\partial_b+a\partial_k)$，内部部分是 $J/b$，$J=MS$，$S$ 为静止自旋。见 07 的[自旋表达 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md)。$F$ 的波有 $b$ 乘 $b/\delta$ 上的 Schwartz 函数、$\widehat\lambda(\delta a)$ 和横向 Fourier 窗。轨道微分不作用于 $a$。所以 $N r^F_\pm$ 的系数只需 $C_N(|k|+ab+M)(1+b/\delta+\delta a+|k|)^{-N}$，因自旋在应力波上仅为 $0,\pm2$。用[双楔稿 (4)](twin.md#法向薄层)同一换元得 (6)。在 $b=0$ 无向量分量，域可先在正质量紧带由诱导表示核验，再用 (6) 和闭性解除。实纵向尾的 Fourier 公式在 $b>0$ 是对阶跃尾求导后除以一次 $b$，所求导数在远端尺度内紧支。

按 02 的[双代表 (12)–(13a)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#局部流的交换)，在 $x_{0,\delta}$ 上将 $F_\delta,K_\delta$ 换为各自的局部流时，差为两侧的代表乘 $r^F_\pm,r^K_\pm$ 再加任意幂小量。对第一项 $F_\delta x_{0,\delta}$ 要把误差提升到 $\mathcal E_{1+s}$，由 (5) 前的 $\mathcal E_{3/2}$ 上盖、局部应力能量界及真空尾的更高阶图界插值即可。后两项只须升到 $\mathcal E_s$。在 $F_\delta N x_{0,\delta}$ 中，$N$ 作用在推进卷积上后仍可使用同一公式，见 07 [反向旋转 (3) 后](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#两种截断)。确切地说将 $N$ 搬过推进，得到原测试的固定群微分乘 $e^{jt}$ 与有界系数，Gaussian 核乘 $e^{jt}$ 仍是平移后的 Gaussian 乘常数，复系数可拆实虚两份。对这一项的尾，$r^F_\pm$ 的额外 $\delta$ 已足够。

(4) 的第一项有 $\langle C_\delta r^F_\pm,NZ\rangle$，其中 $C_\delta=D'_\delta,A_\delta$。将 $N$ 移回，得 $C_\delta N r^F_\pm$ 和 $[N,C_\delta]r^F_\pm$ 与 $Z$ 配对。此步可以先对能量及零旋转参数磨光，用 (3) 在 $C_\delta r^F_\pm$ 端的 $\mathcal E_{1+s}$ 和 $N$ 微分后的 $\mathcal E_s$ 解除。交换子在 $\mathcal E_s$ 有一致界，因固定阶 Poincaré 微分移入推进积分只增加参数的指数因子。因此后一项为 $O(\delta^{1-s})$。

余下各项都归到 (6) 与 $C_\delta^* Z$ 的配对。由[双楔稿 (6)](twin.md#移动的两楔代表)可换回固定代表，损失 $O(\delta^{1-s})$。用该稿 (2) 的低动量上盖，在 $U=\delta^{-\kappa}$ 上分开，得
$$
        C\delta^\theta U^{2m+\theta}
                         +C_n\delta^{-s}U^{-n}.
$$
取 $\kappa>0$ 充分小、$n$ 充分大，得 $O(\delta^\gamma)$，其中 $\gamma>0$。所以只需估两份局部流合并后的项。

## 局部推进流

按 07 的[零旋转 (5)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#反向零旋转)，在群光滑端有
$$
 \begin{aligned}
   i[N,F^{\rm loc}]-K^{\rm loc}&=-P_\delta+C_\delta^{\rm cap},\\
   P_\delta&=\int\lambda_\delta(u)\omega(v/L)\,v g'(y)T_{vv},\\
   C_\delta^{\rm cap}
       &=\int\lambda_\delta(u)L^{-1}\omega'(v/L)\,y g(y)T_{uv}.
 \end{aligned}                                                       \tag{7}
$$
这正是 (4) 的局部流组合。$P_\delta\Omega$ 满足 (6)，因为纵窗变换有 $C_n L^2(1+Lb)^{-n}$ 上盖，正好由 $b^2$ 吸收。$C_\delta^{\rm cap}$ 的正负 $v$ 两片真空向量分别也满足 (6)，因 $T_{uv}$ 的振幅为 $O(ab)$，纵窗变换有 $C_n(1+Lb)^{-n}$ 上盖。

取 $4d_0$ 小于 $g'$ 的支撑与两横窗距离的平方。则 $P_\delta$ 与两磁点严格类空。由[双楔稿 (7)](twin.md#局部流的配对)有
$$
       \langle P_\delta x_{0,\delta},Z\rangle
                        =\langle A_{0,\delta} Z,P_\delta\Omega\rangle ,
$$
按刚才的低动量估计得 $O(\delta^\gamma)$。帽沿不要求与两横窗类空。它的正片在扩楔内，与 $D'_\delta$ 交换，负片与 $A_{0,\delta}$ 交换。故在正片先换成 $x_\delta=D'_\delta\Omega$，在负片直接用 $x_{0,\delta}=A_{0,\delta}\Omega$，相应真空尾均乘一枚代表，再用 (6) 和低动量上盖。换代表的快速误差如双楔稿 (5)。这给
$$
                         |\mathcal R_\delta(\xi)|\le C\delta^\gamma,
                           \qquad 0<\gamma<1/2-s                    \tag{8}
$$
必要时减小 $\gamma$。

## 从法向卷积到热截断

用 (5)、(8) 先得 (2) 在 $e^{-\epsilon a}$ 换成 $\int\lambda_\delta(t)e^{-ita}dt$ 时的 $O(\delta^\gamma)$ 估计。与[双楔稿末节](twin.md#去掉代表的平移和法向平均)相同，用
$$
                q(x)=-\frac{(-2i)^l}{2\pi i(x+i)(x-i)^l}
$$
作反演核，这里整数 $l\ge4$ 暂与剖面的原函数区分。分段尾 $\delta\gtrsim1$ 的配对用 (5) 的证明，先在 $a$ 上积分，$a$ 微分所需的 $\delta^{-1}$ 不再大于常数。故尾的费用至多 $C\epsilon^l\|\xi\|_*$。小段 $\delta$ 仍按 $2^{-jl}\delta^\gamma$ 求和，得到 (1)。分段求和可在 $(1+a)$ 乘子范数中进行，因为固定 $\epsilon$ 时所有段的一阶导数 $L^1$ 范数可和。

上述估计的有界测试费用仍只需[应力波稿 (4)](packet.md#从有界代表到应力柱)同类的固定多项式。多出的是 $N$ 微分、$\mathcal E_{3/2}$ 图和有限片应力能量上盖，均只需增加固定阶数。对 $\xi(F)$ 用该稿 (5)–(6) 的逼近。此处 (6) 同时要求近似 $N\xi(F)$，对谱截断误差可再将一次群微分移到 Poincaré 磨光核，对消矩误差多用一次群 Taylor。未乘 $\epsilon^\gamma$ 的粗估可取 $C(1+\epsilon^{-1})\|x\|_*$，由 (2)–(3) 或将 $a$ 磨光移到左侧即得。故任意幂的逼近误差仍足用。如此 (1) 也适用于任一 $\xi(F)$，常数可按 $F$ 的固定 Schwartz 半范数给出，幂次允许减小。

## 内部表达

在正质量上，采用 07 [局部推进稿](../../20261211-ising-c4-07-radial-comparison/wave/boost.md)的标架和记号，令 $D=M^2+k^2,\ Y=i\partial_k$，
$$
       D_g^0=[J,G_g]+\tfrac12[D,YG_g-G_l]+i\{k,G_g\}.
$$
这里花括号为反对易子。取[同频测试 (1)](packet.md)中的
$\psi(k)=\varphi(k)H(e^2D) Z_k$。允许按该页说明在横频过零时保留 $1-H(D/\tau)$。则
$$
 \boxed{\qquad
 \left|\int_0^\infty q_d(\log b-x_0)
       \langle D_g^0\psi,e^{-\epsilon D/(2b)}\zeta_{f\otimes h}\rangle
                        \frac{db}b\right|\le C_e\epsilon^\gamma .
 \qquad}                                                            \tag{9}
$$
为说明配对，$J$ 作用在第二槽的双磁热波上时用 07 [端点稿 (4)](../../20261211-ising-c4-07-radial-comparison/wave/endpoint.md#换轴与热截断)的
$$
              2J\zeta=D(\mathscr R-1)Y\zeta .
$$
此式仅用[两轴换元](shift.md#换回正向适配标架)和 $Y$ 插值，对本页单枚切线同样成立。先在正质量紧带及有限自旋上对换轴公式求一次 $k$ 导数，再以右端的负阶上盖解除。$J$ 可按 07 [自旋稿 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md)的 $bN+kB-aG_{\rm sh}$ 读取。在质量零处若尚未排除零壳的内部贡献，(9) 中 $J$ 对双磁波直接按 $D(\mathscr R-1)Y\zeta/2$ 理解，由两轴的 $N$ 作用即给这一弱式，不对零壳另指定静止自旋。其余项只需热截断、$G_g,G_l$ 的图界和 $Y\zeta$ 的负阶插值。$\psi$ 的 $k$ 导数及所需的质量图由应力波稿的频率截断保证。

事实上 $N=ik\partial_b+aY+b^{-1}J$，$B=-ib\partial_b$，代入 (2) 得
$$
                [N,H_g]-[a,H_l]=D_g^0+iG_{g'}B .
$$
可先在 $b$ 正紧带分部，再利用 $q_d$ 和导数的两端快降。关于 $k$ 的分部只在 $Y$ 开出，$[k,G_g]=-iG_{g'}$。在双磁槽上，$N Z=aY^{(a)}Z$，故 $bN Z-a bY Z$ 恰为 $D(\mathscr R-1)Y\zeta/2$。因为 $G_{g'}\zeta=0$，在 $G_{g'}B$ 项中可把热截断换成与一的差，费用为 $O(\epsilon^{1/2-s})$，用 $G_{g'}B\xi_e\in\mathcal E_{1/2}$、$Z\in\mathcal E_{-s}$ 即可。这里 $B\xi_e$ 的 $b$ 因子对数快降，可先将 $G_{g'}$ 写作 $H_{g'}/b$。式 (9) 最后用应力波稿对 $D$ 下截断的同一去除证明，(2) 的粗估至多损失一次 $\epsilon^{-1}$。

**范围**　(9) 是对数 Gaussian 平均后的真实热截断。尚未由此去掉平均或断言 $D_g^0$ 在整个内部空间的强图界。若使用更一般的 $g'$，则 (7) 中 $P_\delta$ 与端点的交换需另外证明。
