# 同一位置保留任意原格分色后的条件跳跃测度

Lacia，ising-max-04（t180）。候选。接 09 [条件计数 (1)–(5)](../../20261211-ising-c4-09/projection/conditional.md)、[倾斜 (1)–(4)](../../20261211-ising-c4-09/projection/tilted.md)（557ec4c8）、[商的替换 (1)–(4)](../../20261211-ising-c4-09/projection/relative.md)（0dd8b4a1）、[新方向 (1)–(6)](../../20261211-ising-c4-09/projection/spread.md)（d00a7dd5）。用[正向补根](refund.md)（95e08c6a）的符号。分色由原格任意决定，可逐行变化，不要求它在极限位置上是某个分割。

## 联合计数

固定有限 $q$，将 $a=t f|_B$ 的格分成 $q$ 色，$a=\sum_i a_i$。两场共用分色。$Y_i$ 为按第 $i$ 色计的原方向位置测度，每枚该色插槽计 $t$。$X$ 仍在全部新方向 $b$ 计。沿子列取同一份 $\Lambda$ 下的联合极限，$\sum_i Y_i=Y$。允许事先同时记录可数个分割及其有限公共细化。以下写单场，$\mu=\nu|_K=\int X\,d\Lambda$。有 Borel 函数 $\theta_i\ge0$ 满足
$$
                 \int Y_i|_K\,d\Lambda=\theta_i\mu,\qquad
          \sum_i\theta_i=1,\qquad \theta_{i,Z}=\theta_{i,W}
                  \quad\mu\text{ 几乎处处}.                        \tag{1}
$$
最后一式由 09 新方向稿 (2) 前，中央法向与 $h$ 的比除公共常数后趋于连续正函数。任一整格色在两场原根处有相同的法向权，故每一色和总量都按同一个位置因子换场。这里用了格宽趋零。

对 $\mu$ 几乎所有 $y$，存在 $d_y\in\mathbb R_+^q$ 和 $\mathbb R_+^q\setminus\{0\}$ 上正测度 $N_y$，可测依赖于 $y$，使
$$
 \boxed{\begin{aligned}
       d_y+\int l\,dN_y(l)&=\theta(y),\\
       \mathcal P_y(p)&=d_y\cdot p+
                           \int(e^{l\cdot p}-1)\,dN_y(l),\\
  \mathbb E_\Lambda[\exp(\textstyle\sum_i Y_i|_K(p_i))
                     \mid X,(Y_i|_{K^c})_{i\le q}]
             &=\exp\!\left[\int_K\mathcal P_y(p(y))\,dX(y)\right].
     \end{aligned}}                                                 \tag{2}
$$
条件期望用 $\Lambda$ 归一化。$p$ 为任意有界实 Borel 向量场，可取 $+\infty$ 作为两边的值。$|l|=\sum_i l_i$，对某个统一 $\delta>0$，
$$
       \int |l|e^{\delta|l|}dN_y(l)\le C,\qquad
       \mathcal P_y(s\mathbf1)=P_y(s)\quad(s<1/k_*(y)).             \tag{3}
$$
因此 $\mathcal P_y$ 在零点附近实解析，任一阶的方向界不读颜色数，方向用最大范数。条件跳跃可以同时带多种颜色，未把各色说成独立。

对 $g_i,z\ge0$ 有界，$g$ 支在 $K$，各色取 09 商的替换 (1) 意义的原格逼近，允在相应色上再去掉未乘权磁量趋零的格，置 $A=\sum_i g_{i,n}a_i$。则同一商 $S(w)=M(w+k)/(M(w)M(k))$ 有
$$
   \boxed{\qquad
       S(v-A-z_n b)
        =S\big(v-[z-\mathcal P(-g)]_n b\big)+o(1).
           \qquad}                                                 \tag{4}
$$
方括号的下标为非负原格逼近。右端在新方向上无须保留颜色。

## 先做非正参数

沿用倾斜稿的 $P,Q$，为免与正向补根的 $P_y$ 混淆，记作 $M_i(g,z),Q(g,z)$，分别是
$\exp(-\sum_iY_i(g_i)-X(z))$ 下各色的 $Y_i$、$X$ 一阶强度。它们的商满足
$$
   \frac{d(M_i(g,z)|_K)}{dQ(g,z)}(y)=r_i(y,g(y)),\qquad
               r_i(y,0)=\theta_i(y).                               \tag{5}
$$
在每个固定有界非负参数盒上 $r_i$ 在第二变量 Lipschitz，且介于 $c\theta_i,C\theta_i$ 之间。这里 $g$ 可在 $K^c$ 上另任取有界非负值。

逐项说明对 09 倾斜稿的改动。联合指数矩仍由 $X(1)+Y(1)$ 控制，逐点势仍只用 $a+b$。该稿 (2) 的原方向分子改乘原格色指标，(3) 的两面上盖和差商上盖不变。若全部权在开集里不变，远处改动时各分子、分母仍只乘**同一个**渐近连续正函数。新标的近处改动在非原子部分按新方向细层势尾和小质量处置，不读原标的分色。在固定原子处取该稿 (4)，把第一重积分用 $a_i$ 代替 $a$，绝对误差只减；原子处 $\theta_i>0$ 时归一的分母仍有下盖，等于零时分子恒为零极限。故在该原子上任意改变 $z$ 也不改比值。对有理常向量先统一取例外集，以同一 Lipschitz 估计延拓，再按小球改成常向量、在 $L^1$ 逼近，得 (5)。

定义
$$
            \phi_y(g)=\int_0^1\sum_i g_i r_i(y,tg)\,dt
                              \quad(g\in\mathbb R_+^q).
$$
原方向沿 $t g$ 走，新方向沿 $z+\phi(g)-\phi(t g)$ 走。用 (5) 求负指数积分沿路导数，恰为零。允许带任意 $\exp(-\sum_iY_i|_{K^c}(h_i))$，故 (2) 末行在 $p\le0$ 成立，先以 $-\phi_y(-p)$ 作 $\mathcal P_y(p)$。沿同一条路在原格对 $S$ 操作，09 商的替换 (3) 两个弱极限中第一个换成 $\sum_i g_i M_i$，第二个乘子是 $\sum_i g_i r_i(y,tg)$，两份仍相同。该稿 $-D_x S/h_x$ 的等度连续性、参数有限网逼近和沿路积分完全保留，给 (4)。以上只用有限多色的公共原格逼近。

## 逐位置构造跳跃测度

为同时保证所有颜色的相容性，直接取正测度极限。对非原子部分典型 $y$，取缩小到它的连续性盒 $E$ 与 $K$ 交，避开保留原子，$\mu(E)>0$。按条件计数 (4)，$\int X(E)^2d\Lambda=o(\mu(E))$。设 $L_E=(Y_i(E))_{i\le q}$，对每个非负有理向量 $g$，
$$
     \frac{\int(1-e^{-g\cdot L_E})d\Lambda}{\mu(E)}
       =\frac{\int_E\phi_z(g)\,d\mu(z)}{\mu(E)}+o(1)
       \longrightarrow\phi_y(g).                                   \tag{6}
$$
用 (2) 已证的负参数式、二阶误差和测度微分。若 $y$ 为保留原子，$X(\{y\})$ 在正端有正指数密度，见条件计数 (3) 后。取 $X(\{y\})=x\downarrow0$ 的条件概率下 $L_{\{y\}}$ 的分布除以 $x$。可在给出全体有理 $g$ 公式的满测集上取 $x$。同样有 (6)，因 $(1-e^{-x\phi_y(g)})/x\to\phi_y(g)$。

两种情形所得的向量分布除以分母后记 $\Pi$。取坐标 $r=|l|,\ \omega=l/r$，用有限测度 $r\,d\Pi$ 于 $[0,\infty]\times\{\omega\ge0:\sum\omega_i=1\}$ 取弱极限。总质量有界，非原子处按一次强度恰为一，原子处由条件一阶矩亦为一。以 $(1-e^{-r g\cdot\omega})/r$ 测试，在零点取 $g\cdot\omega$，无穷处取零。零点上的向量平均给 $d_y$，正有限部分除 $r$ 推前给 $N_y$。由 (6) 得
$$
              \phi_y(g)=d_y\cdot g+\int(1-e^{-g\cdot l})dN_y(l).
$$
在 $\mathbf1$ 方向，$\phi_y(s\mathbf1)=\Phi_y(s)$，由 (5) 求和及未分色公式。各坐标在零处的右导又为 $\theta_i$。故没有一次质量逸至无穷，且 (2) 首行成立。表示唯一，因为各方向偏导识别 $d_{y,i}\delta_0+l_i N_y$ 的 Laplace 变换。这些有限测度随 $y$ 可测，例如由有理 Laplace 值作可数稠密测试，在紧化空间逐个确定积分。径向投影满足
$$
  |d_y|=\xi_y\{0\},\qquad
       (|l|)_\# N_y(dr)
              =\mathbf1_{r>0}\int_{\lambda>0}
                         e^{-r/\lambda}\lambda^{-2}d\xi_y(\lambda)\,dr .
                                                                      \tag{7}
$$
由标量分式及唯一性，得 (3)。

给定 $X$，在 $K$ 上用漂移 $d_y\,dX(y)$，加一份强度 $dX(y)\,dN_y(l)$ 的 Poisson 随机测度，每个跳跃在 $y$ 赋向量质量 $l$。总量几乎必然有限，由一次矩。其所有负指数与已证条件式相同，故按随机有限测度的 Laplace 唯一性给出同一条件分布。对 $p$ 有号时，负部分指数可积，正跳跃的指数期望可无限，分开正负标量跳跃并截断，给 (2) 末行的全部陈述。本构造还表明合并颜色时 $N_y$ 按相应的坐标求和推前，漂移同理。
