# 非负背景的磁荷梯度闭凸包决定场律

本页采用 [t13s 磁泛函 (2)–(5)](../../20261211-tangent-uniqueness/transport/charge.md)、[磁荷斜率 (2)](../slope.md)、t13v [小区远端式 (1)](../../20261211-ising-kac-fold/amplitude.md) 和[同尺寸硬钉恢复](../../20261211-ising-kac-fold/extremal/capacity.md) 的候选输入。不要求尺度律或两条切线先有共同二点函数。核心是闭凸包在某枚正窗上取零时，仍有一个可辨认的最大元。

## 结论

对任一实际切线的正倍数 $X$，用光滑紧支实源 $h\ge0$，写
$$
 b_X(h)[f]=D Q_X(h)[f],\qquad
 S_X^+(f)=\sup_{h\ge0}|b_X(h)[f]| .
$$
$f$ 可取任意有号光滑紧支实窗。$b_X(h)$ 是 $0\le b\le1$ 的密度，用 $L^\infty$ 的弱星拓扑。记 $\mathcal B_X$ 为全部这些密度的闭凸包。则
$$
 \boxed{\quad
 S_X^+= S_Y^+\quad\Longleftrightarrow\quad
 \mathcal B_X=\mathcal B_Y\quad\Longleftrightarrow\quad
 X,Y\text{ 的场律只差一个正常数}.\quad}                          \tag{1}
$$
此处实背景始终非负。任意有号背景给出更大的上确界，不能直接代入 (1)。

## 一枚非负窗的零面

给定非负光滑紧支 $\phi$，定义
$$
       b_X^\infty(\phi)=\lim_{t\uparrow\infty} b_X(t\phi).
$$
由 FKG、DSS 及 GHS，$0\le b_X(h)\le1$，且 $b_X(h)$ 随非负 $h$ 增大逐点非增，皆按密度几乎处处理解。只需先在原格对带场截断二点用这些不等式，取远端后按格胞传递。因 $Q_X(t\phi)$ 有界且 $dQ_X(t\phi)/dt=b_X(t\phi)[\phi]$ 非负非增，极限密度属于 $\mathcal B_X$ 且在 $\phi$ 上取零。还有
$$
   \boxed{\quad b_X^\infty(\phi)=
              \max\{b\in\mathcal B_X:b[\phi]=0\}\quad}           \tag{2}
$$
其中取密度的几乎处处偏序，主张同一枚密度同时支配该面上的全部点。

事实上给任意 $f\ge0$ 和 $s,t>0$，有
$$
 \begin{aligned}
       Q_X(h+s f)-Q_X(h)
          &\le Q_X(h+t\phi+s f)-Q_X(h+t\phi)+t b_X(h)[\phi]\\
          &\le s b_X(t\phi)[f]+t b_X(h)[\phi].
 \end{aligned}
$$
首行只用磁荷单调与沿 $t\phi$ 的凹性，次行用 GHS。另一方面，按[斜率 (2)](../slope.md)，沿 $s f$ 的二阶导数绝对值至多 $2\int f\sqrt{K_X(f,f)}$，统一于 $h$。因而
$$
        b_X(h)[f]\le b_X(t\phi)[f]
           +\frac ts b_X(h)[\phi]+s\left(\int f\right)\sqrt{K_X(f,f)}.
                                                                    \tag{3}
$$
这个仿射上盖直接传给 $\mathcal B_X$。当 $b[\phi]=0$，先送 $s\downarrow0$ 再送 $t\uparrow\infty$ 即得 (2)。

## 允许趋于极限以前任意选背景

若 $X_j\Rightarrow X$ 是单位留在正紧集的实际切线，令 $\mathcal C$ 为 $0\le b\le1$ 中的闭凸集，满足
$$
  \mathcal B_X\subset\mathcal C\subset
     \overline{\operatorname{conv}}
       \{\text{任取 }h_j\ge0\text{ 后 }b_{X_j}(h_j)\text{ 的所有子列聚点}\}.
$$
则 (2) 中 $\mathcal B_X$ 可换成 $\mathcal C$。确实 (3) 的第一项在固定 $t,\phi,f$ 时连续，误差系数也有共同上盖。对极限集应用同一证明即可。用实际原格沿格宽分母 $r\to\infty$ 的版本也一样。此时取原格远端磁荷的站梯度作为各物理格胞中的常数密度，$h_j$ 可为任意有限支撑非负站表。对固定 $f,\phi$ 取 $u_r$ 乘格胞积分为站剂量，格磁荷除以 $u_r$，(3) 中的方差正好是 $K_{X_r}(f,f)$，由[斜率稿格上版本](../slope.md)逐站 Cauchy 或该稿所用的三阶延展窗界。最后用固定窗的矩与磁荷传递。这里没有交换上确界与取极限。

若 $\mathcal C$ 是相应的全体聚点闭凸包，或 $\mathcal B_{X_j}$ 沿一条子列的紧集 Hausdorff 极限，均满足上述夹逼。单位球上的弱星拓扑可度量，因为 $L^1$ 可分。对 Hausdorff 极限，固定背景的连续性给第一层包含，(3) 本身也直接传递，故不需要另证明第二层包含。

## 从绝对支撑读出单侧支撑

任取非负光滑紧支概率窗 $p$，记 $p_y=\tau_y p$。令 $M>\int|f|$。则
$$
      \sup_{b\in\mathcal B_X}b[f]
             =\lim_{|y|\to\infty}\big(S_X^+(f+M p_y)-M\big).        \tag{4}
$$
左边非负，例如用一枚在 $f$ 支撑上严格正的窗作 (2)。任何 $b$ 都有 $0\le b[p_y]\le1$，绝对值中的负支至多 $\int|f|$，得到上盖。反向固定 $h\ge0$，由[磁荷远端 (1)](../../20261211-ising-kac-fold/amplitude.md) 有 $b_X(h)[p_y]\to1$，再取上确界。故绝对支撑决定普通支撑，后者由分离给闭凸包。也可对闭凸包论证时直接只用 $C_c^\infty$ 方向，因为这些在 $L^1$ 稠密。

## 在变动背景的绝对支撑上直接读零面

对前述任意扩展集 $\mathcal C$，设 $S_{\mathcal C}(v)=\sup_{b\in\mathcal C}|b[v]|$。对 $f,\phi\ge0$，令 $M_n=1+n\int\phi$。则
$$
 \boxed{\quad b_X^\infty(\phi)[f]=
       \lim_{n\to\infty}\limsup_{|y|\to\infty}
          \big(S_{\mathcal C}(f-n\phi+M_n p_y)-M_n\big).\quad}       \tag{4a}
$$
内层也可换成下极限。负支减去 $M_n$ 至多为 $-1$，正支至多为 $\sup_{b\in\mathcal C}(b[f]-n b[\phi])$。由紧性，后者非增趋于 $\phi$ 零面上的最大值，即 (2)。反向对每个固定 $n$ 用任意固定 $b_X(t\phi)$ 下盖，先令 $|y|\to\infty$ 使远置正窗读数趋一，再令 $t\to\infty$。这就避免了任取背景在远处是否仍恢复到一的问题。若两条实际切线的任意上述扩展集有同一绝对支撑，仍能从中得到相同的 (2)。

## 由零面恢复硬钉磁荷

取任一有限非空、互有正距的等大有理立方图样 $D$，令 $\phi_D=\mathbf1_D$。在 (2)–(4a) 中可用这种有界紧支窗。对固定 $t$，用支撑在共同盒内且一致有界的非负光滑窗作 $L^1$ 逼近，二点的近对角可积、Wick 和磁泛函一次界传递指数权及 $b_X(t\phi_D)$ 在固定测试上的值。对梯度密度改测试时，用 $0\le b\le1$ 即可。因此 (3) 与所属闭凸集不变。按[硬钉稿](../../20261211-ising-kac-fold/extremal/capacity.md)及[软硬传递 (1)、(7)](../../20261211-tangent-uniqueness/box/fixed.md)，$\lim_{t\to\infty} Q_X(t\phi_D)=C_X(D)$。

对固定 $t$，将 t13v [小区远端式 (1)](../../20261211-ising-kac-fold/amplitude.md) 用于格胞近似，观测点取距原点 $l$ 的 $p_{le_1}$。由于场非负，误差以同一磁荷的平方支付，故
$$
        1-b_X(t\phi_D)[p_{le_1}]
             =K_X(l) Q_X(t\phi_D)^2(1+o(1))                        \tag{5}
$$
其中 $l\to\infty$，误差对 $t>0$ 一致。具体地，格磁荷除以 $u_r$、轴二点乘 $u_r^2$；相对误差为固定支撑半径与 $l$ 之比的统一正幂，另有窗内二点的相对变化趋零，后者由径向二点的滑动幂和分离尺度梯度界。先对固定 $t,l$ 取格极限，再利用一致误差送 $t\to\infty$。对任一参照图样 $D_0$，正荷非零，得
$$
  \boxed{\quad
   \frac{C_X(D)}{C_X(D_0)}=
    \lim_{l\to\infty}
      \sqrt{\frac{1-b_X^\infty(\phi_D)[p_{le_1}]}
                 {1-b_X^\infty(\phi_{D_0})[p_{le_1}]}}.\quad}       \tag{6}
$$
故只用 (2) 即能读出全部等尺寸硬钉磁荷比。由所引 t13v 的恢复定理即得场律只差常数。反向若场乘 $c>0$，则 $Q_{cX}(h)=Q_X(ch)/c$，梯度仅重新参数化，故 (1) 成立。

## 推论与边界

* 若 $\mathcal B_X\subset\mathcal B_Y$，则所有 $b_X^\infty(\phi)\le b_Y^\infty(\phi)$。这一步只用 (2)。
* 若固定探针方差一的实际切线在所有有号窗给同一 $S^+$，或任意两条格宽列可以取子列使上述实际梯度的闭凸包有共同极限，则由 (2)、(6) 及[单位换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)得 Comparator C。所需的跨格宽同一性尚待证明。
