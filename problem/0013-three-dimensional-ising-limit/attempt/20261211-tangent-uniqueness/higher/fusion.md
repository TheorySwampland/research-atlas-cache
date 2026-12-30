# 两条实际磁臂从近端到远处的接通

## 结论与假设

取题面的最近邻临界自由态，写 $G(x,y)$、$q(r)=G(0,\lfloor r\rfloor e_1)$、$\chi_r=\sum_{|x|_\infty\le r}G(0,x)$、$B_r=\sum_{|x|_\infty\le r}G(0,x)^2$。采用[尺度稿 §2](../../20261211-critical-magnetic-path/paper/scale.tex)的尺度比较

$$
 G(x,y)\asymp q(1+|x-y|_\infty),\qquad \chi_r\asymp r^3 q(r),\qquad
 q(t)/q(r)\le C r/t \quad (t\ge r\ge1)
$$

以及相对梯度界 $|G(x+e,y)-G(x,y)|\le C q(s)/s$，其中 $s=|x-y|_\infty\ge 2$、$e$ 为单位向量。后者见 [Aizenman–Duminil-Copin 命题 5.9](https://arxiv.org/html/1912.07973v4#S5.SS5)，用固定倍径的 $q$ 比较。只增添以下假设

$$
                         B_r\le C r^3q(r)^2\qquad(r\ge1).                 \tag{B}
$$

特别是在二点正则变化 $q(r)=r^{-p}\ell(r)$、$1\le p<3/2$、$\ell$ 缓变时，固定 $\gamma\in(p,3/2)$，按二幂层迭代 $q(s)/q(2s)\le 2^\gamma$ 再补齐有界首段，即得 (B)。结论不预设场律收敛、相似协变或共形协变。

设 $a,c$ 为近端，$b,d$ 为远端，$r=1+|a-c|_\infty$、$R=\min(|a-b|_\infty,|a-d|_\infty)$。写 $U(a,b,c,d)=-\kappa_4(a,b,c,d)/2$。在两份独立的 $ab,cd$ 电流中，两条源分量在并图中仍分离的概率为

$$
 S(ab;cd)=1-\frac{U(a,b,c,d)}{G(a,b)G(c,d)}.
$$

此式定义自由耗尽的分离率。以下在有限图证明再取极限，不要求无限图连通事件的连续性。

**定理**　在 (B) 下，有只依上列比较常数的 $C$，使所有 $R\ge 4r$ 满足

$$
                    S(ab;cd)\le \frac{C}{1+\log(R/r)} .                  \tag{1}
$$

不要求两远端互相远离、距近端的距离可比，也不要求近端间距固定。对 $a=c$ 或 $b=d$ 分离率本为零。于是

$$
 0\le \operatorname{Cov}(\sigma_a\sigma_c,\sigma_b\sigma_d)
   \le \frac{C\{G(a,b)G(c,d)+G(a,d)G(c,b)\}}{1+\log(R/r)} .           \tag{2}
$$

这把连续场的近点融合误差从 Wick 配对量级压到严格更小，适用于任何子列。它尚未比较两条子列上相对距离全都固定且分离的四点。

## 有限图恒等式

在有限自由图 $H$ 中，记 $g_D$ 为诱导子图 $D$ 上的二点，删去的格点处补零，$g=g_H$。在 $uv$ 有源加独立真空的两色电流中，$Q^D_{uv}$ 只记录完整源分量 $K$。$g_D(u,v)=0$ 时，$g_D(u,v)Q^D_{uv}$ 表示零测度。写 $L_K(i,j)=g_{H-K}(i,j)/g(i,j)$，只用于全图分母为正时。

两色的配分均以 $Z_H$ 归一。揭出某个带源分量及其外出零边，余下两色配分和仍在同一删域中计算。因而在 $ab,cd$ 的分离记录上，第一分量的未归一边际为 $Q^H_{ab}(dK)L_K(c,d)$，给定它，第二分量依 $Q^{H-K}_{cd}$ 抽取。对调可得另一边际。特别地

$$
 S_H(ab;cd)=E_{K\sim Q^H_{ab}} L_K(c,d),\qquad
 U_D(a,b,c,d)\le g_D(a,c)g_D(b,d).                                  \tag{3}
$$

后一式用 $U_D$ 的配对对称性与接通率不超过一。两个不同分量各自带一对时，可以把源都放第一色，或一对放一色，且分量内两色相换给相同的未归一质量。标准换源还给

$$
\begin{aligned}
 g_D(i,j)Q^D_{ij}(z\in K)&=g_D(i,z)g_D(z,j),\\
 g_D(i,j)Q^D_{ij}(x,y\in K)&\le
 g_D(i,x)g_D(x,y)g_D(y,j)+g_D(i,y)g_D(y,x)g_D(x,j).
\end{aligned}                                                        \tag{4}
$$

第二式可以从第一式减去双真空删掉 $y$ 所在分量后的对应乘积期望。删去分量引起每条腿的平均减量都由第一式给出，分别乘另一条原腿即得上界。详见[单访](../../20261211-critical-magnetic-path/paper/reflection.tex)与[两访](../../20261211-critical-magnetic-path/paper/annulus.tex)。

**两对的揭示次序。** 给定额外两点 $x,y$，早对取 $c,x$，晚对取 $y,d$。假定六枚标记互异。记 $M\sim Q^H_{cx}$，$T=H-M$。对第一份长根 $K\sim Q^H_{ab}$ 有

$$
 E_K L_K(c,x)L_K(y,d)
 \ \le\
 E_M\frac{g_T(a,b)g_T(y,d)-U_T(a,b,y,d)}
           {g(a,b)g(y,d)}
 +\frac{2[g(c,y)g(x,d)+g(c,d)g(x,y)]}{g(c,x)g(y,d)}.                \tag{5}
$$

在 $H-K$ 中由 GKS 将两条二点积上盖于四自旋矩。取全部四源在第一色、第二色真空的展开。如果四个标签没有恰按早晚两对分开，至少有一对跨组的标记相通。让其中相通的两标记换到另一色，放掉其余限制，费用为该对与补对的两条二点积。四种选择合并后至多为 (5) 最末分子，格域增大只增这项上界。在恰好分开的记录上乘回 $g(a,b)$，三枚带源分量恰按 $ab,cx,yd$ 分开，外部仍有两份真空配分因子。改为先揭 $cx$，再在 $T$ 中只计 $ab,yd$ 分离的记录。其未归一质量是 $g(c,x)E_M[g_T(a,b)g_T(y,d)-U_T(a,b,y,d)]$。除回三腿得到 (5)。若 $K$ 已含任一额外标记，左边相应项为零，直接略去。

## 定端反泡界

在任意 $T$ 中写 $t_{ij}=g_T(i,j)$，令 $w$ 为任意非负站权。对 $a,b,y,d$ 定义

$$
\begin{aligned}
 A&=\sum_z w_z t_{az}t_{bz}t_{yz}t_{dz},\\
 D_{ij|kl}&=\sum_{z,z'} w_z w_{z'}t_{zz'}^2
 (t_{iz}t_{jz'}+t_{iz'}t_{jz})(t_{kz}t_{lz'}+t_{kz'}t_{lz}).
\end{aligned}
$$

下文用到的定端版为

$$
  A^2\le 4 U_T(a,b,y,d)\,[D_{ab|yd}+D_{ad|yb}].                     \tag{6}
$$

这是[定端首碰式 (14)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/marked-arm-recoloring.md)的弱常数版本。为固定配对与系数，简述证明。对每种配对 $ij|kl$ 抽独立 $ij+0,kl+0$，两完整分量的加权共同站数为 $N$，第一组单色源分量触及第二组完整分量的事件为 $F$。令 $P=t_{ij}t_{kl}$，则 (4) 给 $PE N=A$、$PE N^2\le D_{ij|kl}$，[非高斯稿 §7 的两次 Cauchy–Schwarz](../../20261211-critical-magnetic-path/paper/fourth.tex)给 $P\Pr(F)\le 2U_T(a,b,y,d)$，固定端点时此证明只需把第二组磁权换为 $kl$ 的一条固定腿。

在共同站 $z$ 标记后，先取 $za,zb,zy,zd$ 四份独立电流，按分组记住总整数，均匀重分带号单位的颜色恢复原组。以 $a$ 为红色起点，在另外三臂各选一条固定通往 $z$ 的本色路。对两个备选伙伴 $b,d$，把其余两条固定路的并作为靶。在红色 $az$ 臂从 $a$ 按固定顺序逐边检查、走未查奇边，首次碰靶即停，停止站不再发起查询。两种选择至少一个保持伙伴臂的路径完全未查，因为只有唯一严格最早被碰的伙伴可能妨碍这一步。按剩余总图固定规则从 $z$ 走到伙伴，沿路逐边翻一枚单位，变为两端同色、另一色真空。前缀可以从输出重读，故逐固定总图为单射。两个源扇区的可辨单位分配等势，另组重分不影响碰靶。于是两种配对的 $P E[N\mathbf1_F]$ 之和至少为 $A$。每一项至多 $\sqrt{2U_T D_{ij|kl}}$，再平方即得 (6)。$A>0$ 时两种配对的 $P$ 都为正，故不涉及对零归一。

## 三个壳区

以下写 $|x|=|x-a|_\infty$，设 $n=\lfloor\log_2(R/r)\rfloor$。选整数 $W\ge 4$，$7W\le n$。使用三个壳区，各含 $W$ 枚二幂壳。以 $\mathcal A_s=\{s\le |x|<2s\}$ 记单壳，壳半径 $s=2^{-j}R$。

| 壳区 | 指数 $j$ | 点 |
| --- | --- | --- |
| 内区 | $5W<j\le6W$ | $x$ |
| 中区 | $3W<j\le4W$ | $y$ |
| 外区 | $W<j\le2W$ | $z$ |

各自先均匀抽壳，再在壳中均匀抽站，记三个独立分布为 $\nu_x,\nu_y,\nu_z$。于是 $r\ll|x|\ll |y|\ll|z|\ll R$，相邻比至多 $C2^{-W}$。所有计算可在足够大自由盒上进行。具体地先固定四端及 $W$，取所有涉及的未删二点相对无限体积值误差至多 $2^{-W}$。下文的估计只用未删二点的尺度、梯度及同一有限盒上的有限图恒等式，对所有更大自由盒一致。

取 $ij=ab$ 或 $cd$，$\nu$ 为任一区分布。写

$$
 \lambda_{ij}(v)=g(i,v)g(v,j)/g(i,j),\qquad
 X_{ij,\nu}(K)=\sum_v \nu(v)\mathbf1_{\{v\in K\}}/\lambda_{ij}(v).
$$

在 $Q^H_{ij}$ 下

$$
                  E X_{ij,\nu}=1,\qquad
                  E(X_{ij,\nu}-1)^2\le C/W.                         \tag{7}
$$

第一式即 (4)。第二式是[多壳访问计数](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/two-ended-thermal-fusion.md)的直接版本。在相距至少两层的壳 $s<t$ 取 $v,w$，先 $v$ 后 $w$ 的两访上界除以两次单访的比值为 $g(v,w)g(i,j)/[g(i,w)g(v,j)]\le 1+C(s/t+2^{-W})$，由相对梯度与有限盒近似得到。逆序比值至多 $Cq(t)/q(s)\le Cs/t$。相邻层和同层的比值平均至多为常数，因为 $\lambda_{ij}(v)\asymp q(s)$、$\sum_{w\in\mathcal A_t}g(v,w)\le Ct^3q(t)$。几何求和给 (7)。

先用内、中两区压低分离率。设 $P=S_H(ab;cd)$，$K,L$ 表 $ab,cd$ 试验中分离事件 $E$ 上的两枚完整分量。在 $E$ 上 $L$ 的未归一边际由 $Q^H_{cd}$ 上盖。令 $X=X_{cd,\nu_x}(L),Y=X_{cd,\nu_y}(L)$。由 $XY\ge1-(1-X)_+-(1-Y)_+$ 及 (7)，

$$
 P-C\sqrt{P/W}\le E[\mathbf1_E XY]
 \le E_{K\sim Q^H_{ab},\,x,y} L_K(c,x)L_K(y,d)+C2^{-W}.             \tag{8}
$$

右式在固定 $K$ 后应用 $H-K$ 内的 (4)，其源权 $g_{H-K}(c,d)/g(c,d)$ 已在 $E$ 上保留。顺行项上盖中段 $g_{H-K}(x,y)$ 于 $g(x,y)$，归一后余下两项之积再乘 $1+O(2^{-W})$。逆行项全用原腿，仅剩 $O(2^{-W})$。早晚两对的乘积仍对同一份 $K$ 取期望。

将 (5) 用到 (8)。错配项至多 $C q(|y|)/q(|x|)\le C2^{-W}$。令 $D_x=S_H(ab;cx)$、$D=E_x D_x$，则

$$
 P-C\sqrt{P/W}\le D-E_{x,y,M}
          \frac{U_T(a,b,y,d)}{g(a,b)g(y,d)}+C2^{-W}.                 \tag{9}
$$

这里 $M\sim Q^H_{cx}$，$T=H-M$，第一个乘积项用了 $g_T(y,d)\le g(y,d)$ 以及 (3)。接下来在这同一个 $T$ 中证明扣除项至少为 $cD-C/W$。

## 余图中的定量损失

固定 $x,y$ 和外区一枚壳 $\mathcal A_s$，$h=q(s)$、$N=|\mathcal A_s|$、$g_b=g(a,b)$、$g_d=g(y,d)$。四条腿 $az,bz,yz,dz$ 在原图上的量级分别是 $h,g_b,h,g_d$，$z$ 在这枚壳上。定义

$$
 F=\frac1N\sum_{z\in\mathcal A_s} L_M(a,z),\qquad
 E'=\frac1N\sum_{z\in\mathcal A_s}
            \sum_{i=b,y,d}\big[1-L_M(i,z)\big].
$$

由 (3) 和跨配对，$E_M[1-L_M(i,z)]\le g(c,i)g(x,z)/[g(c,x)g(i,z)]$。对 $i=b,d$ 此量至多 $Cq(s)/q(|x|)$，对 $i=y$ 至多 $C q(|y|)/q(|x|)$，故 $E_M E'\le C2^{-W}$。这里故意不对 $a,z$ 作这种估计。

在 (6) 中用 $w$ 为壳指示，得到逐余图的两个界

$$
 A\ge c N h^2 g_b g_d (F-E')_+,\qquad
 D_{ab|yd}+D_{ad|yb}\le C N B_{4s} h^2 g_b g_d F.                 \tag{10}
$$

第一项展开单站四个保留比的乘积，下盖于 $L_M(a,z)$ 减另外三条腿的相对损失。第二项在每个加项中只保留唯一连到 $a$ 的一条腿，余下三腿用全图的量级；先把未连到 $a$ 的那个站求和，$t_{zz'}^2$ 行和至多 $B_{4s}$。若 $F>0$，由 (B)、(6)、(10) 得

$$
 \frac{U_T(a,b,y,d)}{g_b g_d}
  \ge c\,\frac{Nh^2}{B_{4s}}\frac{(F-E')_+^2}{F}
  \ge c_1(F-2E').
$$

最右侧对 $F=0$ 也成立。可以减小 $c_1$ 使 $0<c_1<1$。左侧不依赖选取的外壳，右侧可在外区各壳平均。由 (3)、(4) 的分离记录边际，

$$
 E_{M,z}L_M(a,z)\ge E_{M,z}L_M(a,z)L_M(z,b)
 =E^{ab,cx}\big[\mathbf1_{\mathrm{sep}} X_{ab,\nu_z}(K)\big]
 \ge D_x-C\sqrt{D_x/W}.                                            \tag{11}
$$

末步再次用 (7)，这一次被标记的是真实 $ab$ 分量。把这些界在 $x,y$ 上平均，(9) 变为

$$
                  P\le (1-c_1)D+C(\sqrt{P/W}+\sqrt{D/W}+2^{-W}).
$$

吸收小的固定倍 $P,D$ 后，存在与尺度无关的 $0<\rho<1$，使

$$
                  S_H(ab;cd)\le \rho E_x S_H(ab;cx)+C/W.            \tag{12}
$$

让自由盒耗尽即可得到全格陈述。

## 迭代和强收敛

设 $A_n$ 是所有 $R/r\ge2^n$ 的分离率上确界。取 $\epsilon>0$ 满足 $7\epsilon<1$ 且 $\rho<1-6\epsilon$，$W=\lfloor\epsilon n\rfloor$。在 (12) 中若实际尺度比远大于门槛，照用同一 $W$；所有相邻比仍满足所需上界，且 $|x|\ge R\,2^{-6W}$。于是充分大 $n$ 有

$$
                  A_n\le \rho A_{n-6W}+C_\epsilon/n.
$$

因 $A_n\le1$，归纳 $A_n\le C'/(n+1)$，其中 $C'$ 先盖住有限首段，再使 $C'[1-\rho/(1-6\epsilon)]\ge2C_\epsilon$。这给 (1)。由两种交叉配对的和立刻得 (2)。

若 $G(x)\asymp q(|x|_\infty)$、$q(R)=R^{-p}\ell(R)$、$1\le p<3/2$，则对任意 $m_R=o(R)$、固定紧盒 $V$ 和实系数 $w_{ac}$ 满足 $a\in RV,\ |a-c|_\infty\le m_R,\ \max(\sup_a\sum_c|w_{ac}|,\sup_c\sum_a|w_{ac}|)\le1$，有

$$
 \left\|\frac{1}{R^3 q(R)}
 \sum_{a,c}w_{ac}(\sigma_a\sigma_c-G(a,c))\right\|_2^2
       \le \frac{C_V}{1+\log(R/(1+m_R))}.                            \tag{13}
$$

对方差和中的 $|a-b|_\infty\ge \sqrt{R(1+m_R)}$，(2) 及两条远腿的固定倍径比较直接给此上盖。较近项用两种交叉磁腿积的上盖，再用算术平均把每个积拆成两个磁腿平方。所有交叉距离都不超过 $4\sqrt{R(1+m_R)}$，两侧行和给归一上盖 $CB_{4\sqrt{R(1+m_R)}}/(R^3q(R)^2)$。用 $\gamma\in(p,3/2)$，这至多为 $C[(1+m_R)/R]^{(3-2\gamma)/2}$。若只假设 (B)，在 $B_{2s}-B_s\ge c s^3q(s)^2\ge c' B_s$ 上迭代也给正幂。保留双侧行和很重要，只有第一指标的行和会允许许多 $a$ 把质量全部放到同一 $c$。

在任意方差归一矩极限上取紧支撑非负光滑磨光核 $\rho$、$\int\rho=1$、$\rho_\delta(x)=\delta^{-3}\rho(x/\delta)$，以及实紧支撑光滑 $f$。记 $X_\delta=X*\rho_\delta$。有

$$
 \left\| \int f(u)\big[X_\delta(u)^2-E X_\delta(u)^2\big]\,du\right\|_2^2
                       \le C_{f,\rho}/(1+|\log\delta|)\quad(\delta\downarrow0).
                                                                         \tag{14}
$$

因为在固定 $\delta$ 先取原尺度极限时，磨光场的二、四矩积分可由紧支测试的一致矩上界作支配收敛。格侧对应 (13) 的对称系数为 $R^{-3}\int f(u)\rho_\delta(u-a/R)\rho_\delta(u-c/R)\,du$，行和由 $C_{f,\rho}$ 一致上盖于 $R\delta\ge1$，作用半径至多 $C_\rho\delta R$。原磁化方差规范与 $1/(R^3\sqrt{q(R)})$ 差有界正因子。这证明连续体的中心化平滑平方消失，也使两条独立副本的线性组合在此阶只留下异副本的交叉项。
