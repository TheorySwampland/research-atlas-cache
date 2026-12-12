# 单腿热截断的一次端点消去

采用[共同纵坐标 (1)–(4)](axis.md)及其候选输入，另用[负转移 (1)–(8)](negative.md)、[热增益 (1)–(7)](../shellflux/gain.md)。全程在单条实际切线上。以下只用单枚端点消去因子，对照 07 的[两枚因子 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/wave/endpoint.md)。两处的热截断不同。

## 结论

沿用共同纵坐标稿的 $a_y,a_z,L,P$。在 $b$ 标架取 $H_f=bG_f$，$Y=i\partial_k$。令 $f$ 有界实光滑，各阶导数有界，在右横窗 $\bar J$ 的一个邻域仿射，即等于 $F(x)=m x+n$。对 $y\in I,\ z\in J$，记
$$
 \begin{aligned}
        d_f&=\frac{f(z)-f(y)}{z-y},&
        D_z f &= m-d_f,\\
        A_f&=f(y)+(Y-y)d_f,&
        \Delta_f&=G_f-A_f .
 \end{aligned}
$$
凡含 $y,z$ 的因子都先把纯端点系数乘在 $\eta$ 上。取 $\eta\in C_c^\infty(I\times J)$。仍用 $\Psi_\eta$ 表去真空后的两点波，以
$$
   \mathcal P_{c,R}=\mathbf1_{b\le R,\,L\ge c},
        \qquad 0<c<R,\qquad \delta=\beta-1/2 .
$$
固定外带后，$b\Delta_f e^{-\epsilon a_z}\Psi_\eta$ 的意义见下节。对 $\delta<r\le1/2$ 有
$$
 \boxed{\quad
 \mathcal P_{c,R}\left(
        \frac{b\Delta_f}{\epsilon} e^{-\epsilon a_z}\Psi_\eta
                         +\Psi_{\partial_z((D_z f)\eta)}
                     \right)\longrightarrow 0
                  \quad\text{按下述图配对}. \quad}                  \tag{1}
$$
精确地，只断言对 $\mathcal P_{c,R}\xi=\xi$ 的 $\xi\in\mathcal E_r$，与括号配对的绝对值至多
$$
       C_{\eta,f,c,R,r,\theta}\epsilon^\theta\|E^r\xi\|,\qquad
          0<\theta<\min\{r-\delta,\ (3-4\beta)/10\}.                 \tag{2}
$$
未假定锐谱投影保持图。在 $\epsilon>0$ 的第一项不把 $b\Delta_f$ 移到 $e^{-\epsilon a_z}$ 右侧。尽管 $f$ 可依赖于两窗，左窗上的形状无需任何约束。交换左右窗也有相同公式，只要把外部正下限改为 $P\ge c$，并在左窗附近要求仿射。

## 仿射部分的取法

以 $q(a)=e^{-\epsilon a}$ 取[共同纵坐标 (2)](axis.md)，在 $[0,R]$ 邻域恒一的 $\rho$ 取实。先令 $\xi\in\mathcal E_{1/2}$ 在 $b\le R$。有
$$
 \begin{split}
    &\langle\xi,b\Delta_f e^{-\epsilon a_z}\Psi_\eta\rangle\\
    &=\iint\eta(y,z)\left\langle\phi(0,0,y)\xi,\
       \rho(P)b\big(G_f-f(y)-(Y-y)d_f\big)
                      e^{-\epsilon a}\phi(0,0,z)\Omega
                                \right\rangle\,dy\,dz .              \tag{3}
 \end{split}
$$
右端先对 $z$ 测试，内部的 $b,Y$ 都在单磁波上使用。纯真空项已被 $b$ 或光面生成元消灭。

核验时，固定外点 $y$。$e^{it(H_f-b f(y))}$ 和 $e^{itb(Y-y)}$ 都在型上与该磁点对易。第一项由点共轭，第二项由零旋转加常平移，因为该几何变换在 $u=0$ 上将 $v$ 增加 $t(x-y)$，$x$ 为横坐标。这些群保持 $b$ 带和 $\mathcal E_{1/2}$，也与 $P$ 强对易。先在共同纵坐标公式左槽作用各自的逆群，把生成元含端点的常平移因子先在 $b\le R$ 展开，$Y$ 的群部分不含端点。对每个有限 $t$，常平移因子及其任意固定阶端点导数在此带上绝对收敛，故可用带端点权的共同纵坐标式。用上述对易关系把群移到单磁波上。最后在 $t=0$ 除以 $i$ 微分。右槽中 $bY$ 的作用由共同纵坐标稿 (4) 落在点型所需的图中，$H_f$ 的作用也可以逐带使用。具体 $G_f$ 在 $K_*=\sqrt{M^2+k^2}$ 的一阶图上有界，由[剖面的图作用](../shellflux/profile.md#剖面对正负阶图空间的作用)，转到 $b$ 纤维上的 $E^{1/2}$ 图时，额外常数至多 $C(1+b^{-1/2})$，乘 $b$ 后低端无损。或者直接以 $e^{itH_f}$ 的图界和 $b$ 带上的群频率截断得到 $H_f$ 的多项式带界。对 $bY$ 的导数可先用 Hilbert 空间积分公式，再由被积向量的图连续性延入图。这样得到 (3)，也定义了左侧 $bY$ 在负阶波上所需的弱导数。$d_f$ 按上述约定乘入端点测试。

## 右端点的横向导数

在 (3) 右端作精确分解
$$
  b\big(G_f-f(y)-(Y-y)d_f\big)
              = b\big(G_f-F(Y)\big)+ b(Y-z)D_z f .
$$
第二项使用
$$
     b(Y-z)e^{-\epsilon a}\phi(0,0,z)\Omega
             = \epsilon\,\partial_z
                           \big(e^{-\epsilon a}\phi(0,0,z)\Omega\big).
$$
确实在 $b$ 纤维，横向波是 $e^{\tau\partial_Y^2}$ 的核，$\tau=\epsilon/(2b)$。单磁内部波 $j_\tau$ 不含 $z$。分部后由共同纵坐标式得到这一项为
$$
       -\epsilon\,
           \langle \xi,e^{-\epsilon a_z}
                          \Psi_{\partial_z((D_z f)\eta)}\rangle .     \tag{4}
$$
这里用了 $L\ge c$ 排除真空。导数同时作用在 $D_z f$ 及测试上。按[共同纵坐标 (3)](axis.md)，除去 $\epsilon$ 后把 $e^{-\epsilon a_z}$ 换成一的误差已有 (2) 的上盖。

## 剩余单磁波

对 $\eta=i_0(y)j(z)$ 的剩余项除以 $\epsilon$ 后，单磁槽为
$$
          W_\epsilon=\rho(P)\frac{b}{\epsilon}
                     (G_f-F(Y))e^{-\epsilon a}\Xi_j .
$$
取 $\rho_0\in C_c^\infty((-c/2,c/2))$ 在零附近恒一。则
$$
 \begin{aligned}
  \|E^s(1+b)^m(1-\rho_0(L))W_\epsilon\|
                       &\le C_{s,m,N}\epsilon^N
                &&(0\le s<1/2,\ m,N=0,1,\ldots),\\
  \|E^{-p}\rho_0(L)W_\epsilon\|
                       &\le C_{\theta,p}\epsilon^\theta
                &&(0<\theta<\min\{p,(3-4\beta)/10\},\
                                                   0<p<1/4).
 \end{aligned}                                                      \tag{5}
$$
下面的常数对 $i_0,j$ 只需有限个光滑半范数。

对首行，由 $P+L=b$，只需 $b$ 有正下限，且在大 $b$ 段 $L\ge b/2$。在 $J$ 的稍小固定邻域，$\chi=0$ 且 $G_\chi(Y)\le C\Lambda^2$，故对该行的两谱窗同时非零处有 $\Lambda\ge c_1>0$。于是按[热增益稿末节](../shellflux/gain.md#全部横向环带)，$\mathbf1_{\Lambda\ge c_1}j_\tau$ 在 $\tau\downarrow0$ 有任意次快降。其余 $Y$ 上横向 Gaussian 在该范围任意次快降，可以多带 $1+|Y|$。在 $\tau\ge1$ 时，$b$ 有正下限且 $\epsilon\le1$，所以只剩固定紧段。由此得到按普通范数、带 $(1+b)^m$ 的任意阶上盖。加 $E^{1/2}$ 时，逐 $b$ 只需未用短长度消失时的多项式上盖。该上盖由 $e^{-\epsilon a}$ 支付一阶能量根，$bY$ 按共同纵坐标稿的微分公式，$H_f$ 按 (3) 后的图界，$\rho(P),\rho_0(L)$ 按群图界即可。逐带插值后在 $b$ 积分得首行。

次行只读 $b$ 有界带。对 $\rho_0(L)W_\epsilon$ 的纤维 $L^1(dY;\mathcal K_X)$ 和 $L^2(dY;\mathcal K_X)$ 两个范数，均有
$$
           C\begin{cases}
                  \tau^{\eta_0},&\tau\le1,\\
                  \tau^{-1/2-\delta_-/2},&\tau\ge1 ,
              \end{cases}\qquad 0<\eta_0<(3-4\beta)/10 .             \tag{6}
$$
$\rho(P),\rho_0(L)$ 都按 $Y$ 逐点有界。小 $\tau$ 时在右窗邻域由[热增益 (2)](../shellflux/gain.md)及 $f=F,\ f''=0$ 得，邻域外用横向 Gaussian。大 $\tau$ 时用 $|G_f-F(Y)|\le C(1+|Y|)$，两种横向范数至多多付 $C(1+\sqrt\tau)$，再计 $b/\epsilon=1/(2\tau)$。对任意纤维波 $w$ 有
$$
      \|E^{-p}w\|_2
        \le C_p b^p\big(\|w\|_{L^1(dY)}+\|w\|_{L^2(dY)}\big).
$$
因 $E\ge k^2/(2b)$，在 $|k|\le1$ 使用 $|k|^{-4p}$ 可积，余处用 Plancherel。取 $\eta_0>\theta$，在 (6) 乘上 $b^p$ 后按 $db/b$ 作二次积分即得 (5) 次行。

## 插入负转移

在 (5) 首行与 $\int\overline{i_0(y)}\phi(0,0,y)\xi\,dy$ 配对，费用至多 $C_N\epsilon^N\|E^r\xi\|$。确实[不同带 (7)–(8)](negative.md#任意转移的不同法向带)在两侧 $b$ 截至 $B\ge R$ 时只付多项式费用。即使 $v=0$，也可以先在 $[-B,B]$ 附近取恒一的光滑转移窗，其 Schwartz 测试半范数仍只按多项式增长。选 $s<1/2$ 充分大使 $s+r>\beta/2$，再按第二端的 $b$ 段用 (5) 首行的任意 $m$ 即可。

在次行配对时，$\rho_0(L)W_\epsilon$ 的 $b$ 已有上界，因为 $P$ 也有上界。由[外磁窗的负转移插入 (6)](exterior.md#插入负转移)，可在外点 $v=0$ 的 $v$ Fourier 测试中插入支在负段、在 $[-R,-c/2]$ 邻域恒一的光滑紧窗。确实 $L$ 在外磁点上实施 $v$ 平移，输入在 $[c,R]$，输出在 $[0,c/2]$。取
$$
          \theta<p<\min\{1/4,\ (1-\beta)/2,\ r-\delta/2\} .
$$
该区间由 (2) 的严格限制非空。按[负转移 (5)](negative.md#共同频带的加强)，插入后的外磁向量在 $\mathcal E_p$ 范数至多 $C\|E^r\xi\|$。由 (5) 次行得 (2)。最后对 $\eta$ 用有限半范数及光滑张量展开。$r<1/2$ 的配对先以光滑 $L$ 窗和 $a$ 截断逼近，允许正下限稍放宽，按上述两槽界连续延拓。若要求第一项单独有意义，(3) 的右侧按同一图界已经给出这种延拓。

**使用范围**　若 $f$ 同时避开两横窗，则 $D_z f=0$，(1) 给出右腿热截断上的远剖面消失。一般式包含左窗位置和局部斜率的差。式 (1) 尚不能把 $a_z$ 换为 $a$。虽有 $a_y+a_z=a$ 且强对易，两份一腿展开相加仍有 $(1-e^{-\epsilon a_y})(1-e^{-\epsilon a_z})$，乘负阶波并除以 $\epsilon$ 时需另作估计。
