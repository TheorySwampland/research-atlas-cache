# 有限面片上的双侧预测误差

这里把 [整面条件二点乘积](../annealed.md) 的三次秩一传到**局部**读数，容许另一端是同时读取两侧的有界函数。依赖该稿及其 [重权混合](../mixing.md)，另用 ising-c4-05 的 [清洁中转](../../20261211-ising-c4-05/relay.md) 与 t13s 的 [面片强收敛](../../20261211-tangent-uniqueness/fk/subplane.md)。这些输入按候选稿使用。本页只讨论同一三维最近邻临界零场自由态及其实际磁切线。

## 陈述

$P$ 为零层，$\theta$ 为关于它的镜像，$\Pi_D$ 为条件到 $P$ 内一块方片 $D$ 的期望。写 $Q_r$ 为原点最大范数半宽 $r$ 的盒。允许更一般的确定性 $D$ 满足
$$
        P\cap Q_L\subset D\subset P\cap Q_{2L}.
$$
原格上任取这类站集，连续场上只用有限个矩形之并，边线按 [面片稿](../../20261211-tangent-uniqueness/fk/subplane.md) 处理。定义
$$
 J_D(F,G)=(F-\Pi_D F)\,\theta(G-\Pi_D G),\qquad
 B_{D,W}(F,G)=E[W J_D(F,G)] .
$$
$F,G$ 读闭上半空间 $Q_r$ 内，$W$ 读 $Q_{3L}$ 外两侧，三者上确界均不超过一。$W$ 也可取一。$r/L$ 充分小。记 $A_r$ 为正高度 $r/2$ 附近的一枚固定形状非负磁平均，取总质量一、支于半宽 $r/16$ 的小盒，再除以 $g_r$。原格取整，小 $r$ 可取 $\sigma_{z_r}/g_r$。连续场用单位轴距二点定标，$g_r^2=E[X(0)X(r e_3)]$。下式也允许 $F,G$ 用 $A_r$。

在同一条切线上有与 $D,L,W$ 无关的非负对称双线性型 $\mathcal B$，归一 $\mathcal B(A_1,A_1)=1$。原格亦有相同陈述。对通用常数 $C,\eta>0$，
$$
 \begin{aligned}
 &\mathcal B(A_r,A_r)\asymp r^3,\qquad
           |\mathcal B(F,G)|\le C r^3,\\
 &B_{D,1}(A_r,A_r)\asymp(r/L)^3,\qquad
           |B_{D,W}(A_r,A_r)|\le C(r/L)^3, \\
 &\boxed{\left|B_{D,W}(F,G)
   -\frac{\mathcal B(F,G)}{\mathcal B(A_r,A_r)}B_{D,W}(A_r,A_r)\right|
                     \le C(r/L)^{3+\eta}.}                         \tag{1}
 \end{aligned}
$$
$\mathcal B$ 在平行于 $P$ 的平移和保留上半空间的格点正交变换下不变，连续情形同样适用这些对称。若 $H$ 为 [周期逼近稿](../../20261211-scale-rigidity/mirror/cycle.md) 的任一三次相容外响应，则存在一致有界的实数 $\lambda_H(D)$，使
$$
 \boxed{\left|H(J_D(F,G))-\lambda_H(D)\mathcal B(F,G)\right|
                     \le C C_H r^3 (r/L)^\eta.}                    \tag{2}
$$
这里 $C_H$ 是该稿式 (1) 的常数。不要求 $H$ 来自应力或有任何定号。$\mathcal B$ 为半正定，可能有核，尤其一项只读 $P$ 时为零。

## 侧顶记录的有号测度

先在原格证明。按 [整面稿](../annealed.md) 写 $X_s=\sigma_{z_s}/g_s$。固定 $s\asymp L$，例如 $s=\lfloor L/16\rfloor$，再取 $R\asymp L$ 使 $s>2MR$，$M$ 为该稿的大常数。设 $b=\Gamma_\xi(X_r,X_R)$，$P_2=E_\pi b^2\asymp(r/L)^3$，$x=r/L$。记
$$
 S=\partial Q_s\cap\{x_3>0\},\quad \nu_\xi=\mathcal L(\sigma_S\mid\xi),
 \quad f_F(y)=E[F\mid\sigma_S=y,\xi],\quad U_F=E[F\mid\xi].
$$
$f_F$ 只读 $S$ 与 $P\cap Q_s$，且 $U_F=\nu_\xi f_F$。令 $\alpha=\xi|_{Q_u}$，$\beta=\xi|_{P\setminus Q_v}$，其中 $u\asymp r x^{-1/3}$，$v\asymp L x^{1/3}$。下文的正幂 $\delta$ 允许缩小。

有一致的有号测度估计
$$
       (f_F-U_F)\nu_\xi
          = b\,l_F(\alpha)\,n_\beta+O_{\rm TV}(b x^\delta),
       \qquad |l_F|\le C,\quad \|n_\beta\|_{\rm TV}\le C .          \tag{3}
$$
确实左侧与 $S$ 上有界函数 $K$ 的配对正是 $\Gamma_\xi(F,K)$。用 [整面稿 (2)、(6)–(7)](../annealed.md)，近端系数取该稿的 $L_0(F)$，远端 $N_0(K)$ 在 $\beta$ 以外的底面填固定值后对 $K$ 线性，有限表上即给 $n_\beta$。各误差对 $|K|\le1$ 一致，故为全变差。对 $A_r$ 可在其整个支撑外、$Q_r$ 严格内部的小盒表面作条件预测，得到上确界统一的替身。该操作保留 $f_F,U_F$、整面稿用到的远协方差与所有 $B_{D,W}$ 配对，因为替身盒与平面、远端及镜侧分离。由 [清洁 Harnack (2)](../../20261211-ising-c4-05/relay.md)，$\Gamma_\xi(A_r,X_R)\asymp b$，故 $l_{A_r}\asymp1$。

## 将整面预测换为面片预测

给定 $\xi_D$，独立补一张外表得到 $\xi'$，沿用同一个 $\xi_D$。由 $f_F$ 不依赖更远的底面，
$$
 U_F(\xi')-U_F(\xi)
       =\int(f_F-U_F(\xi))\,k_{\xi,\xi'}\,d\nu_\xi,\qquad
       k_{\xi,\xi'}=d\nu_{\xi'}/d\nu_\xi .                           \tag{4}
$$
所有 $k_{\xi,\xi'}$ 一致有界。将 $\xi,\xi'$ 在 $Q_v$ 内同时填以同一固定记录，所得外侧两表记作 $\widehat\xi,\widehat{\xi'}$。有
$$
 \|\nu_\xi-\nu_{\widehat\xi}\|_{\rm TV}
    +\|k_{\xi,\xi'}-k_{\widehat\xi,\widehat{\xi'}}\|_\infty
                    \le C(v/s)^\lambda,\qquad \lambda>0 .          \tag{5}
$$
这是 [任意实场赔率](../../20261211-tangent-uniqueness/box/posterior.md) 的相对密度估计。前一有界性只改变半径 $L$ 外的记录，离 $S$ 为固定大倍。后一改动半径 $v$ 内，分别用于两份 $S$ 律后取商。给定 $\xi_D$ 的补表分布在改变 $Q_v$ 内记录时同样只变 $O((v/L)^\lambda)$ 的相对误差，因为 $D$ 内其余给定站可先删去并在邻站留共同实场，补表在 $Q_L$ 外。

于是将 (4) 对补表取条件均值，代入 (3)，再在 $k$ 与补表分布中用 (5) 换掉近端底面。有只依赖 $\beta$ 的有界数 $d_{\beta,D}$ 使
$$
        \Pi_D F-U_F=b\,l_F(\alpha)\,d_{\beta,D}
                                       +O(bx^\delta).
$$
这里始终保留原 $b,l_F$，只对已经有 $b$ 因子的主项替换核。结合 (3)、(5) 得
$$
       (f_F-\Pi_D F)\nu_\xi
           =b\,l_F(\alpha)\,m_{\beta,D}+O_{\rm TV}(b x^\delta),
 \qquad m_{\beta,D}=n_\beta-d_{\beta,D}\nu_{\widehat\xi}.           \tag{6}
$$
该式无需相邻底面环带的独立性。

给出整面及上下两侧的 $S,\theta S$ 后，内侧两个半盒与外部条件独立。$W$ 的预测是 $\|w\|_\infty\le1$ 的函数 $w(y,y',\beta)$，由外部区域的条件律给出，完全不读 $Q_s$ 内部的底面。上下两侧的 $S$ 记录给定整面后各有律 $\nu_\xi$ 且独立。因此 (6) 给出
$$
 \frac{B_{D,W}(F,G)}{P_2}
       =E_{\pi_2}\big[l_F l_G\, c_{D,W}(\beta)\big]+O(x^\delta),
 \quad
 c_{D,W}(\beta)=\iint w(y,y',\beta)\,dm_{\beta,D}(y)dm_{\beta,D}(y'),
$$
其中 $d\pi_2=b^2 d\pi/P_2$。$w$ 可为任意联合函数，不作乘积逼近。按 [重权混合 (1)](../mixing.md) 分开两端，再将 $l_F,l_G$ 换回 $L(F),L(G)$，得
$$
 \begin{split}
  B_{D,W}(F,G)&=C_{r,R}(F,G)\,E_{\pi_2}c_{D,W}+O(P_2 x^\delta),\\
 C_{r,R}(F,G)&=E_\pi[\Gamma_\xi(F,X_R)\Gamma_\xi(G,X_R)] .
 \end{split}                                                       \tag{7}
$$
$C_{r,R}(A_r,A_r)\asymp P_2$。所以 (1) 的秩一部分已得，其中内端比值暂为 $C_{r,R}(F,G)/C_{r,R}(A_r,A_r)$。

## 无权首项的下界

对 $W=1$，由整面分隔，
$$
 B_{D,1}(A_r,A_r)=\|U_{A_r}-\Pi_D A_r\|_2^2 .
$$
给定 $\xi_D$ 后在余图上记协方差为 $\Gamma_D$。FKG 和条件均值的单调性给
$$
 \Gamma_D(A_r,X_R)
 \ge E[\Gamma_\xi(A_r,X_R)\mid\xi_D]\ge c\, b(\xi).
$$
末式对给定 $\xi_D$ 的任一补表成立。确实 $b(\xi)$ 与只读 $Q_L$ 内记录的量一致可比，可用 [贴壁 (1)](../../20261211-ising-c4-05/wall.md) 将其换成以 $z_r$ 为根、半径 $R$ 的侧顶振幅除以 $g_r$。也可用 [重权稿的中间分隔](../mixing.md) 的近端振幅。

在 $P$ 上取以 $(4L,0,0)$ 为中心、半宽 $L/8$ 的方片，把其自旋平均除以 $g_L$，得 $Y$。在只给 $D$ 的余图里，从 $z_R$ 向上再绕出 $D$ 可用固定步数清洁 Harnack 到这张方片的每个点，沿路清洁盒均避开 $A_r$。于是 $\Gamma_D(A_r,Y)\ge c b(\xi)$。又 $\operatorname{Var}(Y\mid\xi_D)\le C$，用实场协方差受零场控制和方片上的二点行和，也可在包含该方片的完整清洁盒内用全格相对表上盖。由 $Y$ 是整面读数及条件 Cauchy 不等式，
$$
 E[(U_{A_r}-\Pi_D A_r)^2\mid\xi_D]\ge c\,b(\xi)^2.
$$
取平均即得 (1) 的下界。上界已由 (7) 得到。

## 内端极限

在原格和连续场均可用正高度光滑磁平均 $A_t$ 作为远端。令
$$
    C_t(F,G)=E_\pi[\Gamma_\xi(F,A_t)\Gamma_\xi(G,A_t)].
$$
若 $t\in[T,2T]$，先取 $R=T/K$，$K$ 是充分大的固定数，原格按整数取整。$A_t$ 支撑外的一枚清洁小盒预测为有界替身，与上文 $A_r$ 的处理相同。由 [整面稿 (1)](../annealed.md) 及固定倍率 Harnack，
$$
 \left|\frac{C_t(F,G)}{C_t(A_r,A_r)}
          -\frac{C_{r,R}(F,G)}{C_{r,R}(A_r,A_r)}\right|
                    \le C (r/T)^\delta,\qquad
 C_t(A_r,A_r)\asymp(r/t)^3 .                                       \tag{8}
$$
同一不等式适用于将 $A_t$ 平行于 $P$ 移动至多 $t$ 后的远端。取 $t\in[T,2T]$ 时，两端比值的振荡至多 $C(r/T)^\delta$。对二幂尾巴求和，得到一致收敛及同阶误差。于是可定义
$$
        \mathcal B(F,G)
             =\lim_{t\to\infty}\frac{C_t(F,G)}{C_t(A_1,A_1)}.
$$
确实先用 $A_r$ 作分母，$r\ge1$ 时也可放入 $F=G=A_1$；$A_1$ 必要时用清洁盒替身，且由 (8) 其比值极限严格正。$r<1$ 时先在大盒内定义，随后换回 $A_r$。一致比较给 $\mathcal B(A_r,A_r)\asymp r^3$，半正定由逐项 Gram 型得出。由 (7)–(8) 及上面的尾和，得到 (1)。

为证平移不变性，对固定水平平移 $a$，把 $\mathcal B(\tau_a F,\tau_a G)$ 的远端移为 $\tau_{-a}A_t$。由 (8) 的远端移动版本，所有内端比值不变，故 $\mathcal B(\tau_a F,\tau_a G)=c_a\mathcal B(F,G)$。取 $A_t$ 的形状关于水平中心反演对称，得 $c_a=c_{-a}>0$，又 $c_ac_{-a}=1$，所以 $c_a=1$。水平格点正交对称亦可在选择 $A_t$ 时保留。连续场可取水平径向对称的 $A_t$，场的欧氏不变性给全部水平正交对称。

## 连续场与外响应

传到切线时，先在固定的 $r,L,t$ 及相应固定矩形面片上证明 (1) 的有限尺度版本，把右侧比值换成 $C_t(F,G)/C_t(A_r,A_r)$，$t\asymp L$，常数取 固定倍范围内统一。同样先对两个可比的 $t$ 比较 (8) 里的左端比值，消去中间参考站 $X_R$。这些不等式只含体场、有限面片与整面条件均值，可由 [整面强收敛 (7)](../../20261211-tangent-uniqueness/fk/sharp.md) 和 [面片强收敛 (2)](../../20261211-tangent-uniqueness/fk/subplane.md) 传递。具体先取离面正距的有界连续体柱函数，闭半空间内的面迹可由该侧片迹的均方逼近得到，也可直接读对应格面。$W$ 可由体柱函数逼近。磁平均用 Wick 高矩界先截断再去截断。各局部有界读数按同上界二次逼近，用固定尺度的条件压缩传递有限尺度不等式。最后在切线上对二幂尾巴求和，得到与原格相同的极限定义及 (1)。没有要求无限远极限与格极限可交换。

$J_D(F,G)$ 读 $Q_{2L}$ 内。由三次界和球外相容性，取半径 $8L$ 球的外侧薄壳上 $H$ 的有界密度 $h$。对壳内侧读数 $J$ 有 $H(J)=E[h J]$，且 $\|h\|_\infty\le C C_H L^3$。这使用壳分隔将球外条件均值写成薄壳读数，再用一次矩上盖。故 (1) 用于 $h/(C C_H L^3)$ 即给 (2)，暂取
$$
      \lambda_{H,r}(D)=H(J_D(A_r,A_r))/\mathcal B(A_r,A_r).
$$
要使系数不依赖 $r$，可取
$$
      \lambda_H(D)=\lim_{j\to\infty}\lambda_{H,2^{-j}}(D).
$$
事实上在 $r/2\le s\le r$ 时把 $A_s$ 代入 $r$ 版估计，清洁盒上界一致，得到 $|\lambda_{H,s}(D)-\lambda_{H,r}(D)|\le C C_H(r/L)^\eta$。二幂求和即得存在性和替换误差。该定义只在连续场使用。

## 范围

(2) 允许真正局部的 $J_D$，解决直接写 $H[(F-U_F)\theta(G-U_G)]$ 时整面资料超出定义域的问题。这里固定 $D$ 后先令近端半径趋零定义系数。尚未证明 $\lambda_H(D)$ 随 $D$ 的极限存在、定号或非零。即使系数为零，仍须控制 $H(\Pi_DF\,\Pi_DG)$ 和只减一侧预测时的贡献，才能断定 $H=0$。
