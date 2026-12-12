# 将径向凸函数的 Hessian 配成局部平方和

**第三批，候选条件证明。** 取[仿射消去 (1)–(4)](locality.md)的同一实际切线、光滑输入 $\psi$ 及二阶位置矩上盖。另将 $\psi$ 限于其中列举的两楔 Schwartz 单磁波或由紧局域光滑群卷积产生的高斯双楔态及它们的有限线性组合，用于固定推进下的远端估计。$B$ 为[光向缺陷 (1)](defect.md)的非负型。以下不需要内部质量有密度，也不作伸缩轨道平均。

## 结论

存在一枚固定实光滑紧支径向函数 $h$，$\int h\ne0$。对于 $h_{s,o}(Y)=h((Y-o)/s)$，$0<s\le1$，$o$ 为任意平面位置，存在有限的 $m$ 使
$$
 \boxed{\qquad
      B(h_{s,o},h_{s,o})
         \le C_\psi (1+|o|)^m s^{-m}\tau^{p-1}.
 \qquad}                                                           \tag{1}
$$
$m$ 可固定，$C_\psi$ 只需前稿列出的上盖。先取中心为原点、$s=1$ 证明。用实对称矩阵记号 $dH^2=\nabla H\otimes\nabla H$。

## 径向与切向分量

取
$$
               0<\delta<\min((p-1)/2,1/3).
$$
以下造一枚光滑径向实函数 $\Phi$，及每个二幂尺度 $R_j=2^j$，$j\ge0$ 上固定有限数目的实光滑紧支函数 $H_{j,l}$，满足
$$
 \boxed{\begin{gathered}
        \nabla^2\Phi=\sum_{j,l} dH_{j,l}^2,\\
        H_{j,l}\text{ 支于 } |Y|\le C R_j,\qquad
        dH_{j,l}\text{ 支于 } c R_j\le |Y|\le C R_j
                                           \quad(j\ge1),\\
        \|\partial^k H_{j,l}\|_\infty
                       \le C_k R_j^{(1+\delta)/2-k},\qquad
        |\partial^k\nabla\Phi|\le C_k(1+|Y|)^{\delta-k}.
 \end{gathered}}                                                     \tag{2}
$$
梯度和局部有限，并有一枚 $H_{j,l}$ 为非零定号径向函数。第一行逐点成立。下面给出构造以避免假定一般嵌入定理给出这些尺度。

记径向距离为 $r$，角为 $\vartheta$。取正函数 $w(r)$，在零至一大固定半径上为一，随后按对数半径把斜率 $r w'/w$ 平滑地从零过渡到 $-(1-\delta)/2$ 并保持，始终介于二者。取
$$
       \Phi'(r)=r w(r)^2,\qquad
       \Phi''(r)=w^2+2rww'\ge\delta w^2.
$$
$\nabla^2\Phi$ 在单位径向、切向标架的两个系数为 $\Phi''$ 和 $w^2$。

对于角频率 $m\ge1$ 的两个函数
$$
        H_1=a(r)\cos(m\vartheta),\qquad
        H_2=a(r)\sin(m\vartheta),
$$
二者的梯度平方和在该标架为 $\operatorname{diag}(a'^2,m^2a^2/r^2)$。取一枚径向平方分割 $\sum_{j\ge0}\omega_j^2=1$，$\omega_j\ge0$，$\omega_0=1$ 于 $r\le2$，此后由固定重叠的二幂环组成，$|\partial^k\omega_j|\le C_k R_j^{-k}$。可从普通非负分割除以平方和的平方根得到。在 $r\le2$ 取 $w=1$。

选充分大的偶数 $m\ge4$，另取角函数 $\beta(r)$ 在 $r\ge1$ 为 $\pi/2$，在 $r$ 接近零时为 $c r^{m-1}$，满足
$$
        0<\beta(r)\le\pi/2\quad(r>0),\qquad
        0\le e(r):=r\beta'(r)\le \min(1/4,(m-1)\beta(r)).
$$
例如在 $s=\log r$ 上令 $\beta$ 为非负光滑函数 $e$ 从负无穷开始的积分。$e$ 先取正指数 $C e^{(m-1)s}$，然后使对数导数平滑减至零，延长常值段，最后用非增光滑截断在 $s=0$ 处归零。归一总积分为 $\pi/2$，常值段可足够长使最大值至多 $1/4$。$e'\le(m-1)e$ 给出其余上盖。

用如下振幅取一对角频率一的函数和每个 $j$ 一对角频率 $m$ 的函数，
$$
       a_*(r)=r w(r)\cos\beta(r),\qquad
       a_j(r)=m^{-1} r w(r)\sin\beta(r)\omega_j(r).
$$
第一对并入 $j=0$。其切向系数和恰为 $w^2$。原点处 $a_*/r$ 为光滑偶函数，$a_0$ 是 $r^m$ 乘光滑偶函数，故所有角函数在平面光滑。

## 留出非负的径向项

在 $r\ge1$ 上，$\sum_j a_j'^2\le C w^2/m^2$，由分割重叠、$rw'/w$ 上盖，常数与 $m$ 无关。选 $m$ 使此项至多 $\delta w^2/2$。在 $0<r<1$ 要核对
$$
             c(r)^2=1-(\cos\beta-e\sin\beta)^2
                         -m^{-2}(\sin\beta+e\cos\beta)^2>0 .
$$
当 $\beta\le\pi/4$，$e\le(m-1)\beta\le(m-1)\tan\beta$，末项至多 $\sin^2\beta$。若 $e>0$，中间平方严格小于 $\cos^2\beta$，若 $e=0$ 则前一上盖严格。当 $\beta\ge\pi/4$，中间平方至多 $\max(\cos^2\beta,e^2\sin^2\beta)\le1/2$，末项至多 $(5/4)^2/m^2$。原点附近 $e=(m-1)\beta$，故 $c(r)^2=2(m-1)\beta^2+O(\beta^4)$，正根为 $r^{m-1}$ 乘光滑偶函数。

在整个正轴定义
$$
      c(r)=\left(\Phi''-a_*'^2-\sum_j a_j'^2\right)^{1/2},\qquad
      H_{j,0}(r)=-\int_r^\infty c(t)\omega_j(t)\,dt.
$$
$m$ 为偶数，$H_{0,0}$ 在平面原点光滑。每枚 $H_{j,0}$ 在其环内侧恒定，外侧为零，所有径向平方和恰为 $c^2$。正轴大端 $c\ge c_\delta w$，各有限阶导数在每环用平方根的光滑性上盖。因 $w\asymp r^{(\delta-1)/2}$ 于无穷远，以上全部量均有 (2) 的导数上盖。取 $h=H_{0,0}$，非正且不恒零。

## 在同一组截断内比较

写 $\eta_j=\omega_j^2$。对紧支矩阵场用
$$
        \mathscr A(S)=\sum_{j\ge0}\mathcal A_{R_j}(\eta_j S).
$$
先在 $\nabla\Phi$ 上用分割，令 $V_j=\eta_j\nabla\Phi$，$S_N=\sum_{j\le N}\operatorname{sym}\nabla V_j$。每项在对应环，$R_j$ 单位的 $V_j$ 半范数为 $O(R_j^\delta)$。因此由[仿射消去 (2)](locality.md)第二行，及[二阶系数 (3)](jet.md)对固定可比截断的误差，
$$
 \begin{aligned}
    \sum_{j\le N}|\mathcal A_{R_j}(\operatorname{sym}\nabla V_j)|
         &\le C\sum_{j\ge0}
                (\tau^{p-1}R_j^{1+\delta-p}+\tau R_j^{\delta-1})
             \le C'\tau^{p-1},\\
    \left|\mathscr A(S_N)-\sum_{j\le N}
                       \mathcal A_{R_j}(\operatorname{sym}\nabla V_j)\right|
         &\le C\sum_j\tau^{p-1}R_j^{1+\delta-p}
             \le C'\tau^{p-1}.                                    \tag{3}
 \end{aligned}
$$
这里先取有限和，每个输入只对应固定数目的可比半径。

同样令 $G_N=\sum_{j\le N,l} dH_{j,l}^2$。两者在 $r\le cR_N$ 内完全相同，在 $r\ge C R_N$ 外均为零，但一般在末圈不同。不能据此直接忽略末圈。下面用[仿射消去 (2)](locality.md)和粗能量上盖验证其消失。

## 末圈

固定 $\tau$。若 $q_R$ 是 $R$ 单位的有界光滑窗，支在 $cR\le|Y|\le CR$，则对上述指定的 $\psi$ 有
$$
       \|(1+A)^{-1} L_{q_R}u\|\le C_{\psi,\tau} R^{-1-p},
       \qquad
       \|L_{q_R}u\|\le C_{\psi,\tau}R^{-(1+p)/2}.
                                                                    \tag{4}
$$
第二式由第一式和[分离稿 (3)](defect.md)的 $A L_{q_R}u$ 上盖插值得到。说明第一式的输入和定义域。用本端[二阶矩尾 (7)](../energy/tail.md)、[势 (8)](../boost/potential.md)、[实时间等号 (3)](../boost/limit.md)与[单磁波 (1)](../energy/packet.md)。

先设 $u=J\Omega$，$J$ 为一枚紧局域的有界光滑群卷积算子，或一枚实时间光滑紧支磁场。选半宽 $S\ge1$ 的中心真面方片，包含 $J$ 的零时因果投影并留正余量，取 $R\gg S$。对所有能量光滑向量 $v$，
$$
       \langle v,L_{q_R}u\rangle
        =\langle v,\mathcal U_{q_R}J\Omega\rangle
                      -\langle J^*v,\mathcal U_{q_R}\Omega\rangle .
$$
确实实时间应力在两处类空，先作足够薄的时间平均再按型移回零时。$L_{q_R}\Omega=0$。这里 $\mathcal U$ 是真空势的型极限，单独的 $\mathcal U\Omega$ 未断言为普通向量。

在势稿 (8) 的每一被积乘法中，减去只给出 $S$ 方片外记录的投影，因其与 $J$ 对易，差式不变。可先把高度截在紧段，使用单磁波稿在无界 $J$ 下的从属论证。二阶矩尾 (7) 的两臂上盖及 $\|\nabla^2 q_R\|_1\le C$ 给两处相同的绝对上盖
$$
 C\int_0^\infty l^{-2}
   \begin{cases}
       (l/R)^p (S/R)^p,& l\le R,\\
       (S/l)^p,&l>R
   \end{cases} dl
       \le C S^p R^{-1-p}
$$
乘 $\|v\|\|J\Omega\|+\|J^*v\|$。因 $p>1$ 可取高度极限。后一范数至多 $C_J\|(1+A)v\|$，磁场情形用单磁波稿 (1)。故得 (4) 所需负阶界。若 $R\lesssim S$，用[分离稿 (3)](defect.md)的初步图界，常数中另付固定的 $S$ 幂即可。

对高斯双楔态将右楔表示按推进参数积分，固定 $\epsilon$ 时各个 $S$ 和所用有限阶图常数至多随该参数绝对值指数增长。对 Schwartz 单磁波按时空半径的二幂环分割，支撑半径和所用半范数费用由高阶 Schwartz 衰减支付。$L_{q_R}$ 在 $\operatorname{Dom}A$ 上的图连续性允许这些积分或求和。这样得到 (4)。该步仅在固定 $\tau$ 要求 $R\to\infty$，未使用这些常数关于推进的一致性。

任一对称矩阵场 $S_*$ 支在 $cR\le |Y|\le CR$，$R$ 单位的固定充分多阶半范数至多 $C R^{\delta-1}$。在[二阶系数 (3)](jet.md)中改用支在稍大环的两份截断，仍在原支撑附近为一。按四次零点式只花 $O(\tau^{p-1}R^{1+\delta-p})$。余下按坐标展开为固定有限个张量积，提出 $R^{1+\delta}$ 后各槽均满足 (4) 的窗上盖。由 $P$ 的定义，一个因子用 (4)，另一个用普通的 $A L_f u,L_f M_0u$ 上盖，得
$$
   |\mathcal A_R(S_*)|\le C_{\psi,\tau} R^{1+\delta-(1+p)/2}
                         +C_\psi\tau^{p-1} R^{1+\delta-p}
                          \longrightarrow0 .                        \tag{5}
$$
这一步正需要 $\delta<(p-1)/2$。对 $S_N-G_N$ 的有限个末圈取 $R\asymp R_N$，给
$\mathscr A(S_N)-\mathscr A(G_N)\to0$。

## 非负项的和

对 $G_N$ 逐项换成对应尺度的截断，再用[仿射消去 (2)](locality.md)第一行。记 $c_{j,l}$ 为 $H_{j,l}$ 的内片常数，$j=0$ 时取零。得到
$$
 \left|\mathscr A(G_N)
   -\sum_{j\le N,l} B(H_{j,l}-c_{j,l},H_{j,l}-c_{j,l})\right|
   \le C\sum_{j\le N}
           \big(\tau^{p-1}R_j^{1+\delta-p}
                        +\tau R_j^{1+\delta-4/3}\big)
   \le C'\tau^{p-1}.
$$
先固定推进，让 $N\to\infty$，(3)、(5) 及 $B\ge0$ 说明每枚平方均至多 $C\tau^{p-1}$。取 $h=H_{0,0}$ 得 $s=1,o=0$ 的 (1)。

## 平移和改单位

同一构造中以 $(Y-o)/s$ 取代 $Y$，则每笔 Hessian 与梯度平方同乘 $s^{-2}$。当 $s\ge\tau$，半径 $R=s R_j\ge1$ 的各环在[仿射消去 (2)](locality.md)中的 $\mathfrak b^2$ 或向量的 $\mathfrak b$ 均为 $O(R_j^{1+\delta})$。两系列求和只增加 $s$ 的固定逆幂及 $1+|o|$ 的固定幂。余下 $\tau\le R<1$ 用该稿的小片补充，同样只付固定逆幂。比较相邻圈时沿用[二阶系数 (1)](jet.md)的证明，单位窗半径 $R\ge\tau$ 已足够。末圈的 (5) 在固定 $s,o,\tau$ 下仍成立，因充分远处的环相对原点半径可比。先去末圈再作估计，因此 (5) 中的常数不进入 (1)。

若 $s<\tau$，直接由[分离稿 (3)](defect.md)及 $0\le M_0\le2A$ 得
$B(h_{s,o},h_{s,o})\le C\tau^2 s^{-3}\le C\tau^{p-1}s^{-3}$。故取 $m$ 足够大即得所述全过程上盖。没有对积分非零的径向窗预设角谱性质。
