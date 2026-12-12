# 单磁波的奇异角通量

Lacia，`ising-02`。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线。采用[任意横窗 (1)](profile.md)、[磁源 (2)](../front/variance.md)、[无原子](../infinite/atom.md)、[全扇区范围](../infinite/scope.md)、t16w [真长度支撑 (2)](../../20261211-conformal-locality/light/scalar.md#长度支撑)、[转动 (1)、(3)](../../20261211-conformal-locality/marginal/rotation.md)、[奇扇区 (4)](../../20261211-conformal-locality/midpoint/direction.md#转动的支撑性质)和全部候选前提。涉及纯奇异性时另用 08 [逐份纯奇异 (1)](../../20261211-ising-c4-08-even-spectrum/normal/singular.md)的磁奇扇区版本，保留该稿对[法向壳 (1)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md)适用扇区的限定。以下不从偶网的估计单独推出奇网结果。

**勘误**　08 指出原转动 (2) 的单频证明少一份质量。本文只用其 (1)、(3) 的链式和图核。磁列所需的光滑紧窗及 Schwartz 窗图改用[任意横窗 (1)](profile.md)的主证，低频窗也可直接用[环带 (1)](../isolate/ring.md)。

## 只给一枚预解波

取固定 $z>0$，
$$
        u=J_X[(m^2+z)^{-1}],\quad \mathcal J=MS,\quad
        \kappa=\Lambda^2,\qquad
        E F=\langle u,F(p)u\rangle/\|u\|^2 .
$$
$\rho$ 为 $E$ 的概率律。考虑额外条件
$$
                           \mathcal J\kappa u=0.                      \tag{1}
$$
这是 10 提问中的**假设**。未由上游在一般切线上证明。取[出入流](current.md)的 $L$。在 (1) 下，对所有实光滑紧窗柱函数 $F$ 有
$$
  \boxed{\qquad
     E LF=0,\qquad
     E(\kappa LF)=\frac{\Re\langle\mathcal J F u,\kappa^2u\rangle}
                              {\|u\|^2}.
    \qquad}                                                         \tag{2}
$$
右槽只需质量一阶图，左槽可在其反对偶。不要求 $\mathcal J\kappa^2u$ 先有普通范数。

由此有以下结论。

* 无需 08 纯奇异，对任意内紧环 $I\Subset\mathbb R^\times$ 及整数 $k\ge2$，$E[p(RI)^k]=o(R^{-2k-1})$。同环两次采样由 08 提议。单次 $O(R^{-3})$，即使无 (1) 也可从 t16w [逐频率 (1)](../../20261211-conformal-locality/escape/far/analytic.md)得到。
* 采用 08 纯奇异，(2) 右边在位置谱上为一份对 $\rho$ 纯奇异的有限有号测度。因此若它可对 $\rho$ 绝对连续地实现，便有给定 $\kappa$ 后的**整份**圆周平移不变。只需
  $$
       |\Re\langle\mathcal J F u,\kappa^2u\rangle|
                         \le C\|F u\|                              \tag{3}
  $$
  对所有实光滑紧窗柱函数成立。特别，$\kappa^2u\in\operatorname{Dom}\mathcal J$ 足够，不需假设这一波零自旋。实际模型上尚未得到 (3)。
* 不用纯奇异时，若上式左侧总为零，也得相同结论。这时由出入流稿 (5) 的有号测度公式与 (2) 知推前差为零，那里只在认定奇异性时用到每份 $p$ 纯奇异。

## 两次长度权

用 $D_m=(1+M^2)^{1/2}$。由余弦支撑，$u$ 有任意次长度矩。可将预解式在余弦时间的密度 $e^{-\sqrt z|t|}/(2\sqrt z)$ 按远端单位段作光滑偶分割，段内质量窗任意阶快降半范数按 $C_N e^{-c|t|}$ 控制。中心段用底空间预解式减远段，支撑结论也成立，例如先把中心段在时间变量磨光，质量侧乘一致有界且趋一的因子。故 $E\kappa^l$ 对每个正整数 $l$ 有限。

取 $g_R(x)=x^2\chi(x/R)$，$\chi$ 为有界非负光滑紧窗，在零附近恒一，$0\le\chi\le1$。写 $K_R=p(g_R)$。则
$$
             K_R^j u\longrightarrow\kappa^j u
               \quad\text{于 }D_m\text{ 图},\qquad j=1,2.          \tag{4}
$$
确实对两个半径所取的差 $P=K_R^j-K_S^j$，$P$ 在单点零概率上的值为零。由磁源消去和质量型链式，
$$
       \|(M^2+z)^{1/2}P u\|^2
          =\|u\|^2 E\left[p(v^2)-p(v)^2\right],\qquad
       v=jK_R^{j-1}g_R'-jK_S^{j-1}g_S'.
$$
$|g_R'|\le C|x|$，故由长度矩和支配收敛得 (4)。这里右端只取对 $p$ 的二阶矩。

$\mathcal J u=0$，任意横窗稿及 07 [乘积 (5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#只在一端作图逼近)给 $Fu$ 在 $D_m$ 和 $D_m^{-1}\mathcal J$ 两个图。相同链式给
$$
        2\Re\langle\mathcal J F u,K_R^j u\rangle
          =j\|u\|^2 E[K_R^{j-1}\mathcal B(F,K_R)] .
$$
对一枚生成元 $p(g)$，
$$
    \mathcal B(p(g),K_R)=p(xg'g_R'-(gg_R)')+p(g')K_R+p(g_R')p(g)
                  \longrightarrow p((x^2+\kappa)g'-2xg).
$$
$|p(g_R')|\le C\sqrt\kappa$，故两种权均可支配收敛。左边用 (4)，$j=1$ 时再由 (1) 将 $\mathcal J$ 移回。得 (2)。这里始终未把同一 $K_R$ 同时放入 $\mathcal B$ 的两槽。直接这样做会出现三阶远端项。

现在用出入流稿 (2)、(7)。若有 (3)，按 $F\mapsto Fu$ 的实 Hilbert 闭包，右侧泛函有一份 $L^2(\rho)$ 密度，故在纯奇异情形只能是零。仅凭 $E LF=0$ 推不到这一步，见该稿[例 (9)](current.md#不能只用紧柱平稳)。
