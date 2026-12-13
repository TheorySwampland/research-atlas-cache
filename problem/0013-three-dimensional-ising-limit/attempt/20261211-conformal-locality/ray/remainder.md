# 用三张倾面扣掉两个已知平台

Lacia。采用[三平面 (1)–(3)](plane.md)、[局部推进 (1)–(3)](boost.md)的候选输入。在固定 $S$ 内，只用与原 $x$ 轴平行的三个推进，故下文过渡代价不随横支撑长度增长。记 $\mathcal L=\{0,\ell,-\ell\}$，$\ell=\epsilon/10$，$J_L=U_{-\log L}$，$V_s=e^{is\overline K}$，$K$ 由 $w,g$ 决定。$D$ 和 $P$ 取时间和第一空间平移生成元。

## 两个已知区

取 $p_0,p_1\in C_c^\infty(\mathbb R)$，$0\le p_0+p_1\le1$，各项非负，在 $\operatorname{supp}p_i$ 的 $2w$ 邻域 $g=i$。记
$$
 \begin{aligned}
     d_s &= (H_{p_0}+e^{-s}H_{p_1})/\sqrt2 ,&
     d_s' &= -e^{-s}H_{p_1}/\sqrt2 ,\\
     r(z)&=\langle z,H_{1-p_0-p_1}z\rangle,&
     z_{s,L}&=V_s J_L z,\qquad 0\le s\le S .
 \end{aligned}
$$
先对 $z\in\mathcal D_\infty$ 陈述。对 $A=D,P$ 有
$$
 \boxed{\quad
   \limsup_{L\to\infty}\sup_{0\le s\le S}
    \left\|L^{-1}J_L^*V_s^* A V_s J_L z-d_s z\right\|
                             \le C_{S,z}\, r(z)^\nu ,
     \qquad\text{可取 }\nu=1/3 .
       \quad}                                                       \tag{1}
$$
右侧常数独立于 $w,g,p_i$。对给定 $z$，$r(z)$ 总有固定上盖。换单位时不改变实际切线，只改变推进速度。

取实光滑 $0\le\theta\le1$，在 $|t|+|x|\le c w/2$ 时为一，支在 $|t|+|x|< c w$，$c=e^{-S}/100$。写 $\beta_0=\theta p_0,\ \beta_1=\theta p_1,\ \beta_*=\beta_0+\beta_1$。对任意实光滑紧支 $F$，有
$$
 \begin{aligned}
     \lim_{L\to\infty} L^{-1}J_L^* V_s^*
                  \mathcal T_\lambda(F\beta_m)V_s J_L z
       &=\frac{e^{2\lambda-ms}}{\sqrt2}H_{[F\beta_m]}z ,
                              \qquad m\in\{0,1\}.                    \tag{2}
 \end{aligned}
$$
收敛是普通强收敛。确实在平台零直接用三平面稿 (2)。在平台一可先把 $V_s$ 换成 $U_s$，再将 $U_s$ 穿过 $J_L$，共轭极限 $H_h$ 乘 $e^{-s}$。这一步只比较局域算子，未使未知态 $z_{s,L}$ 回到某一固定能带。

## 余量为正

取非负光滑概率密度 $\zeta_w$，支在 $|t_\lambda|<3\epsilon w$，在 $|t_\lambda|\le 2\epsilon w$ 有下界 $c_S/w$。记
$$
      B_\lambda=D_\lambda-
                \mathcal T_\lambda(\zeta_w(t_\lambda)\beta_*),
     \qquad R_{\lambda,L}(s)=L^{-1}
                    \langle z_{s,L}, B_\lambda z_{s,L}\rangle .
$$
沿 $x=-t$ 有 $t_\lambda=e^\lambda t$。因此在该直线上 $\zeta_w(t_\lambda)$ 非零时 $\theta=1$，且 $[\zeta_w(t_\lambda)\beta_i]=e^{-\lambda}p_i$。按 (2) 和三平面 (1)，
$$
 \begin{aligned}
   R_{\lambda,L}(s)
       &=L^{-1}\langle z_{s,L},D_\lambda z_{s,L}\rangle
                    -e^\lambda\langle z,d_s z\rangle+o(1),
   & B_\lambda&\ge -o(1) E_L .                                      \tag{3}
 \end{aligned}
$$
式 (3) 的标量误差可对 $s\in[0,S]$ 一致取小。因为平台的共轭已是普通推进，$U_s z$ 在各固定能量图中跑紧集，三平面稿 (2) 的算子有共同图上盖。本页所有 $o(1)$ 先固定 $S,w,g,p_i,\theta$，再送 $L$ 到无穷。

对局部推进稿 (2) 的 $C_A=i[A,K]$，用 $T(n_\lambda,n_\lambda)$ 的三个分量展开，分别把测试乘 $\beta_*$ 和 $1-\beta_*$，记作 $C_A^{\rm in},C_A^{\rm rem}$。在 $x=-t$ 上 $T_{00}$ 与 $T_{0x}$ 同号同值地读出归一极限。两行测试在这根线上的系数之和均为 $-h_w(t)g(y)$，没有 $x\chi_w'$ 的贡献。故
$$
     L^{-1}J_L^* V_s^* C_A^{\rm in} V_s J_L z\longrightarrow d_s' z .
                                                                    \tag{4}
$$
而剩余项满足型序
$$
      \boxed{\qquad
       \pm C_A^{\rm rem}\ \le\
               C_S\sum_{\lambda\in\mathcal L} B_\lambda+o(1) E_L .
                    \qquad}                                        \tag{5}
$$
理由是每个方向上乘 $1-\beta_*$ 前的实窗在绝对值上至多为 $C_S\zeta_w(t_\lambda)$。把乘后的窗按两种符号分别除以 $C_S$，加上 $\zeta_w(t_\lambda)\beta_*$ 后至多 $\zeta_w(t_\lambda)$。用三平面 (1) 的上界。即使和窗有负值，梯度正型的上界仍成立，势按同一绝对值估计处理。这里用全平面总量扣掉已知平台，没有让有界梯度标记与时间演化对易。

## 能量传递

记
$$
          F_L(s)=L^{-1}\langle z_{s,L},D z_{s,L}\rangle
                          -\langle z,d_s z\rangle .
$$
三份 $D_\lambda$ 相加恰为 $(1+2\cosh\ell)D$，所以三份 $R_{\lambda,L}(s)$ 之和是 $(1+2\cosh\ell)F_L(s)+o(1)$。$F_L(0)=r(z)/\sqrt2+O_z(L^{-2})$。对时间方向微分，(4)–(5) 及图界给
$$
                 |F_L'(s)|\le C_S F_L(s)+o(1) .
$$
用 Gronwall 及 (3)，得 $-o(1)\le F_L(s)\le C_S r(z)+o(1)$。无需另控一条横向宽片上的应力分量。

对 (5) 极化。若 $-G\le C\le G$，则 $|\langle u,Cv\rangle|^2\le G[u]G[v]$。取 $G$ 为 (5) 的右侧并适当增大 $o(1)$，有 $G\le C'_S E_L$。于是
$$
       L^{-1/2}\|E_L^{-1/2} C_A^{\rm rem} z_{s,L}\|
                 \le C_S\sqrt{r(z)}+o(1).
$$
三平面 (2) 首行的 $m=1$ 和局部推进 (1) 的 $m=2$ 又给 $L^{-2}\|E_L C_A^{\rm rem}z_{s,L}\|\le C_{S,z}+o(1)$。按权 $E_L/L$ 的 $-1/2$ 与 $1$ 插值，得
$$
         L^{-1}\| C_A^{\rm rem} z_{s,L}\|
                        \le C_{S,z} r(z)^{1/3}+o(1).
$$
在 $s$ 上积分，已知项用 (4)。初值对 $A=D,P$ 分别为 $(b\pm L^{-2}a)z/\sqrt2$，与 $d_0z$ 的误差上界为 $C_z r(z)^{1/3}+o(1)$。由 $0\le H_{1-p_0-p_1}\le b$ 及与 $b$ 强交换，用
$$
     \|H_{1-p_0-p_1}z\|^2\le r(z)^{2/3}
                                  \langle z,b^4z\rangle^{1/3}
$$
即可。以上给 (1)。

## 只保留一个横区间

对有界开区间 $I$，令 $w\downarrow0$，$g=0$ 于 $I$，在距 $I$ 至少 $4w$ 且 $|y|\le w^{-1}$ 的外部取一，$|y|\ge 2w^{-1}$ 截至零，均可光滑选择。取 $p_i$ 满足平台条件，$p_0\to\mathbf1_I,\ p_1\to\mathbf1_{I^c}$ 于非端点。固定横点的光荷为零，因 $Y$ 是实线位置且 $\mu$ 只在内部空间作用。写 $H_I=H_{\mathbf1_I}$。则对 $z\in\mathcal D_\infty$ 和任意 $q>0$，
$$
 \boxed{\quad
    \lim_{w\downarrow0}\limsup_{L\to\infty}
       \left| L^{-q}\|D^{q/2}V_S J_L z\|^2
        -\left\| \left(\frac{H_I+e^{-S}(b-H_I)}{\sqrt2}\right)^{q/2}
                                                            z\right\|^2
                   \right|=0 .
           \quad}                                                   \tag{6}
$$
确实 $r(z)\to0$，$d_S z$ 强趋所示算子作用。共同正极限的算子核可取 $\mathcal D_\infty$，因为它与 $b$ 可比，普通能量截断可在 $b$ 图逼近。由 (1) 在核上收敛，以预解恒等式及收缩得两次上极限下强预解收敛。即先在 $(1+(H_I+e^{-S}(b-H_I))/\sqrt2)\mathcal D_\infty$ 的像上使用 (1)，再按稠密性延拓。紧谱窗足以读任意固定幂，因为局部推进稿 (1) 给高阶矩统一上盖。这里 $S$ 必须最后再增大。
