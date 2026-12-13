# 两个分离中心的真实位移与逐份纵移

ising-max-03，Lacia。接[联合密度 (1)–(3)](kernel.md)、[给定份额副本 (1)–(2)](fiber.md)（`be4d40bf`）、[一侧降频 (2)](sector.md)，另用 02 [截锥域 (1)][domain]、[全偶低带 (1)][full]（Git blob `35c15bad9e21`、`68796dcaf62e`）、08 [剖面 (1)–(2)][profile]及其候选前件。此页核对一个适于分腿的稠密表。$c_{1,i},c_{2,i}$ 距离 $\asymp R_i$，$R_i\to\infty$。省略指标。$b_1,b_2$ 在原空间为剖面稿的两份额荷 $H_{1-d_2},H_{d_2}$，各自的平台含对应中心半径 $cR$ 的邻域，$\tau=b_2/b$。本页取 $0<\kappa_0<\kappa<1$。

## 表及结论

原空间取 $A_1,A_2$ 为相对两中心的固定有界局域提升，分别严格位于 $u>0,u<0$，各自翻号奇。先在小紧支的 Poincaré 群上磨光，保持严格符号，再在 $v$ 沿 Schwartz 核卷积使转移支于正紧带。用 $A_j(t)$ 表纵移 $t$ 共轭。两枚元及固定有限阶平移导数有共同算子上盖，截去纵尾 $|v|>T$ 的代价为任意 $T$ 逆幂。局域盒、群磨光和纵移在各自中心取坐标。由[给定份额稿的稠密性](fiber.md#处处可用的稠密表)，在正紧 $b_j$ 段各自的 $b$ 纤维能一致逼近任意连续奇强纤维。要求两枚的 $u$ 符号相反不影响单份稠密，取局域元时可另作最后一次纵推进平均。

令 $v=A_1 A_2\Omega$，$v^\otimes=A_1\Omega\otimes A_2\Omega$，$v_*$ 为后者的极限截面。设 $f_i$ 支在固定内紧份额段，满足
$$
   \|f_i^{(j)}\|_2\le C_j R_i^{j\kappa_0}\quad(j\ge0),\qquad
                        |f_i|^2 d\tau\Rightarrow_\omega d\mu .
$$
取固定正紧总量窗 $\theta$，记 $g(x_1,x_2)=\theta(x_1+x_2)f_i(x_2/(x_1+x_2))$，延零；$\check g$ 采用 $g(x)=\int e^{it\cdot x}\check g(t)\,dt$ 的规范，设 $W=R^\kappa$。有
$$
 \boxed{\begin{aligned}
   [g(b_1,b_2)v]&=I_f(\theta(b)v_*),\\
   g(b_1,b_2)v&=\int_{[-W,W]^2}\check g(t)
                          A_1(t_1)A_2(t_2)\Omega\,dt+o(1).
 \end{aligned}}                                                      \tag{1}
$$
第一行是给定份额稿的同一等距。这里没有在实轴先取 $a$ 阻尼。下文将原空间平移的两类误差分开。

## 单个位移

令 $U(t)=e^{i(t_1 b_1+t_2 b_2)}$。则
$$
   \| U(t)v-A_1(t_1)A_2(t_2)\Omega\|
              \le C W/R^2+O_N(R^{-N})\qquad (|t|_\infty\le W).       \tag{2}
$$
单中心比较由共同位置谱立即得到
$$
 \|(U(t)-e^{it_j b})A_j\Omega\|
            \le C W R^{-2}\|H_{(y-c_j)^2}A_j\Omega\| .
$$
最后图范数有共同上盖。具体可取两份截锥模生成元之差，如 02 域稿的仿射群证明。在局域盒中群磨光的统一性，可用[模能量 (1)][boost]的实时间光滑窗一节，对原点附近一对固定大小截锥和普通楔应用，纵卷积与该荷对易。

为将两条单中心式相加，须有 $U(t) A_1 U(t)^*$ 与 $A_2(t_2)$ 交换至任意 $R$ 逆幂。截两枚元原纵卷积到宽 $W$。取横剖面 $p$，在第一中心固定比例 $R$ 邻域为 $4W$，在第二中心同样邻域为 $-4W$，其余绝对值至多 $4W$。第一截后元从属 $W_p$ 的左对楔，由 $u>0$ 和平台外二次项至少 $c'R^2$。共轭后切口变为 $p+t_1(1-d_2)+t_2d_2$。第二截后元移 $t_2$ 后仍在此切口的右楔，用 $u<0$ 和同一二次余量。因此交换成立。原 $A_1(t_1),A_2(t_2)$ 也可交换至同一精度。先替换第二真空腿，交换，再替换第一腿，即得 (2)。

对 $g$，Plancherel 给 $\|\check g\|_2\le C$，盒内一次范数至多 $C W$，盒外一次范数任意 $R$ 逆幂，由导数条件与 $\kappa_0<\kappa$。对 $|g|^2$ 的逆变换同样有
$$
           \|\mathcal F^{-1}|g|^2\|_1\le C W,\qquad
              \text{盒外一次尾为任意 }R\text{ 逆幂}.                \tag{3}
$$
盒外用一维 Sobolev 和固定高阶分部。盒内见[联合 Fourier 稿 (3)](sector.md)，按总量分部，留 $\int |f_i(w)|^2(1+|(1-w)t_1+w t_2|)^{-m}\,dw$，对盒积分至多 $C W$。于是 (2) 代入得 (1) 第二行，总误差 $O(W^2/R^2)+o(1)$。

## 未阻尼的一槽

对 $v'=A_1'A_2'\Omega$ 取同类局域提升，$r$ 为共同 $u$ 移位。给任意 $s<1$，在 $|r|\le R^\sigma,\ |t|_\infty\le W$ 有
$$
 \begin{aligned}
  &\left|\langle e^{ir a}v', A_1(t_1)A_2(t_2)\Omega\rangle
      -\prod_{j=1,2}\langle e^{ir a}A'_j\Omega,A_j(t_j)\Omega\rangle\right|\\
  &\hspace{27mm}\le C_s R^{C_s'\sigma}(\sqrt W/R)^{2s}
                                                +O_N(R^{-N}) .      \tag{4}
 \end{aligned}
$$
$\sigma>0$ 足够小。截掉各纵尾如前。两中心互换后每个中心得一枚中心化**偶**乘积 $B_j$，支于 $|u|\lesssim R^\sigma,\, |v|\lesssim W,\,|y-c_j|\lesssim1$；次数固定的法向导数有共同界。两乘积相对纵移 $|l|<R^{2-2\sigma}$ 仍严格类空。故 $\langle B_1^*\Omega,e^{ilb} B_2\Omega\rangle$ 在此区间以交换后的式子拼到下半面，在相应直径的圆盘内有共同常数上盖。用宽 $R^{2-3\sigma}$、固定任意多阶正次矩为零的光滑紧支积分一核在实轴取平均，误差 $O_N(R^{-N})$，由内圆 Cauchy 界。因而只需两槽的 $b\le R^{-2+4\sigma}$ 质量。$a>R^\sigma$ 的尾按法向导数任意阶去掉。

在单位 $(u/R^\sigma,v/W,(y-c_j)/\sqrt{W R^\sigma})$ 下，动量为 $R^\sigma a,W b,\sqrt{W R^\sigma} k$，定位为固定盒。将 02 全偶低带 (1) 交换两光轴，取 $E\asymp R^{2\sigma}$，低轴参数取 $R^{1-2\sigma}/\sqrt W$。故每槽范数至多 $C_s R^{C'_s\sigma}(\sqrt W/R)^s$。相乘即得 (4)。$\sigma$ 可在选 $s$ 之后取小。

现在把 (2) 和 (4) 作用于 $|g|^2$ 的 Fourier 展开。先取 $s$ 充分近一，使 $\kappa(1+s)-2s<0$，再取 $\sigma$ 小。由 (3)，相对两个独立中心的误差趋零，允许在 $r$ 上再积任一固定 Schwartz 核。特别可在第一槽施加 $e^{-l a}$，$l>0$，以其正轴乘子的 Schwartz 延拓反演。$|r|>R^\sigma$ 的余项只需共同粗界和 (3)。也允许取 $r=0$。

由此原列 $g(b_1,b_2)v$ 的范数极限是 $\theta(b)v_*$ 在底测度 $d\mu$ 上的范数。与 $g(b_1,b_2)e^{-l a} v$ 的配对也为相应乘积中的配对。后一个向量已知属于 $I_f$，见给定份额稿 (2)。在乘积表示中先对每个固定 $l$ 用逐 $b_j$ 一致强收敛，再令 $l\downarrow0$，阻尼表趋于 $\theta(b)v_*$。比较平方距离得 (1) 第一行。

[domain]: ../../20261211-ising-c4-02-entropy/review/domain.md
[boost]: ../../20261211-ising-c4-02-entropy/domain.md
[full]: ../../20261211-ising-c4-02-entropy/beam/full.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
