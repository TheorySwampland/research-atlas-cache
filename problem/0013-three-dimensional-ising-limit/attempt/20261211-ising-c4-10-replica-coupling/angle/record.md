# 重排标记下两段记录的附加漂移

采用[重排 (1)–(8)](order.md)的有限表和标签概率 $Q_s$。本页先固定 $k$。用[相对三阶稿](relative.md)与[下尾 (7)](../clock/tail.md)的候选前件。取 $1/R\le h$，$L_d=\max(L_{X,d},L_{Y,d})$，$\lambda_d=d^3 L_d^2$，按[局部单位](unit.md)。假设
$$
     1\le T\le c R^3/u_R^2,\qquad
     T\lambda_h\le\epsilon,\qquad
     Y(s)=\int_0^s J(t)dt\le2T J(s).
                                                                    \tag{1}
$$
$\epsilon$ 小到可以对下文所取 $h$ 的各固定倍数使用弱竖键界。盒 $B_i$ 为以标签 $i$ 为心半径 $M h$ 的盒与 $D$ 的交，按完整粗胞取，$M$ 预先固定。用 $d(i,j)$ 表细胞中心距与 $1/R$ 的较大者，$l_{ij}=L_{d(i,j)}$。作为附加随机数给出目标 $z$，其条件于 $i$ 的律是在距 $i$ 为 $4h$ 至 $6h$ 的细胞中均匀抽取，不改变路径的条件律。$h$ 足够小，环带体积可比于 $h^3$。允许两种确定空间权
$$
                   b_j=1\quad\text{或}\quad b_j=l_{ij}+l_{zj},
           \qquad b_*=1\quad\text{或}\quad b_*=L_h
$$
一一对应。此处 $b_j$ 指权，不是响应。行和与列和均满足
$$
 \begin{aligned}
  \sum_{j\in B_i} v b_j l_{ij}&\le C_M h^3 b_* L_h,\qquad
             \sum_{j\in B_i} v b_j^2\le C_M h^3 b_*^2,\\
     \sum_{i:j\in B_i}v E[b_j\mid i]l_{ij}&\le C_M h^3 b_*L_h .
 \end{aligned}                                                       \tag{2}
$$
用 Cauchy、$2b<3$ 和目标条件密度上盖 $C/h^3$ 即得，$b$ 为滑动幂上指数。

## 所需的估计

记未定权试验下第一段创新为 $B$，即 $dZ_j=dB_j+\sqrt v\,v_t(j)\cdot m_t^Z(j)dt$，$m^Z$ 是未定权的配平条件均值。第二段创新 $B'_{j,n}$ 按[重排 (5)](order.md)之前的定义。在 $Q_s$ 下作如下两段分解，
$$
 \begin{aligned}
       dB_j(t)&=d\widetilde B_j(t)+\sqrt v\,\alpha_j(t)dt,\\
       dB'_{j,n}(t)&=d\widetilde B'_{j,n}(t)+\sqrt v\,\beta_{j,n}(t)dt .
 \end{aligned}
$$
$\widetilde B$ 在给定标签后的第一段过滤中为标准布朗运动，$\widetilde B'$ 在给定标签及**全部第一段**后的第二段过滤中为标准布朗运动。第二段的漂移在不活跃时为零。它们满足
$$
 \boxed{\begin{aligned}
   E_{Q_s}\int_0^T\sum_{j\in B_i} v b_j|\alpha_j(t)|dt
      &\le C_M b_*[T h^3 L_h+\sqrt{T h^3}],\\
   E_{Q_s}\sum_n\int_0^T\sum_{j\in B_i} v b_j|\beta_{j,n}(t)|dt
      &\le C_M b_* T h^3 L_h .
 \end{aligned}}                                                     \tag{3}
$$
两份结果只用漂移绝对值的一阶积分。以 $b_*=L_h$ 读时，右侧分别为 $O_M(\sqrt\epsilon)$ 与 $O_M(\epsilon)$。

## 近处三阶累积量

在第一段任一时刻或第二段任一档时刻，后验仍是实场加局部竖键，密度至多 $T$。用 $C$ 表其真实协方差核。取任何非负系数 $f_l^e$，$F_f=\sum_l v f_l\cdot\Xi_l$，$D_f=C f$。两处的层向量 $c_i,c_j'$ 允许有号，分量绝对值至多一。若 $j\in B_i$，则对 $d=d(i,j)$ 有
$$
 \begin{split}
  |\kappa(F_f,c_i\cdot\Xi_i,c_j'\cdot\Xi_j)|
  &\le C_M l_{ij}\,[|c_i|\cdot D_f(i)+|c_j'|\cdot D_f(j)]\\
  &\quad+C_M l_{ij}^2
    \sum_{l:d(i,l)\le C d}v(l_{il}+l_{jl})\sum_e f_l^e .
 \end{split}                                                        \tag{4}
$$
向量绝对值逐项取。对远处的 $l$，由[相对三阶 (4)](relative.md)保留两份真实协方差。近处的 $l$ 在 $i,j,l$ 三点中取最近一对，另外两段距离都与 $d$ 可比，因最长边、次长边均如此。真实协方差由给出固定倍 $d$ 盒外后的局部界和两份条件均值振幅，上盖为 $C_M L_d^2$。剩余的最近距离因子由 $C(l_{il}+l_{jl})$ 上盖。固定 $k$ 下格点位置的取整可直接支付，$d\asymp1/R$ 时用单站振幅。特别地，若 $f$ 为常数一，第二行至多 $C_M l_{ij}\lambda_h$。第一段若 $c_j'=v_t(j)$，则
$$
        |v_t(j)|\cdot r_t(j)
                =p_t(j)a_t(j)+q_t(j)b_t(j)\le2 g_t(j).             \tag{5}
$$
这是配平的关键。第二段所测方向非负，改用[排序 (8)](order.md)。

## 第二段

给定标签与 $Z$，至 $\tau(i,s)$ 使用密度鞅 $u_s(i)\cdot D_a(i)/L(i,s)$，此后密度不再变化。按[重排 (5)](order.md)的鞅系数，$a=(n,t)\le\tau(i,s)$ 时
$$
        \beta_{j,n}(t)=
       I_{j,n}(t)\frac{\kappa_a(F_a,u_s(i)\cdot\Xi_i,u_t(j)\cdot\Xi_j)}
                            {u_s(i)\cdot D_a(i)} .
$$
按当前密度换回未定权试验，分母抵消。在 (4) 的第一行，未定权条件均值的两项分别为 $L(i,s)$ 和 $L(j,t)$，活跃时第二项至多 $2L(i,s)$。在第二行，$E[f_a^e(l)\mid\mathcal Z_T]\le 1+2T L(i,s)$，与 $l$ 无关。按 $l$ 求和即得
$$
   E_{Q_s}[|\beta_{j,n}(t)|\mid i,\mathcal Z_T]
         \le C_M I_{j,n}(t) l_{ij}
                  \left[1+T\lambda_h+\frac{\lambda_h}{L(i,s)}\right].
                                                                    \tag{6}
$$
$Q_s$ 在 $(i,Z)$ 上的密度按体积为 $w_s(i)L(i,s)/(A J(s))$，故
$$
           E_{Q_s}\frac{\lambda_h}{L(i,s)}
                           \le \frac{\lambda_h}{A J(s)}\le C ,
$$
用了 $J(s)\ge c/(1+s)$ 及 $\lambda_h\le\epsilon/T$。每个位置的有效时长至多 $T$，用 (2) 即得 (3) 第二式。

## 第一段的后半

对 $t\ge s$，标签和第一段至 $t$ 的联合密度按体积为
$$
             w_s(i)[u_s(i)\cdot r_t(i)]/(A J(s)).
$$
故 $\alpha_j(t)=\kappa_t(F,u_s(i)\cdot\Xi_i,V_t(j))/(u_s(i)\cdot r_t(i))$。在 (4)–(5) 用这个联合密度，首项消分母后按 $j$ 的行和给 $C_M h^3 b_* L_h$。含 $g_t(j)$ 的一项先用 $w_s(i)\le1$，再按 $i$ 的列和给同量乘 $J(t)/J(s)\le1$。余项付 $\lambda_h/J(s)\le C$。于是得到 (3) 第一式中 $[s,T]$ 的部分。

## 第一段的早期与存活比例

$t\le s$ 时联合密度按体积为 $\eta_t(i)/(A J(s))$，其中
$$
        \eta_t(i)=E[g_s(i)\mid\mathcal Z_t]\le g_t(i).
$$
这是一条正鞅，不将 $g_t$ 自身当作鞅。为说明分解的存在，有限表的第一段过滤等于创新布朗过滤，由有限表后验方程的强解与创新的反解得到。对 $\eta$ 的条件期望可用布朗鞅表示。也可先对确定性阶梯积分的指数鞅表示，利用有限时刻高斯指数的线性张成在二阶空间稠密、再按时间分割逼近，延到所有有界终值。给定位置时用密度的鞅系数除以密度给创新增漂，先在密度远离零处停止。终值严格正使有限区间内不碰零。第二段已显式给出密度系数，条件于 $Z$ 可作同样处理。

将 $(0,s]$ 分成 $[r,2r]$，$r=s2^{-n}$，$n\ge1$。在每段起点 $r$ 依位置 $i$ 和 $\mathcal Z_r$ 选择较小的一层 $e_0$，平手任选一层。另取一份只读标签及 $\mathcal Z_{2r}$ 的参考概率，按体积密度用
$$
              \frac{r_{2r}^{e_0}(i)}{A J(r)} .
$$
这里 $r_t^{e_0}$ 是两分量响应的相应分量，标量 $r$ 是本段的起点。参考概率已归一，由正鞅在 $r$ 倒推即得。它在本段给创新的附加漂移为 $\sqrt v\,\alpha_j^0(t)$，其中
$$
        \alpha_j^0(t)=\frac{\kappa_t(F,\Xi_{i,e_0},V_t(j))}
                                {r_t^{e_0}(i)}.
$$
实际 $Q_s$ 只读这些记录时相对参考概率的密度至多 $J(r)/J(s)$，因为 $\eta_{2r}\le g_{2r}\le r_{2r}^{e_0}$。故
$$
       E_{Q_s}\int_r^{2r}\sum_j v |\alpha_j(t)-\alpha_j^0(t)|^2dt
                              \le 2\log\frac{J(r)}{J(s)} .           \tag{7}
$$
直接证明是对任意有界可预测 $k$，在本段参考创新上使用 $\sqrt v\,k$ 的指数鞅，按相对密度作 Jensen，得 $Q_s$ 下
$$
 E\int_r^{2r}\sum_j v[k_j(\alpha_j-\alpha_j^0)-k_j^2/2]dt
                              \le\log\frac{J(r)}{J(s)} .
$$
可先停止于密度或漂移的积分门槛以保证平均换序，再取截断差优化并送门槛到无穷。得 (7)。本段起点之前的密度差若非零，只会增大可用的总相对熵。

对 $\alpha_j^0(t)$ 本身，按 $Q_s$ 的实际密度用 (4)–(5)。第一项保留 $\eta_t(i)$，其它项用 $\eta_t(i)/r_t^{e_0}(i)\le1$。同一行列和给
$$
          E_{Q_s}\sum_{j\in B_i}v b_j |\alpha_j^0(t)|
         \le C_M h^3 b_* L_h
             \left[1+\frac{J(t)+\lambda_h}{J(s)}\right].
$$
积分到 $s$，(1) 确保括号的时间积分至多 $C T$。对剩下的差，按 (2)、(7) 作 Cauchy，全部区间所需上盖为
$$
 C_M h^{3/2} b_*\sum_{r=s2^{-n},\ n\ge1}
                  \sqrt{r\log(J(r)/J(s))}\le C_M' h^{3/2}b_*\sqrt T .
$$
因为 $r J(r)\le Y(s)\le2T J(s)$，级数至多为 $C\sqrt{s(1+\log(2T/s))}$，在 $0<s\le T$ 一致为 $O(\sqrt T)$。$s=0$ 无此段。至此证明 (3)。
