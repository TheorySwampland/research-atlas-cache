# 用强表的有限祖先荷为弱表选权

ising-01 · Lacia。新候选。采用 09 端[双源 (1)–(3)][pair]、[薄集 (1)–(10)][thin]、[极限变分 (6)][station]、[点梯度 (1)–(2)][point]、[紧化选权][compact]及本端[路径预算 (1)–(2)](adaptive.md)、[冻结权 (2)–(4)](saddle.md)的候选输入。这里给一个可实施的混合奖励。允许选权对强表没有单调性，也不对选权函数求导。它会迫使强表的一份可加分枝测度与极限控制互相奇异。结论还没有排除这种奇异。

## 目标与权

题定实际切线取 $X$ 及 $Y=X(k\,\cdot)$，$k=2,3$，用[薄集稿][thin]的源域 $D$、共同分离概率探针 $f$、$r_j=2^{-j}$、$g_j=\sqrt{K_Y(r_j)}$、宽 $4r_j$ 的共同平移嵌套网格和基准奖励 $W^0$。两表二点双向可比，统一用 $g_j$。$R_i$ 为 $Y$ 第 $i$ 层分胞荷之和平移平均。设
$$
 \begin{aligned}
    A(x)&=b_X(x)[f]-\epsilon(Q_X(x)+m_X(x)[f]),\\
    F(x,y)&=A(x)-b_Y(y)[f]+\sum_i v_i R_i(y)-\delta |y|
                 +\theta\{W^0(y)+W(x,y)\},\\
    W(x,y)&=E_\tau\sum_{j,C} w_C^\tau(x)\,g_j Q_Y(y_C)^2,\qquad
       M_t=\sup_y F(y/t,y).                                       \tag{1}
 \end{aligned}
$$
$y$ 取 $D$ 内非负紧支有界密度，含零窗。$\epsilon,\delta>0$ 固定，$\sum_i v_i\le\delta/8$，$v_i\ge0$。取 $\theta>0$ 足够小，使 $\theta(W^0+W)$ 对 $y$ 的质量 Lipschitz 常数至多 $\delta/8$，只固定 $x$，用[路径预算 (1)](adaptive.md)。

一般容许 $w_C^\tau(x)$ 在每套网格上是本胞和有限多祖先的荷 $x_P=Q_X(x|_P)$ 的连续函数，依赖平移时要求可测。逐路径非负且平方和至多一。下文将用
$$
          z_C=g_j x_C,\qquad
          S_C=\sum_{P\supseteq C}z_P^2,\qquad
          w_C^\tau(x)=\frac{z_C}{1+S_C},                           \tag{2}
$$
自根至本胞含两端。逐路径平方和由 $\int_0^\infty(1+s)^{-2}\,ds$ 控制。只对单个 $t>0$ 的试验同时代入 $x=y/t$。**不沿此约束对 $W$ 求导**。

## 保留强表的试验

$c=c_*$ 取[双源稿][pair]的共同短距三次比下确界。对非负有界紧支体窗 $x,y$，若 $0\le y\le d x$，$d<1/\sqrt c$，有
$$
 \boxed{\quad
     \liminf_{t\downarrow0} M_t
        \ \ge\ F(x,y)-\delta\int y\left(
                     (1-c(y/x)^2)^{-1/2}-1\right).
       \quad}                                                      \tag{3}
$$
$0/0$ 取零。先取 $y/x$ 在共同支撑上有正下盖。按[双源稿 (1)][pair]反复微替换，所需实际收费趋于 $\int y/\sqrt{1-c(y/x)^2}$。对任意固定深度，$W$ 只用整套有限胞的真实磁荷。每个固定胞按[薄集稿的固定分片传递][thin]先丢跨界脉冲，再保留在 $X,Y$ 两表的有效源。按共同质量上盖，对一套可数有理端点的网格作对角，固定输入下用有限剂量的质量界及弱收敛夹出几乎每个固定平移的结果。这里先固定一次微替换的剂量比，再送其尺度，按原稿的有限次序反复。有限层按选权连续性与平移平均传递，余尾非负，只要下极限。$W^0$ 与 $\sum v_iR_i$ 同理。固定的 $x,y$ 若允许 $y=0<x$，则先将 $y$ 提至 $y\vee a x$，用固定 $x$ 的质量 Lipschitz、收费支配收敛令 $a\downarrow0$。因此 (3) 亦允许保留强表中弱剂量为零的部分。

$A(x)\le1$，$1-b_Y(y)[f]\le C|y|$，正值附近的 $|y|$ 有共同上界。将 (3) 用于 $x=y/t$，得到对小 $t$ 有 $M_t\le\liminf_{s\downarrow0}M_s+C_1 t^2$，常数统一于 $v$。因此
$$
     M_0=\lim_{t\downarrow0}M_t\quad\text{存在},\qquad
                         M_t-M_0\le C_1 t^2 .
$$
此处不需要 $M_t\ge M_0$。若硬钉序失败，按[硬端变分][var]选 $\epsilon,\delta,D,f$ 使不含奖励的目标有正下盖，便有 $M_0>0$。

## 选列时只删弱表

最大化 $F(y/t,y)-(C_1+1)t^2$，$0<t\le t_0$。其上确界为 $M_0$，所有联合近极大列均有 $t\to0$。按[紧化选权 (1)–(3)][compact]用 $R_0,R_i-R_{i-1}$ 和极限价格 $\delta/8$ 选 $v$，则每列联合近极大 $(t_n,y_n)$ 均满足
$$
            \lim_{i\to\infty}\limsup_n (|y_n|-R_i(y_n))=0 .
$$
设 $M_0>0$，取一列这样的有界体密度，令 $h_n=y_n/t_n$。**固定 $h_n$**，在 $0\le y\le y_n$ 上取 $F(h_n,y)$ 的精确极大点 $\widehat y_n$。每个 $n$ 单独有共同密度上盖，弱星紧性、二点可积与 (1) 的固定前缀和[路径预算尾界](adaptive.md)保证存在。由 (3)，
$$
  F(h_n,y_n)\le F(h_n,\widehat y_n)
         \le M_0+C t_n^2,\qquad b_Y(\widehat y_n)\ge\zeta>0
                  \quad\widehat y_n\text{ 几乎处处}.               \tag{4}
$$
确实 $\widehat y_n\le t_n h_n$，(3) 的额外费至多 $C t_n^2$。向下删任意子源，两笔奖励的质量增量至多 $\delta/4$ 倍所删质量，故 $\ell_Y(\widehat y_n)\ge 3\delta/4$。由[局部接触 (1)][contact]得到 $b$ 下盖。$\widehat y_n$ 质量有正下盖，因为 $F(h_n,y)\le C|y|$。原列的 $|y|-R_i(y)$ 对正方向非减，故删后的表继承尾紧，再按[紧化稿 (4)][compact]有
$$
          \lim_{i\to\infty}\limsup_n
                \sum_{j\ge i} g_j^2\int \widehat y_n(B_{r_j})^2
                                               \,d\widehat y_n=0.
$$
允许把密度当成测度。取 $\widehat y_n\Rightarrow\mu$，有 $0<|\mu|<\infty$，$\mu$ 三点能量有限，$b_Y(\mu)\ge\zeta$ 在 $\mu$ 几乎处处。这里**没有**主张 $\widehat y_n/t_n$ 与 $h_n$ 的强读数相同，后面始终保留 $h_n$。

### 可使删掉的原质量趋零

后文只需要 (4) 中的目标值趋于 $M_0$、活跃下盖及 $\widehat y_n\le y_n$。满足这些条件时，还可取
$$
                 |y_n-\widehat y_n|\longrightarrow0 .
                                                                    \tag{4a}
$$
具体令 $u_n$ 为 $y_n$ 在 $\ell_Y(y_n)<\delta/2$ 的限制。对 $0<d\le1/4$，按[局部接触的一致导数][contact]有
$$
     F(h_n,y_n-d u_n)-F(h_n,y_n)
                \ge (\delta/4)d |u_n|-C d^2 .
$$
首项来自质量费的节省减去探针的一阶损失和两份奖励的质量 Lipschitz 费用，二阶余项只需对 $b_Y[f]$ 使用。用 (3) 上盖左边为 $M_0-F(h_n,y_n)+O(t_n^2)=o(1)$。先取 $n$ 上极限，再送 $d\downarrow0$，得 $|u_n|\to0$。选 $\widehat y_n=y_n-u_n$。由分离探针和两份奖励的质量 Lipschitz 界，目标值仍趋于 $M_0$。在保留部分，$b_Y(y_n)\ge c\delta$ 由 $\ell_Y\le C b_Y$，删后仍有此下盖。这个选法未要求 (4) 左端的第一个不等式，下文采用它时只用上述趋近。由此 $\mu$ 也是原控制 $y_n$ 的弱极限。任意小的所删原质量可能对应不可忽略的强表荷，因此仍不得在 $h_n$ 里同步删去它。

## 平移上的紧性

对每个固定层 $j$ 和编号 $C=C(\tau)$，$Q_X(h_n|_C)$ 在平移上有与 $n$ 无关的分坐标总变差上盖。沿任一轴固定另外两轴，每次把墙移动量限于一枚胞宽。将移动窗口拆为共同截面下在初始窗口中的递减部分和新添的递增部分，两部分在运动中分处原右壁两侧。相邻两个时刻的读数差绝对值，至多是递增部分单独荷的增加加递减部分单独荷的下降。先删再加，或先加再删，GHS 允许去掉其余背景。两项各自望远镜，都由一个固定盒容量控制。分有限段走完平移周期即可。三个坐标的平移增量在一次范数中因此一致趋零，作细矩形格上的分片均值近似即得一次范数预紧。

各固定层只有有限个相关编号。取共同子列使几乎每个平移、每枚固定胞上有
$$
     Q_X(h_n|_C)\longrightarrow X_C,\qquad
        X_C\ge Q_X(\infty\mu_C):=\lim_{s\to\infty} Q_X(s\mu_C).
                                                                    \tag{5}
$$
不等式因 $h_n\ge s\widehat y_n$ 最终成立，再用[固定剂量传递 (6)][station]和网面 $\mu$ 零测。固定平移下 $X_C$ 单调且满足 $\max_{D\text{ 子胞}} X_D\le X_C\le\sum_{D\text{ 子胞}}X_D$。其射线下盖沿典型路径满足
$$
                 X_{C_j(x)}/\mu(C_j(x))\to\infty .
                                                                    \tag{6}
$$
事实上对每个正整数 $s$，$Q_X(s\mu_C)/(s\mu(C))\to1$，由[路径预算稿 (7) 后的末段](adaptive.md)对 $s\mu$ 及 $X$ 表使用。再让 $s\to\infty$。

## 冻结后的必要条件

把 $w_C^\tau$ 中的有限祖先荷换成 $X_P$ 得 $w_C^\#(\tau)$，仍有路径平方预算。令
$$
  G_\#(y)=-b_Y(y)[f]+\sum_i v_iR_i(y)-\delta|y|
           +\theta\{W^0(y)+E_\tau W^\tau_{w^\#}(y)\}.
$$
则
$$
                        G_\#(\mu)\ge G_\#(a\mu)
                       \qquad(0\le a\in L^\infty(\mu)).            \tag{7}
$$
先取有界非负连续 $a$。在 (3) 中试 $(h_n,a\widehat y_n)$，额外费是 $O_a(t_n^2)$。与 (4) 比较后 $A(h_n)$ 精确抵消。每枚固定胞的强权按 (5) 传递，弱表三点尾紧由[路径预算 (1)](adaptive.md)证明中的 Cauchy 界控制全部余尾。有界可测乘子由共同支配逼近。得到 (7)。因此 (2) 的权恰可用于[冻结权 (2)–(4)](saddle.md)，不需更新 $X$。这里 (7) 只表示弱表的极大性，并未给出另外一次对权的极小性。

以下取 (2) 的具体公式，用 $z_C=g_j X_C$，$S_C=\sum_{P\supseteq C} z_P^2$。由[冻结权 (3)](saddle.md)、(6)、$Q_Y(\mu_C)/\mu(C)\to1$，在 $\mu\otimes d\tau$ 几乎处处有
$$
   \boxed{\quad
      S_{C_j(x)}\longrightarrow\infty,\qquad
         \liminf_{j\to\infty}
              \frac{X_{C_j(x)}}{(1+S_{C_j(x)})\mu(C_j(x))}<\infty .
         \quad}                                                    \tag{8}
$$
本式已有联合试验的强制效果。只要路径上的某项 $B_C\ge0$ 满足 $B_C\le C_2 e^{-c_2 S_C}$，则对任一固定 $\alpha>0$，
$$
      \liminf_j B_{C_j(x)}^\alpha X_{C_j(x)}/\mu(C_j(x))=0 .
$$
例如对任一固定 $M\ge2$，可以用
$$
 B_C=\limsup_n b_X(h_n|_{B_{M r_j}(o_C)^c};o_C)
$$
其中 $o_C$ 是胞心。确实删除内球后，所有祖先荷分别至多减少 $C_M/g_j$，由 GHS 次可加和球容量。故删除后的祖先归一荷平方和至少为 $S_C/2-O_M(1)$，用 $\sum_{i\le j}g_i^2/g_j^2\le C$。按[路径预算 (2) 前](adaptive.md)的同一环带下盖，在 $o_C$ 读取即可。这里是逐路径的下极限。它与另一套费用下[09 立方根稿 (10)–(11)][root]的平移平均极限不是同一断言。

## 按强表分枝的正测度必须奇异

固定几乎任一平移。每个根胞置 $p_C=1$，在 $X_C>0$ 的胞内，对全部有正荷的子胞 $D$ 置
$$
     p_D=p_C\,X_C/\sum_{D'} X_{D'},\qquad \lambda(C)=p_C X_C .
$$
零荷子树置零。则 $\lambda$ 是抽象胞路径上的正测度，每个非零胞的 $p$ 比沿一步在 $[1/8,1]$。把 $\mu$ 也送入该路径空间。则
$$
                          \boxed{\lambda\perp\mu.}                 \tag{9}
$$
事实上对任意 $\rho>0$，
$$
                  \int\sum_{C\ni x} z_C^2 p_C^\rho\,d\lambda(x)
                               \le C_\rho |\lambda| .             \tag{10}
$$
选固定 $m$ 使 $g_{j+m}\ge2g_j$。$D$ 现遍历 $C$ 内第 $j+m$ 层后代。按[合并损失望远镜 (2)][mag]先在 $h_n$ 用，再按 (5) 传递，
$$
       g_j^2X_C^3\le g_j^2\sum_D X_D^3+
                                      C_m\left(\sum_D X_D-X_C\right).
$$
乘 $p_C^{1+\rho}$，首项中将 $p_C$ 改为 $p_D$ 后由下 $m$ 层相应项的四分之一支付。改动费和第二项均至多
$$
 C_{m,\rho}\sum_D p_C^\rho(p_C-p_D)X_D
               \le C'_{m,\rho}\sum_D (p_C^\rho-p_D^\rho)\lambda(D).
$$
这里用 $g_j^2X_D^2\le C$、$\sum_D p_D X_D=p_C X_C$ 以及 $p_D/p_C\ge8^{-m}$ 对非零后代成立。最后的和按路径望远镜，至多付 $m|\lambda|$ 倍常数。在有限前缀上相加，最末多出的 $m$ 层也由 $z_C^2p_C^\rho\le C$ 和总 $\lambda$ 质量支付，送深度至无穷得到 (10)。

若有非零的绝对连续部分，则在一块正 $\mu$ 质量集上 $\lambda(C_j(x))/\mu(C_j(x))$ 趋于有限严格正数，由分割鞅的测度微分定理。该集上 (10) 的被积级数对 $\rho=1/2$ 亦几乎处处有限，故
$$
              S_{C_j(x)} p_{C_j(x)}^{1/2}\le C(x).
$$
结合 (8) 之首项得 $p_{C_j(x)}(1+S_{C_j(x)})\to0$，与 (8) 的次项矛盾。更一般地，任何可加 $\lambda(C)=p_C X_C$，只要 $p_C$ 在根有界、在所有非零支上有共同的 $0<a\le p_D/p_C\le1$ 且 $p_C>0$，同一证明给 (9)。

## 固定环与调整分枝的环

(8) 对随机平移本身已有明确排除力。设 $E$ 和 $\omega$ 为[固定环](ring.md)或按任意预定平方可和紧权族[调整分枝](reward.md)所得的固定紧集和等分概率。假定极限控制 $\mu$ 对 $\omega$ 的绝对连续部分非零。则对 (1)–(2) 的正极值，必有某个 $d>0$ 满足
$$
       \boxed{\quad \liminf_{n\to\infty}
           Q_X\big(h_n|_{\{\operatorname{dist}(x,E)>d\}}\big)>0 .
               \quad}                                               \tag{11}
$$
特别排除支撑趋近 $E$ 的原强表。这里 $\widehat y_n\le y_n$，而 (11) 仍对原强表 $h_n=y_n/t_n$ 作出要求。若原控制 $y_n$ 的弱极限本身受 $\omega$ 支配，则 (4) 给出的非零弱极限 $\mu$ 自动受 $\omega$ 支配。

反设不然，按 $d=1/m$ 及单调性取共同子列，使每个固定正距外的独立荷趋零。沿用[环稿 (2)](ring.md)的代号，但用 $l$ 表分枝代，$s_l$ 表原来的胞宽 $r_l$，避免同平移格层号 $j$ 混用。记 $v_l=K_X(s_l)/N_l^2$、$T_l=\sum_{i\ge l}v_i$、$d_l=\sqrt{v_l/T_l}$，则 $d_l$ 相邻可比。对任意固定 $l$ 和任一第 $l$ 代环胞，限制到该胞附近且距 $E$ 趋零的强表，其荷上极限至多
$$
                       C/(N_l\sqrt{T_l}).
$$
由[三次容量 (1)][cap]，只需在每份表上取能量至多质量的近最优子测度，取弱极限。支撑在该胞的 $E$ 内，核下半连续，按[环稿 (3) 的下能量界](ring.md)用任意有限个后代再送无穷即可。严谨地可先把 $h_n$ 限到距 $E$ 小于等于 $\delta_n\downarrow0$ 的邻域，令所丢独立荷趋零。固定代数后，充分大 $n$ 时按最近保留胞分片，因各胞正距，分片的支撑极限不会落到别的同代胞。若用到可测密度的容量上盖，可先取有界光滑逼近，沿质量和磁荷极限使用相同的下半连续性。

对一枚宽 $s=4r_j\in[s_{l+1},s_l]$ 的平移格胞 $C$，只碰有界枚第 $l$ 代胞，在其中各碰至多 $C_0(1+n_l s/s_l)$ 枚子胞。把上面的上盖用于这些子胞，取强表极限得
$$
        z_C\le C_1\big[(s_{l+1}/s)^\alpha d_{l+1}
                              +(s/s_l)^{1-\beta} d_l\big].
$$
故在每条路径上按二幂几何求和，
$$
       S_C\le C_2\left(1+\sum_{i=J}^l d_i^2\right)
                       \le C_3(1+\log(T_J/T_{l+1})).
$$
这里 $d_i^2=(T_i-T_{i+1})/T_i$。另一方面沿 $\omega$ 的典型路径，$Q_X(\infty\mu_C)/\mu(C)$ 的下盖可在绝对连续部分直接取得。选 $a>0$ 和 Borel 集 $F$ 使 $\omega(F)>0$ 且 $\mu\ge a\omega|_F$。在 $\omega|_F$ 几乎所有路径上，$\omega(F\cap C)/\omega(C)\to1$，$\mu(C)/\omega(C)$ 趋于有限数。按[环稿 (4)](ring.md)和[调枝稿 (2)–(5)](reward.md)，$\omega|_{F\cap C}$ 的全尺度平方势至多 $C T_l$。细于 $s_l$ 用全环的球界，粗于 $s_l$ 用每枚这样的 $C$ 只碰有界枚第 $l$ 代胞。故把该限制测度乘 $c/\sqrt{T_l}$ 即满足容量的能量约束。由 (5) 得
$$
                      X_C/\mu(C)\ge c(x)/\sqrt{T_l}
$$
在上述路径上最终成立。容量下盖对本处的测度可先共同磨光受支配的两份测度。对磨光后的可行子测度，平方势上盖仍由 Jensen 保留，取小固定倍数后可行；磁荷用[固定剂量传递 (6)][station]。由 $T_l\downarrow0$ 及相邻可比，这与 (8) 的次项矛盾，证得 (11)。

**余缺。** (5) 只给下盖。极限控制为零的胞内仍可有强表荷，即使其原质量是 $O(t_n)$。一般的按荷分枝测度也未证对 $\mu$ 有非零绝对连续部分。故 (9) 和 (11) 目前只是必要条件。尤其 (11) 不排除选定 $\theta$ 后，在某一很小但固定的正距上另有控制质量消失的强表。没有得到 C。

[pair]: ../../20261211-ising-c4-09/packet/pair.md
[thin]: ../../20261211-ising-c4-09/diffuse/thin.md
[station]: ../../20261211-ising-c4-09/diffuse/station.md
[point]: ../../20261211-ising-c4-09/entropy/trace.md
[compact]: ../../20261211-ising-c4-09/audit/compact.md
[contact]: ../../20261211-ising-c4-09/polar/contact.md
[var]: ../../20261211-ising-c4-09/polar/variation.md
[mag]: ../../20261211-ising-c4-09/polar/magnet.md
[root]: ../../20261211-ising-c4-09/entropy/root.md
[cap]: ../../20261211-scale-rigidity/capacity/continuum.md
