# 一次小扰动后的单路径磁荷增长

本页在一对独立的归一磁切线上算一个标量递推。原格上的实现见[规则表](array.md)。使用 t16v 的[远端磁荷与恢复 (1)–(5)](../../20261211-tangent-uniqueness/transport/charge.md)、[三近一远 (3)](../../20261211-tangent-uniqueness/quadratic/overlap.md)、[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、[原格换元](../../20261211-tangent-uniqueness/transport/mesh.md)。沿用各自的候选状态。本页给出带严格速率间隙的条件判据，**未证明所需的增长上界**。

## 两枚独立的场

固定三维最近邻、单位耦合、精确临界、零场、无限自由态，用同一正高斯体窗的真实标准差归一化。任选两条实际磁切线，允许相同。用 $X,Y$ 表把各自场拉回 $x_0+LD$ 的独立样本，$D=(0,1)^3$，$L\ge1$ 为固定整数。拉回时保持窗的质量，不再改振幅。$\mathcal L_Z$ 是相应远端泛函，归一为 $\mathcal L_Z Z(f)=I(f)=\int_D f$。它作用在联合式中时先积掉其它独立量。记
$$
 d_Z=E Z(1)^2,\qquad
 Q_Z(f)=3I(f) E Z(f)^2-\mathcal L_Z[Z(f)^3],
 \qquad Z=X,Y .
$$
常数一读整个 $D$，按二点可积性作二次极限。以下固定**一枚**非负光滑紧支概率窗 $w$ 于 $D$，所有场和立方均用同一枚。$d_Z$、$Q_Z(w)$ 均严格正，且
$$
               0<c_w\le Q_Z(w)/d_Z\le C_w<\infty .               \tag{1}
$$
确实，按立方边长的标准差再换单位得到另一条实际切线。换场单位 $c$ 使 $d,Q$ 都乘 $c^2$。对重新定标的紧族，用三近一远的下盖在 $w$ 的正平台内取三个互离小球，用 GKS、Lebowitz 在余部保非负并作上盖，得到一致常数。$d$ 的上下盖直接用二点。除 (1) 等统一结论外，估计常数可依赖所取立方、窗和场对。

对任一非负非零光滑紧支窗 $f$，记
$$
 C_Z(t;f)=E\cos(tZ(f)),\qquad
 T_Z(t;f)=\frac{\mathcal L_Z\sin(tZ(f))}{t C_Z(t;f)}-I(f).
$$
由翻号与高斯型矩上盖，第一式和分子整，在实零点附近
$$
         T_Z(t;f)=\tfrac16 Q_Z(f)t^2+O_f(t^4).                   \tag{2}
$$
若原两条方差一场律不同，则在某个 $L$ 和某枚 $f$ 上两式中的 $T$ 不同，因小正源上的倾斜磁荷 $L_Z(tf)$ 可由 $T_Z$ 的 Taylor 系数恢复，再用所引远端恢复稿。可先固定立方左端 $x_0$，靠平移不变性把任意有界域移入充分大的立方。这一步不把三次磁荷相同当成整场同律。

## 一步

给定正数 $a,b$ 和 $V>0$，放 $u=a/(a+b)$，$v=1-u$。$V$ 表上一步读数方差除以该步两层总磁振幅的平方。给一个增幅 $q>1$，取与两条场独立的实标准白噪声 $G$。只用两个固定实窗，故也可直接取其二维高斯边际。置
$$
 \begin{aligned}
 d(u)&=u^2d_X+v^2d_Y,\qquad D_*^2=V/q,\qquad B=d(u)+D_*^2,\\
 U_g&=uX(g)+vY(g)+D_*G(g),\qquad t=\eta/\sqrt B,\\
 c&=I(f)E\cos(tU_f),\\
 W&=(1-\epsilon c)U_1+\epsilon\,\sin(tU_f)/t .
 \end{aligned}                                                     \tag{3}
$$
给定参数后 $t,c$ 都作定数。$B=E U_1^2$。对输入场 $uX+vY+D_*G$ 的变分密度为 $1+\epsilon(f(z)\cos(tU_f)-c)$，选 $\epsilon(I(f)+\|f\|_\infty)\le1/2$ 后处处为正，其普通期望积分为一。可取 $\epsilon=0$。沿用实际单位的两个相对份额为
$$
 \begin{aligned}
  m_X&=\mathcal L_X(W)/u=1+\epsilon A_X,\qquad
  m_Y=\mathcal L_Y(W)/v=1+\epsilon A_Y,\\
  A_X&=e^{-t^2 D_*^2\|f\|_2^2/2}
     C_Y(tv;f)\left(\frac{\mathcal L_X\sin(tuX(f))}{tu}
                                   -I(f) C_X(tu;f)\right).
 \end{aligned}                                                      \tag{4}
$$
$A_Y$ 交换 $X,u$ 与 $Y,v$。这是由独立性和翻号直接展开。括号在 $u=0$ 时取零。特别是两余弦非零时，$A_X,A_Y$ 为 $T_X(tu;f),T_Y(tv;f)$ 乘同一因子。由 FKG 或 (4) 取充分小 $\epsilon$，两乘数正。更新为
$$
            a'=a m_X,\quad b'=b m_Y,\qquad
            V'=\frac{E W^2}{(u m_X+v m_Y)^2}.                    \tag{5}
$$

取终深参数 $n$，初值 $(1,1,V_{\rm in})$，$V_{\rm in}>0$ 可任意固定。增幅始终为 $q=1+n^{-1/2}$。先用一次 (3)–(5)，允许任意上述 $f$、充分小的固定 $\eta_0,\epsilon_0>0$，也允许 $\epsilon_0=0$。称这次更新为起步。随后作 $n$ 次主更新，仅取 $f=w$、固定 $\eta>0$ 及
$$
                        \epsilon=A/\sqrt n.
$$
$A>0$ 是固定参数，先送 $n\to\infty$。主更新既不需要在不同窗间选择，也没有按磁荷比调整频率，频率只用输入方差。用下标 $0$ 表完成起步以后的量，下标 $i$ 表此后第 $i$ 次的结果。

## 极限方程

写 $\ell_i=\log(a_i/b_i)$，$\ell_*=\lim_{n\to\infty}\ell_0$ 取起步中 $q=1$ 的值。令 $c_\eta=\eta^2\exp(-\eta^2\|w\|_2^2/2)/6$。则
$$
 \boxed{\quad
     \lim_{n\to\infty}\ell_n=l(A),\qquad
     \frac{dl}{ds}=c_\eta
          \frac{Q_X(w)e^{2l}-Q_Y(w)}{d_X e^{2l}+d_Y},
                    \qquad l(0)=\ell_* .
       \quad}                                                       \tag{6}
$$
分母处的方差为立方均值方差，分子用主窗的三次缺口。

先看方差。由 (2)–(4)，对全区间 $0\le u\le1$ 有
$$
        |A_X|+|A_Y|\le C/B,\qquad
 A_X=c_\eta\, u^2 Q_X(w)/B+O(B^{-2}),                             \tag{7}
$$
另层同理。这里 $B\ge c>0$，当 $B$ 有界时直接用 (4) 即可。大 $B$ 时 $t^2D_*^2=\eta^2(1-d(u)/B)$。置 $Z_g=uX(g)+vY(g)$。在 $E[U_1\sin(tU_w)/t]$ 中，对 $D_*G(1)$ 作高斯分部积分，贡献正好为 $D_*^2 c$。于是
$$
 \begin{aligned}
 \left|E[U_1(\sin(tU_w)/t-cU_1)]\right|
    &=\left|E[Z_1\sin(tU_w)/t]-c\,d(u)\right|\le C ,\\
 E[(\sin(tU_w)/t-cU_1)^2]&\le C B .
 \end{aligned}
$$
第一行在 $Z_1$ 的项中先对高斯平均，剩余正弦除 $t$ 由 $|Z_w|$ 上盖。由 (5)、(7)，有
$$
                V'=V/q+d(u)+O(\epsilon+\epsilon^2 B).             \tag{8}
$$
这一步若直接以两个输入的 Lipschitz 常数相乘，只得 $O(\epsilon B)$，无法取任意固定 $A$。

写 $\delta=n^{-1/2}$。起步后 $V_0$ 有固定正上下界。事实上 $\epsilon_0$ 可取足够小，起步对 $U_1$ 的二次改动任意小，且两乘数一致近一。因 $C\epsilon^2=o(\delta)$，(8) 由两条几何级数夹住，得
$$
       V_i\asymp_A \min(i+1,1/\delta),\qquad
       V_{i+1}=V_i/q+d(u_i)+O_A(\delta).
$$
$B_i=V_i/q+d(u_i)$ 也有同样界。由 (7)，$|\ell_{i+1}-\ell_i|\le C_A\delta/B_i$。因此头 $i_0=\lceil C_0\delta^{-1}\log n\rceil$ 步的总变化为 $O_A(\delta\log n)$。对 $i\ge\lceil\delta^{-1}\rceil$，
$$
 \left|V_{i+1}-(q/\delta)d(u_{i+1})\right|
       \le q^{-1}\left|V_i-(q/\delta)d(u_i)\right|+C_A\delta .
$$
确实 $d$ 与 $u=e^\ell/(1+e^\ell)$ 的导数有界，$u_i$ 的一步变化为 $O_A(\delta^2)$。取 $C_0$ 充分大，几何求和后在 $i\ge i_0$ 上 $B_i=(q/\delta)d(u_i)+O_A(1)$。故主段
$$
 \ell_{i+1}-\ell_i=\frac{A}{n}\,c_\eta
     \frac{u_i^2 Q_X(w)-(1-u_i)^2 Q_Y(w)}{d(u_i)}
                         +O_A(n^{-3/2}).
$$
右端的速度有界且全实 Lipschitz，头段步数 $o(n)$ 且变动趋零，按常步 Euler 估计即得 (6)。

## 非线性种子和速率间隙

若 $Q_X(w)\ne Q_Y(w)$，可取零起步，$\ell_*=0$。若二者相等而两场不同，先取上述能检出的立方与 $f$，在 (4) 中 $u=v=1/2$，选择足够小的 $\eta_0>0$，使两枚 $T$ 不等且两余弦为正。于是任意充分小的固定 $\epsilon_0>0$ 已有 $\ell_*\ne0$。两情形均有
$$
               \ell_*\ne \tfrac12\log[Q_Y(w)/Q_X(w)] .
$$
当判别窗要求换一个立方时，应先选好立方再分两种情形。起步无需知道最早不同的 Taylor 阶数。由 (6) 右侧对 $l$ 严格递增，若起步在零速度点上方，$l(s)\to+\infty$，否则趋于负无穷。因此
$$
 \boxed{\quad
  \lim_{A\to\infty}\frac{l(A)}A=
     \begin{cases}
       c_\eta Q_X(w)/d_X &\text{向正侧},\\
       -c_\eta Q_Y(w)/d_Y &\text{向负侧}.
     \end{cases}
 \quad}                                                            \tag{9}
$$
由 (1)，两者的绝对值都至少 $c_\eta c_w>0$。**下界不依赖原来场律之间的距离。** 进入恒定速率区的时间则可以任意久。

若两场同律，任意起步均给 $\ell_*=0$，且每个有限深度都保持 $a_i=b_i$。故对任一对不同的实际切线，某个立方及一次起步就给 (9) 的严格间隙。作为只读一对场律的判据，每对、每立方、每起步有 $\liminf_{A\to\infty}|l(A)|/A=0$ 等价于全部归一切线相同。相应的格距与换单位量词依[原格稿末节](../../20261211-tangent-uniqueness/transport/mesh.md)回到 C。此措辞只迭代场律给出的标量和高斯输入，**没有**说任意两列格距都能按[规则表](array.md)作一次真实同表递推。实际固定整数倍率的充分性另需首次退出等输入。
