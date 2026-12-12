# 以源点作楔棱的整面降能检验

固定原题最近邻三维精确临界零场无限体积自由态的一列实际磁切线。采用 07 [倾棱 (1)、(4)–(9)][edge]、本端[指数酉及有界传递 (2) 与末节][scan]、[双边模积分 (5)](detector.md)、07 [能带探测器 (1)–(2)][buch]的候选输入。下文把定宽带的检验扩至二维网格。得到的是**固定严格负转移**的平方和，不直接给变宽的条件更新。两个不同的幂分别来自类空交换和测试窗的 Fourier 平台。

## 结论

取 [07 倾棱 (1)][edge] 的 $q,d,w_q$ 及任意光滑紧支实窗 $F$，
$$
             z_q=Z_q(F)=ib\widehat F w_q,\qquad
             E=1+D,\qquad P_H=\mathbf1_{D\le H}.
$$
$D$ 是普通能量。所有固定次 $E$ 图范数有共同上盖。$X=(0,\mathbf x)$ 为零时中心，$R=|\mathbf x|$，$e=X/R$，采用度规 $(+,-,-)$。取 $k$ 为 Schwartz 核，$\widehat k(\xi)=\int k(a)e^{i\xi\cdot a}da$ 光滑紧支，
$$
                    T_k(C)=\int k(a)\tau_a(C)\,da .
$$
假定对每个所取 $X$ 都可选未来单位类时 $V=V_X$，位于同一紧集，满足
$$
             V\cdot e=0,\qquad
             \xi\cdot V\le-\delta<0
                    \quad(\xi\in\operatorname{supp}\widehat k).      \tag{1}
$$
$\delta$ 共同固定。$2\le R\le(\log q)^B$，$B$ 任意固定。$C$ 为固定实光滑紧支时空磁窗的指数酉的任意固定有限积或其有限线性组合。则任意 $H,N<\infty$ 均有某 $\epsilon>0$ 使
$$
      \boxed{\quad
       \|P_H\tau_X(T_k(C))z_q\|
          \le C_{H,N}(q^{-\epsilon}+R^{-N}).
       \quad}                                                       \tag{2}
$$
$\epsilon$ 可依赖这些固定数据，不能随 $q$ 改窗。允许把 $k$ 换成有共同 Fourier 紧支及共同 Schwartz 上盖的族。

取每个单位方格中心数有共同上盖的一列中心，$\min_i R_i\to\infty$。则对同一 $k$，
$$
        \boxed{\qquad
               \sum_i\|\tau_{X_i}(T_k(C))z_q\|^2\longrightarrow0 .
               \qquad}                                              \tag{3}
$$
此式中 $C$ 还可取共同紧支撑内一致有界的局域提升，作用及伴随作用在真空上均强收敛到极限元的相应向量。中心也可用同一单位方格质量上盖的测度积分。式 (3) 只据强星传递，不保留 (2) 的速率。

例如 $\xi^0\le-\delta$ 时可取 $V=(1,0,0)$，覆盖整张远网格。若 $|x_i|/|y_i|\to0$ 一致，则对 $\{\xi_u<0\}\cup\{\xi_v<0\}$ 中的任何紧支测试按两开集分片后也有 (3)。先选靠近相应零方向的固定未来类时矢量，再把其空间分量投到 $\mathbf x_i$ 的正交补并归一，(1) 的严格余量只损失固定倍。

## 局部推进

对每一源点 $P\in\operatorname{supp}F$，记 $K$ 为时空矩阵，$Ke=V,\ KV=e$，在正交补为零。令 $\Lambda_s=\exp(sK)$，$\alpha_s^P$ 为绕 $P$ 作此推进的算子共轭，选取 $e$ 一侧的右楔。模半圈沿 $s+i[0,\pi]$，$\mathcal J_P$ 为该楔的模共轭。无需对源波 $w_q$ 作任何转动。

取 $\widehat\psi\in C_c^\infty((-\infty,0))$ 在所有 $\xi\cdot V$ 的共同闭区间上及其小邻域恒为一，定义
$$
 \begin{aligned}
      h_R(s)&=R\psi(Rs)e^{-s^2},\\
      L_{P,R}(A)&=\int
       [h_R(s)\alpha_s^P(A)
        -h_R(s+i\pi)\mathcal J_P\alpha_s^P(A)^*\mathcal J_P]\,ds .
 \end{aligned}                                                      \tag{4}
$$
设 $A=\tau_{X+a}(C)$，$|a|\le cR$，$c>0$ 只依赖类时紧集且充分小。对充分大的 $R$，支撑紧含该楔且距棱有 $R$ 阶的余量。按[模半圈](detector.md#跨模条带的两侧代表)，$L_{P,R}(A)\Omega=0$。以下直至对 $P$ 积分，都允许真空腿 $Z_q(\delta_P)=ib e^{ip\cdot P}w_q$ 在固定负图内使用，$p$ 为总动量。由 [07 倾棱 (4)][edge]，
$$
                  \sup_{q,P}\|E^{-m}Z_q(\delta_P)\|<\infty
$$
只要 $m$ 充分大。

有一致的
$$
             \|P_H L_{P,R}(\tau_{X+a}C) Z_q(\delta_P)\|
                                            \le C_H q^{-\epsilon}.   \tag{5}
$$
说明与 07 证明有别的地方。该稿把源写成棱上的线测度，这里直接用点测度，沿三坐标以 $\rho=q^{-\kappa}$ 的实光滑紧窗卷积。全变差有统一界，以稍多一次负图可换回点源，误差 $O(\rho)$。点测度本身不须有横向光滑性，只有在调用该稿 (7) 时才用光滑的卷积，有限阶半范数多付 $q^{C\kappa}$。照该稿把 $d$ 窗同时缩到 $\rho$，用足够多消矩。对 $|s|\le(\kappa/3)\log q$，撤去推进及需要的反射后，源中心仍是 $P$，其厚度至多 $C e^{|s|}\rho$。故每个磁窗与源的类空平方间隙至少 $c'R^2$，大 $R$ 时可用该稿 (7)。全坐标上盖至多 $C(1+R)e^{|s|}$。实推进及反射作用在磁指数酉上的图估计同[有界传递 (2)][scan]，每个固定图只付 $C e^{C|s|}$。于是交换估计、消真空及该稿 (8) 后的真空腿替换都适用，$q^{-\nu+\eta+C_0\kappa}$ 乘 $(1+R)^{C_1}$ 仍有严格负幂，先固定 $\eta<\nu<1/20$，再取 $\kappa$ 充分小。磁校准项在上述快度段精确类空交换。对快度尾用原型多项式上盖及 Gaussian。

这里对变化的模核只用任意固定指数带权的一次积分上盖。确实换元 $t=Rs$，对任意 $j$，
$$
        |\psi(t+i\pi R)|\le C_j e^{-c_\psi R}(1+|t|)^{-j} ,
$$
由严格负 Fourier 支撑分部积分。上下边的 Gaussian 均可吸收 $e^{C|s|}$，在所截快度以外给任意 $q$ 负幂。因此 (5) 的常数对 $R$ 一致。小 $R$ 的 (2) 直接由普通范数处理。

## Fourier 平台消去全部正次项

把 (5) 乘 $k(a)$ 积分。在已换回 $Z_q(\delta_P)$ 后，可将 (4) 中两项都补到全部 $a$，代价任意 $R$ 负幂。此处楔外只用 (4) 两个几何动作，**不**要求楔外元消真空。确实在 $\|P_H(\cdot)E^m\|$ 范数下，原窗与其每个推进、反射的上盖至多 $C_{H,m}e^{C_m|s|}$，与平移无关。用 $k$ 的尾积分即可。同一范数下，反射项的全部积分为 $O(e^{-c_\psi R})$。

对底边先以 $\tau_{-X}$ 共轭回原点。写 $\lambda=1/R$，$t=Rs$，则其积分为
$$
 \int_{\mathbb R}\psi(t)\tau_{tV}
       \left[
           e^{-(\lambda t)^2}\tau_{b_\lambda(t)}
                          \alpha^0_{\lambda t}(T_k(C))
       \right]\,dt,\qquad
 b_\lambda(t)=
       (\Lambda_{\lambda t}-1)(\lambda^{-1}e-P)-tV .                 \tag{6}
$$
这由 $(\Lambda_s-1)(X-P)+\Lambda_s a$ 的平移公式直接得到。$\lambda=0$ 时用光滑延拓，$b_0=0$。在方括号中对 $\lambda$ 于零点作 Taylor 展开至 $N-1$ 阶。第零项是 $T_k(C)$。任何正阶项都是 $t^j B$ 的有限和，$j\ge1$，且每个 $B$ 的平移谱转移仍在 $\operatorname{supp}\widehat k$ 内。具体地，
$$
 b_\lambda(t)
     =\sum_{\ell\ge1}\lambda^\ell
        \left(\frac{t^{\ell+1} K^{\ell+1} e}{(\ell+1)!}
                         -\frac{t^\ell K^\ell P}{\ell!}\right).
$$
对共轭后的 $T_k(C)$ 先用 $a'=\Lambda_s a$，则核变为 $k(\Lambda_{-s}a')$，被测元变为 $\alpha_s^0 C$。各阶零点导数是多项式乘 $k$ 的导数作为核，另有对原磁窗的有限阶群导数。故 Fourier 支撑不扩大。对磁窗指数的导数在固定高图上理解，用[有界传递 (2)][scan]和 Duhamel 公式逐次求导。若需再加固定次数，先在更高图上作差商。于是谱转移陈述可在有限能量槽之间直接按平移分布读。

余项在 $\|P_H(\cdot) E^m\|$ 范数的积分至多 $C_{N,H,m}R^{-N}$。事实上各固定阶群导数可先取伴随作用于 $P_H$，高图代价只按 $e^{C|\lambda t|}$ 增长。对 $b_\lambda$ 用
$$
       (\Lambda_{\lambda t}-1)\lambda^{-1}e
                 = t\int_0^1\Lambda_{s\lambda t}Ke\,ds .
$$
故每次参数导数至多再花 $C_N(1+|t|)^{N+1}e^{C_N|\lambda t|}$。保留 Gaussian 后在 $0\le\lambda\le 1/R$ 有共同多项式上盖，$\psi$ 迅降足够。

最后 $\int t^j\psi(t)\tau_{tV}(B)dt$ 把转移频率 $\xi$ 乘 $i^{-j}\widehat\psi^{(j)}(\xi\cdot V)$。对第零项该乘子为一，对所有正阶项恒零。可先在两枚紧能带上使用，再靠上述图估计恢复负图输入。于是 (6) 与 $T_k(C)$ 的差小于任意固定 $R$ 负幂。结合 (5)，再按 $F(P)dP$ 积分，得 (2)。这里也可用任意固定高阶的 $\delta_P$ 导数所需的负图，只须先核实相应 (5)。

## 二维网格

取 $N>1$，每个二幂环上最多 $O(R^2)$ 个中心，故 (2) 对固定输出带的平方和趋零。对全输出，固定 $\widehat k$ 只需有一枚未来类时方向在其上严格下降，可任选一个满足 (1) 的方向。若沿列取向不同，其紧性及共同余量允许只用有限多个备选方向。由[降能递推][buch]或[有界传递末节][scan]，
$$
         \sum_i\|\tau_{X_i}(T_k(C))w\|^2\le C_k\|E^{1/2}w\|^2       \tag{7}
$$
对任一共同紧支撑的有界元单位球成立。交换子矩阵用 $C_N(1+|\mathbf x_i-\mathbf x_j|)^{-N}$，$N>2$，每行有共同绝对和上盖。按固定宽的输入能带分割，输出重叠有界，因为 $\widehat k$ 紧支。中心按测度积分时同样以每行积分上盖递推。先用 (7) 去掉 $z_q$ 的共同高能尾，再在固定输入带上利用紧转移撤去 (2) 的输出投影。

最后用[有界传递的共同范数近似][scan]将局域提升以固定磁指数酉有限积和在真空上强星逼近。对误差 $A$，任一固定能带上 $\|A P_H\|+\|A^*P_H\|$ 在先取列上极限再增精度时趋零，由[单侧能带 (2)][local]。故 (7) 递推中的交换子行和在该带上也趋零，远处保留共同快降，有限距离用两端的能带小量。先截输入再去尾，得 (3)。

## 真实方片的负转移

设 $P_u$ 是给定零时半宽 $u$ 方片以外全部资料的条件投影，$D_u=1-P_u$，$u>0$ 固定。则
$$
          \boxed{\qquad
           \sum_i\|\tau_{X_i}(T_k(D_u))z_q\|^2\longrightarrow0 .
             \qquad}                                               \tag{8}
$$
确实用[参考方片比较 (3)][gap]取局域 $C_r=1-Q_{u,r}$，$r\ge r_0(u)$，有 $\|C_r-D_u\|\le C_u r^{-p}$，$p>1$。每个固定 $r$ 按[局域提升][local]适用 (3)。对 $B_r=C_{2r}-C_r$ 的严格负转移，(7) 递推中的交换子矩阵元绝对值至多
$$
     C_{N,u,k}r^{-2p}(1+|\mathbf x_i-\mathbf x_j|/r)^{-N}.
$$
近处用范数，远处截断平移核，用 $B_r$ 的 $O(r)$ 支撑及共同的 $O(r^{-p})$ 范数。每行绝对和至多 $C r^{2-2p}$，故 (7) 右侧常数也至多 $C r^{2-2p}$。沿二幂 $r$ 在中心平方和开根号后求和，尾为 $O_u(r^{1-p})$。先固定 $r$ 用 (3)，再送它到无穷即得 (8)。

## 适用边界

[原来的直线反推 (8)–(10)][reverse]要把 $T_k(C)$ 还原为真面条件投影损失，尚用到了整列左端的局域逼近及垂直于直线的积分。对二维网格，真面方片谱隙本身给每个固定半宽的左端平方和，但同一方法处理大半宽 $r$ 需 $r^{3/2}$，高于目前严格壁臂 $p>1$。本页不将 (3) 直接当作整条变宽缝的重抽上盖，也未把频窗缩向原点。

[edge]: ../../20261211-ising-c4-07-radial-comparison/pole/edge.md
[scan]: ../light/scan.md
[buch]: ../../20261211-ising-c4-07-radial-comparison/metric/detector.md
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[reverse]: ../../20261211-ising-c4-07-radial-comparison/pole/scan.md
[gap]: ../../20261211-ising-c4-07-radial-comparison/pole/gap.md
