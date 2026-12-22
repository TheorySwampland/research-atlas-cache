# 饱和斜率的逐点等式及立方根强收敛

ising-10 内部 tilt，Lacia。以下为条件候选。采用本端[完整压缩](compression.md)、[源质量下的驻性 (1)–(10)](local.md)、[共同脉冲 (1)–(2)](secant.md)，09 端[极限变分 (1)–(8)](../../20261211-ising-c4-09/diffuse/station.md)、[分胞和真探针 (6)–(8)](../../20261211-ising-c4-09/entropy/trace.md)、[饱和立方根 (1)–(15)](../../20261211-ising-c4-09/entropy/root.md)、[单路径 (2)](../../20261211-ising-c4-09/tail/price.md)及各自的上游。同一时期 09 端[自选编号](../../20261211-ising-c4-09/exchange/select.md)、[逐位置价格 (1)–(2)](../../20261211-ising-c4-09/exchange/slope.md)也给出了摊开后的一阶结论，允许胞内位置乘子。本文要把摊开表接到**固定极限测度**的全部祖先价格。上游及新接合未独立重审。

## 选择的变分问题

$X$ 为题定三维临界格任一实际磁切线的正倍数，$Y=X(k\,\cdot)$，$k=2,3$ 之一。取[完整压缩 (1)](compression.md#两个网格与取价顺序)的价格、源域 $D$ 及分离非负光滑紧支概率探针 $f$。写
$$
 \begin{aligned}
 A(h)&=b_X(h)[f]-\epsilon(Q_X(h)+m_X(h)[f])-\Lambda(h),\\
 H(h)&=-DA(h),\\
 \Lambda(h)&=\lambda_1 Z_\eta(h)+\lambda_2\sum_{l\ge0}\beta_l E_l(h),
                       \qquad\beta_l=(1+l)^{-p},\qquad 0<p<1/8,\\
 P(u)&=(\delta+w_\infty)|u|+\zeta S(u).
 \end{aligned}
$$
$\epsilon,\lambda_1,\lambda_2,\delta,\zeta>0$。慢增权可令 $a_l\le C\log(2+l)$。按[局部化](local.md)的次序取联合选权及有上限极大列 $t_n\downarrow0,\ u_n\,di=\mu_n\rightharpoonup\mu$，$h_n=u_n/t_n$。要求 $\mu\ne0$。原列具该稿用到的全部上盖和 $Y$ 活跃下盖、$S$ 尾和三点尾紧性。另有 $A(h_n)\to A_\mu=\lim_{s\to\infty}A(s\mu)$，见[极限变分 (2)](../../20261211-ising-c4-09/diffuse/station.md#结论)及[平均价格适用说明](../../20261211-ising-c4-09/entropy/root.md#平均胞价的传递)。$S$ 是平移平均的胞质量高次幂和，$\Lambda$ 不含另一份磁化代价。本页不加平方奖励。$\mu$ 上各量均按所引三点能量传递定义，不要求二点能量有限。

按 09 端饱和立方根稿，记
$$
 \begin{aligned}
   Z_s(v;i)&=s v(i)\,b_X(sv\mu;i)^{1/3},
           &Z_s(v)&\rightharpoonup Z\quad\text{于 }L^3(\mu),\\
   R_\infty&=\lim_{s\to\infty}\ell_X(s\mu)/b_X(s\mu),
           &D_\infty&=\lim_{s\to\infty}c_X(s\mu)/b_X(s\mu),\\
   q_P^*&=g_l Q_X(\infty\mu|_P),
           &L_P(i)&=\lim_{s\to\infty}b_X(s\mu|_P;i)/b_X(s\mu;i)
                                      \quad(i\in P).
 \end{aligned}
$$
这里 $\ell_X=-D(b_X(\cdot)[f])$，$c_X=\Gamma_X(\cdot,f)$ 表场下与 $f$ 的协方差密度。$v$ 是有固定正上下界的可测乘子。$P$ 在下标或求和中指平移格的 $l$ 层胞，和原质量费 $P(\mu)$ 区分。用 $p_l$ 如[割线稿](secant.md)，$\beta_l=0$ 于负层。令
$$
 \mathcal L(i)= R_\infty(i)+\epsilon(1+D_\infty(i))
       +\sum_{l\in\mathbb Z}\mathbb E_\tau
                        [p_l(q_P^*) L_P(i)]_{P\ni i} .
$$
当 $Z(i)=0$ 时 $Z^3\mathcal L$ 按非负各项均为零理解。记 $c$ 为共同短距三次比下确界，即饱和立方根稿的 $c_*$。本页结论是
$$
 \boxed{\qquad
  Z^3\mathcal L=c P'_\mu\quad\mu\text{ 几乎处处},\qquad
         Z>0,\quad \mathcal L<\infty\quad\mu\text{ 几乎处处}.
 \qquad}                                                           \tag{1}
$$
因此同时有[极限变分 (8)](../../20261211-ising-c4-09/diffuse/station.md#精确的一阶条件与有号二阶条件)的 $Y$ 侧等式
$$
           P'_\mu=\ell_Y(\mu)+\sum_{j\ge0}v_j R'_j(\mu).
$$
$v_j$ 是分层奖励系数。对任意前述 $v$，
$$
 \boxed{\begin{aligned}
   Z_s(v)&\longrightarrow Z\quad\text{于 }L^3(\mu),\\
   2s^2[A(sv\mu)-A_\mu]&\longrightarrow
                             c\int v^{-2} P'_\mu\,d\mu,\\
   2s^2[Q_X(\infty\mu)-Q_X(sv\mu)]&\longrightarrow
                                    \int v^{-2} Z^3\,d\mu .
 \end{aligned}}                                                     \tag{2}
$$
本页不预设最高幂的导数有逐点极限。尚未据此排除正的变分值。

## 摊开后的下盖

用 $\sigma$ 为 $J$ 层摊开格随机平移，$r=2^{-J}$。给每枚与 $D$ 相交的胞 $C$ 选一份固定的光滑概率密度 $\rho_C$，紧支于 $D$ 及 $B_{A_0r}(o_C)$，上盖 $A_0r^{-3}$。可依 $\sigma,J$，不依 $n,s$。例如取第一枚相交分立方，将胞心各坐标投到其内缩 $2r$ 后的闭立方，再用半径 $r$ 的密度，$A_0$ 足够大固定。$D$ 为有限个分离开立方，充分细层时此选取可测。用 $\mu$ 或 $\mu_n$ 不给胞壁质量的平移，涉及 $\partial D$ 的极限胞也按同一规则选。对于一般输入 $a$，定义
$$
 \begin{aligned}
    x_C(a)&=Q_X(a|_C),\qquad x(a)=\sum_C x_C(a)\rho_C,\\
    \mathcal V_J(a)&=\mathbb E_\sigma\sum_C
               x_C(a)\,H(x(a))[\rho_C]^{1/3}.
 \end{aligned}
$$
按[局部化 (1)–(2)](local.md#目标与价格)的选择，在每段 $N\le J\le 2N$ 取一层满足
$$
       \limsup_n H_J^*(h_n)\le C N^{p-1},\qquad
                                T_J(h_n)\le C(1+J)^p .             \tag{3}
$$
$H_J^*$ 为该稿的几何能量和，衰减指数预先取为全部下文所需者中足够小的一份。预先在所有固定层及付费总量上抽取收敛子列，(3) 由 $X$ 价上盖的区间平均成立。沿这些 $J$，
$$
                \liminf_J\liminf_n\mathcal V_J(h_n)
                          \ge\int(c P'_\mu)^{1/3}\,d\mu .          \tag{4}
$$
事实上除去 $d\sigma\,d\mu_n$ 质量消失的集合，$(x_C(h_n)/\mu_n(C))^3 H(x(h_n))[\rho_C]$ 与 $c P'_{\mu_n}(i)$ 之差按测度消失，$i\in C$。$P'_{\mu_n}$ 一致有上盖，且各固定层的密度按核连续性收敛，余层在 $\mu_n$ 上的积分由 $S$ 的尾紧性控制。用 $|a^{1/3}-b^{1/3}|\le|a-b|^{1/3}$ 于非负数，并丢掉未控制处左边的非负项即得 (4)。也可由 09 端[逐位置 (2)](../../20261211-ising-c4-09/exchange/slope.md)及 Jensen 先在层号平均，再同时选出 (3) 和 (4) 的层。

对每个固定 $J$ 有重要的换序
$$
          \lim_n\mathcal V_J(h_n)=\lim_{s\to\infty}\lim_n
                                               \mathcal V_J(su_n).
                                                                    \tag{5}
$$
由 09 端[固定胞荷 (15)](../../20261211-ising-c4-09/entropy/root.md#原强表上识别固定胞荷)，左侧的所有 $x_C(h_n)$ 在平移平均下趋向 $Q_X(\infty\mu|_C)$。右侧先于固定 $s$ 用传递，后送 $s$ 趋于无穷，由单调性及容量得到同一组荷。固定 $J$ 的胞数有限，所有 $x(a)$ 有共同有界密度，$H(x(a))[\rho_C]$ 对这些系数连续且有共同上盖。确实每层的有界密度读数连续，胞导数的两端级数由 $\sum_{l>J}C_J g_l^2 r_l^6+\sum_{l<0} C_J g_l^2$ 支配。可在平移上取几乎处处收敛子列再用支配收敛。特别是 (5) 不要求 $b_X(h_n)$ 在原强表源点有不带归一的饱和梯度收敛。

## 共同割线只取一侧

以下用 $a=su_n$，固定 $s$ 在先，故 $a\le h_n$ 对充分大 $n$ 成立。在[割线稿 (1)](secant.md)中取 $d=N^{-1/2}$。对应的 $T_J$ 和 $H_J^*$ 均由 (3) 的原表量上盖。按 Hölder 及立方根的次可加性，定义
$$
     \mathcal U_J(a)=
         \mathbb E_\sigma\sum_C x_C(a)
                               H_{\le J}(a)[\rho_C]^{1/3},
$$
就有
$$
   \limsup_{s\to\infty}\limsup_n
       \big(\mathcal V_J(a)-\mathcal U_J(a)\big)
       \le C N^{(4p-1/2)/3}=o(1).                                 \tag{6}
$$
这里的两份梯度分别在 $x(a)$ 与 $a$ 上。正部的收取是在各胞取平均后作的，不要求两图逐站的梯度序。$p<1/8$ 仅在此费用上使用。

## 一胞同时看全部粗价格

固定充分大的 $M$，取 $M r$ 小于固定弱半径，且 $M\gg A_0$。写 $B=B_{Mr}(o_C)$，$W_C=a|_{B^c}$，
$$
   B_C=b(W_C;o_C),\qquad
   L_C^0=\ell(W_C;o_C)/B_C+
                 \epsilon[1+c_X(W_C;o_C)/B_C].
$$
$B_C>0$ 对固定有界密度成立。$L_C^0$ 有依共同数据的固定上下盖，由[点梯度 (6)](../../20261211-ising-c4-09/entropy/trace.md#强场条件)的相对比较及 $\ell\le C_f b$。用 $b=b_X$。对于层 $l\le J$，仅保留 $B\subset P$ 的胞，记
$$
    B_{C,P}=b(W_C|_P;o_C),\qquad
    D_C=L_C^0 B_C+
      \sum_{l\le J}\mathbb E_\tau
                  \sum_{P:\, B\subset P}p_l(q_P(a))B_{C,P}.
$$
有共同上盖
$$
                              D_C\le C.                             \tag{7}
$$
用 $q_P(a)\le q_P(W_C)+g_l Q(a|_B)$。后一项平方在 $r_l\ge 2M r$ 上求和有统一上盖，由 $Q(a|_B)\le C/g(Mr)$ 和滑动幂。前一项按同一套嵌套平移格在 $o_C$ 处求和，09 端[单路径 (2)](../../20261211-ising-c4-09/tail/price.md#单条路径的平方和)给
$\sum_l q_P(W_C)^2 b(W_C|_P;o_C)\le C$。该稿第二式虽写为梯度平方，其证明用 $b\le\exp(-c\sum_{a\ge l}q_{P_a}^2)$，指数望远镜将 $2c$ 换为 $c$ 即得这里的梯度一次版本。负层也可以直接用固定支撑容量。再取平移平均得 (7)。

记 $H_{[-J,J]}$ 为只在 $\Lambda$ 部分留下 $-J\le l\le J$。先把 $H_{\le J}$ 的 $l<-J$ 删去，在每胞的测试上损失至多 $C\sum_{l<-J}g_l^2$，乘 $T_J$ 并取相应立方根后消失。以下 $D_C$ 中同样先截到 $[-J,J]$。对于固定 $M$，有
$$
       H_{[-J,J]}(a)[\rho_C]
           \le(1+C M^{-\gamma_0}+o_{M,J}(1))D_C+\mathcal R_C ,
        \qquad
       \mathbb E_\sigma\sum_C x_C(a)\mathcal R_C\le C_M H_J^*(a).
                                                                    \tag{8}
$$
$o_{M,J}(1)$ 按先取 $\limsup_n$，再送 $J\to\infty$，对固定大 $s$ 一致。核对如下。

* 在 $H^0$ 中的 $b,c_X$ 上撤下 $a|_B$，由 GHS 可作上盖。对 $\ell$，按[割线证明](secant.md#探针和磁荷)的删根式，作用点在 $\rho_C$ 支撑上时，
$$
              \ell(a;i)\le\ell(W_C;i)+C_f Q(a|_B)b(W_C;i).
$$
因两图磁化差的增加至多为原图探针磁化的增加，由分离上盖为 $C_f Q(a|_B)$。容量使此量一致趋零。按[空球位置 (4)](../../20261211-ising-c4-09/entropy/trace.md#固定空球内的读数)换到胞心，误差至多 $C M^{-\gamma_0} B_C$。
* 对 $B\subset P$ 的祖先项，在 $b(a|_P)$ 也撤下 $a|_B$，再按空球位置换到胞心，误差相对于 $B_{C,P}$ 为 $O(M^{-\gamma_0})$。
* 其余胞只在相交 $\rho_C$ 支撑时计费。发生概率至多 $C\min(1,M2^{l-J})$，用独立 $\tau$ 平移。$l\ge0$ 时 $p_l(q_P(a))\le C A_l(C)^2$，$A_l$ 是[祖先稿 (5)](ancestor.md#一枚胞的一份账)所用固定倍球量，以 $a$ 为原场。每层只碰有界枚。故按该稿 (7) 带几何权求和，费用至多 $C_M H_J^*(a)$。负层用 $C g_l^2$ 和切开概率，得 $C M 2^{-J} T_J(a)$，缩小 $\gamma$ 后同样可付。这些项给 $\mathcal R_C$。按 (3) 和 Hölder，所需的 $\mathbb E_\sigma\sum_C x_C(a)\mathcal R_C^{1/3}\le C_M N^{(3p-1)/3}$。

## 同一内胞的因子

定义
$$
      V_C(a)=\int_C b(a|_C;i)^{1/3}\,da(i),\qquad
      w_C(i)=(r/\operatorname{dist}(i,C^c))^{1/8}.
$$
对 $i\in C$，对每一枚 $B\subset P$ 的保留祖先，[分胞 (7)](../../20261211-ising-c4-09/entropy/trace.md#分胞公式)给
$$
 \begin{aligned}
      b(a|_C;i) B_{C,P}
          &\le [1+C M^{-\gamma_0}+\omega_M(J)w_C(i)]\, b(a|_P;i),\\
      b(a|_C;i) L_C^0 B_C
          &\le [1+C M^{-\gamma_0}+\omega_M(J)w_C(i)]\, H^0(a;i).
 \end{aligned}                                                     \tag{9}
$$
首行将该稿用于子表 $a|_P$，这份表的 $T_l$ 及弱球上盖均由整表支付，内胞仍为同一份 $a|_C$。次行对整表使用两行分胞式，因 $H^0/b\ge\epsilon$，斜率比的加性误差可改为相对误差。缩小正指数并重新选 $\omega_M(J)\to0$ 即可。没有对所有层的误差分别付常数。逐项乘各自非负权并相加，得到
$$
        V_C(a) D_C^{1/3}
        \le\int_C [1+C M^{-\gamma_0}+\omega_M(J)w_C(i)]
                                      H_{[-J,J]}(a;i)^{1/3}\,da(i).
                                                                    \tag{10}
$$
这是同一个内梯度同时适用于全部祖先的用处。

现在用[饱和立方根稿 (4)–(8)](../../20261211-ising-c4-09/entropy/root.md#切口与同一层的全部胞)处理 $Q_C$ 与 $V_C$。它给
$$
      |x_C(a)-V_C(a)|\le\delta_J[x_C(a)+W_C'(a)],\quad
       \limsup_n\mathbb E_\sigma\sum_C W_C'(a)\le C,\quad
                          \delta_J\to0 .
$$
这里 $W_C'$ 是该稿的胞内最大局部梯度费用，与外场 $W_C$ 不同。将 $x_C$ 吸收到左侧再乘 $D_C^{1/3}$，由 (7) 可只付 $C\delta_J W_C'$。这是避免要求 $\delta_J T_J\to0$ 的一步。

此外
$$
            \limsup_n\int H(a;i)^{1/3}\,da(i)\le C
                                                   \quad(s\gg1).
$$
确实 $s^2\int H(a;i)\,da(i)$ 在 $\limsup_n$ 下有共同上盖。对 $Q,m_X[f]$ 用沿正向凹性和 $a/2$ 到 $a$ 的增量，对 $\ell$ 用 $\ell\le C_f b$，对胞价格用 $p_l(q/2)\ge c p_l(q)$ 和局部荷的凹性。总和由 $C s^2[A(a/2)-A(a)]$ 支付，沿[极限变分 (4)](../../20261211-ising-c4-09/diffuse/station.md#结论)有统一上盖。Hölder 即给断言。因 $H_{[-J,J]}\le H$，$w_C(i)$ 在 $\sigma$ 下对每个位置有共同的可积平均，故在 (10) 对全部胞及平移求和，$w_C$ 误差为 $o_{M,J}(1)$。

合并 (8)–(10) 及上述误差，固定 $M$ 后关闭各个几何尾，得到
$$
 \limsup_J\limsup_{s\to\infty}\limsup_n
 \left[\mathcal U_J(su_n)-
    \int H_{[-J,J]}(su_n;i)^{1/3}\,s\,d\mu_n(i)\right]
                                  \le C M^{-\gamma_0}.             \tag{11}
$$
最后让 $M\to\infty$。这里无需对趋零的 $B_C$ 或 $Z$ 预设下盖。

## 两次极限与取等

固定有限层集 $I=[-J,J]\cap\mathbb Z$。先固定 $s$ 送 $n$，有
$$
     \int H_I(su_n;i)^{1/3}s\,d\mu_n(i)
              \longrightarrow \int H_I(s\mu;i)^{1/3}s\,d\mu(i).
                                                                    \tag{12}
$$
对 $H^0$ 用[点梯度 (2)–(3)](../../20261211-ising-c4-09/entropy/trace.md#有限剂量的代表)。胞项可对任意 $\nu_n\le\mu_n,\ \nu_n\Rightarrow\nu$ 先看 $D\Lambda_I(su_n)[\nu_n]$。对几乎每个平移，胞壁零极限质量，限制后的输入和方向同时满足该稿 (2)。固定层数及每项有界允许积分。由此 $H_I$ 也有该稿 (3) 的正部测试结论，进而可取立方根，证明 (12)。

再固定 $J$ 送 $s\to\infty$。由饱和立方根稿 (13) 及其后对每层平均的 $L^\infty(\mu)$ 收敛，$H_I(s\mu)/b_X(s\mu)$ 在 $L^\infty(\mu)$ 趋向 $\mathcal L_I$，即 $\mathcal L$ 中仅留 $I$ 内的收费层。$Z_s(1)\rightharpoonup Z$，所以 (12) 右边趋向 $\int Z\mathcal L_I^{1/3}d\mu$。合并 (4)–(6) 与 (11) 得
$$
   \int (c P'_\mu)^{1/3}\,d\mu
         \le\lim_J\int Z\mathcal L_I^{1/3}\,d\mu
         =\int Z\mathcal L^{1/3}\,d\mu
         \le\int (c P'_\mu)^{1/3}\,d\mu .
$$
中间用单调收敛，末项是[饱和立方根 (14)](../../20261211-ising-c4-09/entropy/root.md#保留全部平均胞价)的逐点上盖。各项非负，故必须几乎处处取等。特别 $P'_\mu\ge\delta>0$，而 $Z=0$ 处单调极限按零计。这既证明 (1)，也给出两个严格性断言。

## 强收敛

对固定正上下有界 $v$，在[饱和立方根 (12)–(14)](../../20261211-ising-c4-09/entropy/root.md#同探针的常数)的下盖中保留任意有限层再令其穷竭，得到
$$
       \liminf_{s\to\infty}2s^2[A(sv\mu)-A_\mu]
                           \ge \int v^{-2} Z^3 \mathcal L\,d\mu .
$$
结合 (1) 和[极限变分 (4)](../../20261211-ising-c4-09/diffuse/station.md#结论)，即得 (2) 第二行。把 $A$ 的 $\epsilon Q_X$ 贡献单独留出，对其余各项使用同一非负下盖，所用权仅是把 $\mathcal L$ 中 $\epsilon$ 这一常数项去掉。$\epsilon>0$，故该部分亦须取等，得到 (2) 第三行。

令 $F(s)=Q_X(sv\mu)$，$B=\int v^{-2} Z^3\,d\mu$。$F'(s)=\int v b_X(sv\mu)\,d\mu$ 非增。用 $\lambda>1$，将 $F'(s)$ 夹在区间 $[s,\lambda s]$ 与 $[s/\lambda,s]$ 的平均增量斜率之间。乘 $s^3$，两端极限分别为
$$
          \frac B2\frac{1-\lambda^{-2}}{\lambda-1},
          \qquad \frac B2\frac{\lambda^2-1}{1-\lambda^{-1}} .
$$
令 $\lambda\downarrow1$，得 $\int v^{-2} Z_s(v)^3\,d\mu\to B$。$L^3(v^{-2}d\mu)$ 的弱收敛与范数收敛给强收敛，且两份测度权双向有界，得 (2) 首行。因而 $s^3 b_X(sv\mu)\to v^{-3} Z^3$ 在 $L^1(\mu)$ 成立。结合[同探针极限 (8)](../../20261211-ising-c4-09/entropy/trace.md#同一探针的饱和斜率)，$\ell_X,c_X$ 的同剂量归一亦有对应 $L^1$ 极限。此处不声称一切乘子方向的四阶差商有下盖。
