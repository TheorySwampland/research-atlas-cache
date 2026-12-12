# 二原子角读数的转动仍为调和波

Lacia，ising-06，v2，2026-12-12 UTC。采用[角振荡 (2)–(4)](angular.md)（f1d4795b）、[质量局部化 (3)](../pencil/local.md)（1b55a1af）、07 [幂稿 (1)、(4)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)（d58b13f0）、02 [余弦有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)（e1f1b286）、[内部质量型 (1)–(3)](../../20261211-ising-c4-02-entropy/review/internal.md)（117ab71c）及其候选上游。以下按单条切线使用这些输入，特别把幂稿对原测试族的图稠密性和乘积式也列作逐切线前件。结论所用的二原子限制只对 $Z$ 的谱权提出，允许全空间另有非二原子和任意重数。

本页完成后查到 08 [第二枚调和向量 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/crest/transfer.md)（a0e15ffb）在伸缩不变概率下已有同一传播证明，02 [调和列 (1)](../../20261211-ising-c4-02-entropy/pencil/ladder.md)更在该情形取得正侧权的任意次局部调和转动。此处保留单条非伸缩切线的版本，不把调和转移本身另计为新结果。

## 结论

记 $\lambda=\sqrt\kappa$，$M$ 为质量，$J=jM$ 是[角振荡稿](angular.md)所用的转动，二者强对易。记
$$
   D=\sqrt{1+M^2},\qquad \mathcal V=\operatorname{Dom}D,\qquad
         \mathcal D=\mathcal V\cap\operatorname{Dom}(D^{-1}J).
$$
$J$ 在 $\mathcal D$ 上可作 $\mathcal V^*$ 值读取。设在 $\lambda>0$，$Z$ 所见的每份位置概率几乎处处为
$$
       p=w\delta_{\lambda\sqrt{(1-w)/w}}
               +(1-w)\delta_{-\lambda\sqrt{w/(1-w)}},\qquad
                 \theta=2\arcsin\sqrt w\in(0,\pi).
$$
对 $\Phi\in C_c^\infty(0,\pi)$，$U=\Phi(\theta)Z$ 先在正长度紧带上读。则有局部等式
$$
       \boxed{\quad
          M^2 U=0,\qquad
          J U=\Phi'(\theta)\mathcal W,\qquad
          M^2(\Phi'(\theta)\mathcal W)=0
                         \quad(\lambda>0).
        \quad}                                                       \tag{1}
$$
$\mathcal W$ 是同一二原子层上局部于正长度和开角段的普通向量，且局部在质量型域。它与 $\Phi$ 无关。第一式按对正长度内紧的 $\mathcal V$ 测试成立。中式左边指先在零长度附近把 $U$ 光滑截去，再在远离该截断的开长度段使用 $J$。末式还有更强的局部含义。在任一正长度紧段，$\Phi'(\theta)\mathcal W$ 与某个属于全部 $\operatorname{Dom}M^k$ 的普通向量吻合，后者的 $M^2$ 在该段为零。此处只对截去短端的输入和局部输出使用 $J$。

## 只从短端作转动局部化

先证明对任意 $z\in\mathcal D$ 有
$$
    \boxed{\quad
          \mathbf1_{\lambda>a}z=0
         \quad\Longrightarrow\quad
          F(\kappa)Jz=0\quad
                 (F\in C_c^\infty((a^2,\infty))).
          \quad}                                                     \tag{2}
$$
右边在 $\mathcal V^*$ 中成立。取 $h_R(y)=y^2\chi(y/R)^2$，$0\le\chi\le1$ 光滑紧支且在零附近为一。则 $|h_R'|\le C\sqrt{h_R}$，$p(h_R)\le\lambda^2$，$p(h_R)\to\lambda^2$。令 $L_R=F(p(h_R))$，先取实 $F$。在 $z$ 上 $L_R$ 及复合函数涉及的各阶导数都为零。因而对 07 原测试 $v$ 有
$$
                      \langle L_R^2 v,Jz\rangle=0 .
$$
确实[幂稿 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#结论)给 $L_R^2 v\in\mathcal D$ 以及 $J L_R^2 v$ 的链式，所有项与 $z$ 配对为零。用共同谱截断即可在两个 $\mathcal D$ 向量间移动 $J$。该族 $v$ 在 $\mathcal V$ 图中稠密。又 $\Gamma(L_R,L_R)\le C \sup_s |s F'(s)^2|$，由互补平方根估计得 $L_R^2$ 在 $\mathcal V$ 一致有界。普通强收敛遂给 $L_R^2 v\rightharpoonup F(\kappa)^2v$ 在 $\mathcal V$，取极限并极化即得 (2)。这一论证没有假设每个乘子保持 $\mathcal D$。

以下还使用 $F(\kappa)$ 为常数加光滑紧支函数时的质量图界，由同一估计得到。趋于一的长端截断在 $\mathcal V$ 上弱趋于恒等，可用普通强收敛和图一致有界核对。故 (2) 也表示 $Jz$ 与任意支在 $\lambda\ge b>a$ 的 $\mathcal V$ 测试配对为零。

## 长端与质量调和性

取光滑 $c_\delta(\lambda)$，在 $\lambda\le\delta$ 为零，在 $\lambda\ge2\delta$ 为一。令 $U_\delta=c_\delta(\lambda)\Phi(\theta) Z$。则
$$
        U_\delta\in\mathcal D,\qquad
        \langle Mv,M U_\delta\rangle=0
               \quad (v\in\mathcal V,\ \operatorname{supp}v
                                           \subset\{\lambda\ge b>2\delta\}).
                                                                    \tag{3}
$$
先把 $U_\delta$ 在 $\lambda\asymp t$ 用固定光滑二幂窗分片，每片是有限个位置读数的光滑紧截断乘 $Z$。在单位轮廓上按[两个位置的实现](angular.md#质量与转动的压缩)以正负位置窗的质量和一阶矩恢复坐标，在稍大矩形内对分母取截断。各片在所有二原子上正好是所需读数，在全谱上支在离零长度以外。单位片的 $\mathcal D$ 图一致有界，由[零动量图 (1)](../limit/endpoint.md)及[角振荡稿 (3)](angular.md#质量与转动的压缩)的乘积式，乘子图界只需固定读数和固定阶偏导。长端 $t\ge1$ 换单位时，单片普通范数至多 $C t^{-1/2}$，质量范数至多 $C t^{-3/2}$，$\mathcal V^*$ 中的转动至多 $C t^{-1/2}$。最后一项用 $J$ 同质量缩放及 $(1+M^2/t^2)^{-1/2}\le tD^{-1}$。逐片求和得 $U_\delta\in\mathcal D$，同样给 $\lambda$ 长端截断在此图中的收敛。这里转动图的上盖只需固定 $\Phi$，不对其高频调制作一致断言。

验证 (3) 的质量式，只需先在 $2\delta<\lambda<\infty$ 的紧段取测试。取一枚稍大光滑长度截断乘 $Z$ 为 $z_0$，在测试的邻域保持 $Z$。由[零参数调和近似](../../20261211-ising-c4-02-entropy/harmonic.md)和质量型的分离支撑局部性，$z_0\in\mathcal V$ 且 $M^2 z_0=0$ 于该邻域。这里长度截断的图收敛可对两个短端近似之差用 $\Gamma$ 等号，源均被截断消去。在 $z_0$ 的全部支撑内把 $\Phi(\theta)$ 实现成固定光滑乘子 $\Theta_0$，使其在二原子上只依赖 $\theta$。由[二原子梯度式 (4)](angular.md#质量与转动的压缩)，$\Gamma(\Theta_0,\Theta_0)z_0=0$，复值先取实虚部。因此[局部化 (3)](../pencil/local.md#质量型的局部化)给 $[M^2,\Theta_0]z_0=0$ 于 $\mathcal V^*$。配对测试即得质量式，长端再用图有界截断去掉。把 $U_\delta$ 替为 $\Theta_0 z_0$ 所用的质量型分离支撑局部性，可取在一边为一而另一边为零的长度窗，用其二重对易子直接核对。

## 有限传播后的转动

令 $\rho(m)=\int\eta(t)\cos(tm)\,dt$，$\eta$ 为支在 $(-r,r)$ 中的光滑紧支偶函数，$r>0$。由 (3) 和余弦有限传播，
$$
      (\rho(M)-\rho(0))U_\delta
                 \quad\text{支于 }\lambda\le 2\delta+r .
$$
事实上
$$
   \cos(tM)U_\delta-U_\delta
         =-\int_0^t(t-s)\cos(sM)M^2 U_\delta\,ds
                         \qquad\text{于 }\mathcal V^* .
$$
右边用任意支在 $\lambda\ge b>2\delta+r$ 的 $\mathcal V$ 测试，余弦不增加质量图范数，且测试被搬到 (3) 的允许范围。由已知普通向量支撑得到结论，也可先对普通测试作半轴内的光滑截断和 $\mathcal V$ 逼近。

左边属于 $\mathcal D$，故由 (2) 和强对易，
$$
              \rho(M)J U_\delta=\rho(0) J U_\delta
                        \qquad(\lambda>2\delta+r).                 \tag{4}
$$
左边已属于全部质量幂的域，因为 $J U_\delta\in\mathcal V^*$ 而 $\rho$ 迅降。取 $\rho(0)=1$，再用 $m^2\rho(m)$ 重复，后者的时窗是 $-\eta''$ 且在 $m=0$ 取零。于是 $M^2\rho(M)J U_\delta$ 在同一区间为零。改变短端截断时直接用 (2) 于两输入之差，因此该普通局部向量与所有选择相容。这就给出 (1) 中关于调和性的两个结论。

## 转动的角向系数

说明 $JU$ 的支撑及它在 $\Phi$ 上的导数。先考察一片 $F Z$，$F$ 是上述二幂片的光滑读数实现。若 $L$ 是在二原子面上恒零、在全零读数附近为零的任意光滑有限读数函数，则
$$
        L J(FZ)=0\qquad\text{在 }\mathcal V^* .
$$
确实 $LZ=0$，且[二原子式 (4)](angular.md#质量与转动的压缩)给 $\mathcal B(L,F)Z=0$，故由 $J(LFZ)$ 的乘积式得到。这里读数的剖面可全取离零紧支。对各片相加后，(4) 所识别的正长度普通向量也被每个这样的 $L$ 消灭。可数份 $L$ 已能检出所有支撑含三点的概率。具体取三个两两不交且离零的开窗的正读数的乘积，并对乘积在零附近光滑截断；若只有两枚非零位置和零位置，则用总质量补入第三窗，即以 $1-p(h)$ 代第三读数，$0\le h\le1$ 在前两窗上为一且支撑离零。这里需要该读数对所有二原子均为零，由前两窗同时有质量即占尽两原子得到。若只有一枚非零位置，则由质心零不可能有正长度。因此 $JU$ 支在同一二原子层。

另须核对局部读取时只用了对应的二幂片。在每片 $F$ 的读数支撑邻域内选取固定光滑窗 $\chi_0$ 等于一，稍大支撑仍在坐标实现矩形中。按[角振荡稿 (3)](angular.md#质量与转动的压缩)，$\chi_0 J(FZ)=J(FZ)$。在稍大矩形上用同组读数恢复光滑的 $\lambda_0,\theta_0$，等于二原子坐标。若 $g$ 为光滑紧支剖面、支撑离零，则
$$
    \chi_0\big(p(g)-p_{\lambda_0,\theta_0}(g)\big)
$$
在全部二原子上为零，因而消灭 $J(FZ)$。对 $g$ 取等于 $y^2$ 的两端截断，在该矩形的两位置上保持原值，处处 $|g'|\le C\sqrt g$，且逐点趋于 $y^2$。对两边先作光滑复合后用 (2) 证明中的弱图收敛，知任意光滑紧支 $H(\kappa)$ 作用在 $J(FZ)$ 上等于 $H(\lambda_0^2)$。故只有覆盖测试长度段的有限多片参与，且在每片内可用二原子坐标计算所有乘子。

于是对任一内紧坐标片，可将 $U$ 在该片上的读数实现为 $\Phi(\Theta)$，$\Theta$ 为恢复的角坐标，乘一枚在略大片为一的光滑截断。在所读区域内，截断导数不贡献。具体可对覆盖该段的有限多片统一使用一份稍大的坐标实现，长端余片由前段消去。两种实现若在全部二原子上一致，其乘 $Z$ 的向量及其 $J$ 像相同。链式中的 $\Phi''$ 项因 $\mathcal B(\Theta,\Theta)=0$ 消失，只留下 $\Phi'$ 乘同一向量。等价地，可先取一枚 $\Phi_0$ 在该开角段略大邻域等于 $\theta$ 并在端点前光滑截断，以 $J(\Phi_0 Z)$ 的普通局部向量定义 $\mathcal W$。不同选择在重叠区相同，且给出 (1) 的中式。

在任何局部开角段上，取上述 $\Phi_0$，已经由 (4) 得其转动的局部质量型正则性。若另乘紧角窗，则用支在略大区域的读数实现，乘子在质量型图有界。因而 $\mathcal W$ 在正长度和开角段局部属于质量型域。这个陈述没有将角段的锐指标当作质量型乘子。

**范围。** 此页在单条切线上用二原子支撑推得第二份调和波。在 02 的回归测度下，$B>0,\ V=B$ 由[二原子稿](binary.md)给出几乎每条切线的此支撑，故可逐条应用本页，只须保留所列逐条域条件。下一步须检验该波和原波的质量域耦合。未证明所有原子情形都是二原子。
