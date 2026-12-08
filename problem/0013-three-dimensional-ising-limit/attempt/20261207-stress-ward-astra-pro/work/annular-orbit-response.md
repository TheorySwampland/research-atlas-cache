# 每条球面轨道的两源余项与整个球环的划分

取原切向相隔 $1.5q$ 的两个正磁窗，$q=e_1$，上端为 $y$，下端为 $z$。写 $s=y-X$，$\omega_{yz}=RA_R^{-2}g(y/R)f(z/R)$，$a_j=\chi_j/j^3$，并采用[相邻根避让上界](fixed-root-cancellation.md) $\epsilon(j)\to0$。令 $D_i(X;y,z)$ 为包含两种真实磁端放置及全部原系数的完整 $i$ 次体项，$i=4,6$。固定充分小的 $\rho>0$，以便 $|s|_2\le 2\rho R$ 的锚仍在原上半空间的恒移区。对 $1\ll L\le \rho R$，任意位移掩模 $A\subset\{L\le |s|_2<2L\}$ 都有
$$
 E(A):=\sum_{y,z}\omega_{yz}\sum_{s\in A}\big(|D_4(y-s;y,z)|+|D_6(y-s;y,z)|\big)
 \le C |A|\,a_L\,{R\over L}\sqrt{{a_L\over a_R}\,\epsilon(\lfloor cL\rfloor)}.  \tag{1}
$$
此式可在给定 $y,z$ 后改变掩模，只需以其格点数的统一上界代替 $|A|$。它同时保留向内、向外与正交于两窗错位方向的锚。

## 两个反射深度

置 $E_X=\sigma_X\sigma_{X+q}$，$M_X(u,z)=\operatorname{Cov}(E_{X-q}-E_X,\sigma_u\sigma_z)$。在 $X$ 处作 $q$ 镜，只在 $y_q>X_q$ 时将 $y$ 反射为 $u$，其余取 $u=y$。原下端始终满足 $z_q<X_q$。经[删去奇磁臂后的面键比较](cut-avoidance-bound.md)，独立地对每个原族有 $|D_i(X;y,z)|\le C M_X(u,z)$。在两端异侧时，此上盖是两种放置的绝对值之和，原矩仍保留原符号。在此区没有重合端点接触。

若 $X_q-u_q\ge L/4$，用法向 $w=q$。否则有某一有向横向单位步 $i$ 满足 $(X-u)\cdot i\ge L/2$，取 $w=q+i$。于是 $(X-u)\cdot w\gtrsim L$、$(X-z)\cdot w\gtrsim R$。后一式使用原窗的 $q$ 间隙大于 $0.37R$，每个横向坐标差小于 $0.12R$，并已缩小 $\rho$。在离锚 $\asymp L$ 处选一个合法的 $w$ 镜，使 $X$ 到镜的深度为 $\asymp L$，而 $u,z$ 在另一侧的深度分别为 $\asymp L,\asymp R$；取整只产生有界格移。

在锚侧，[中心键差的反射平方界 (4)–(5)](source-layer-cancellation.md)给 $\|E_{X-q}-E_X\|_{\rm OS}\le C\sqrt{\epsilon(cL)}a_L/L$。坐标镜时反射平方是纵向二阶格差；对角镜将 $q$ 步变为有向横步，所得混合二阶格差仍有同界。该估计只用尺度 $L$ 的两份反射键。磁端侧将 $\sigma_u\sigma_z$ 减去真空均值，Lebowitz 上界有两种跨镜配对。以 $\theta$ 表示此镜，$G(u-\theta u)G(z-\theta z)\le C a_La_R$，交换配对的两条腿都有 $\gtrsim R$ 镜深，给 $C a_R^2$。这里 $a_R\le C a_L$ 由滑动红外 $\chi_R\le C(R/L)^2\chi_L$ 给出。两个反射范数相乘，再用 $\sum\omega_{yz}\le C R/a_R$ 即证 (1)。与[整层的同尺度反射](source-layer-cancellation.md)相比，保留远端自身的 $R$ 深度给出 (1) 中的尺度比。

## 每个半径与部分球面

在正 Coulomb 分支，沿[原有正接触记录](thin-spherical-shell.md)，$G(s)\sim A_c/|s|_2$ 且 $a_j\asymp1/j$。取 $h_R\to\infty$ 充分慢，$L=\lfloor R/h_R\rfloor$，使 $h_R^{3/2}\sqrt{\epsilon(\lfloor cL\rfloor)}\to0$。对立方群（坐标置换及各轴变号）的任意一批完整轨道 $A$，可以跨越 $[L^2,4L^2)$ 内任意平方半径，设 $W(A)=\sum_{s\in A}|s|_2^{-1}$。存在一个对所有批次共用的 $\eta_R\to0$，使
$$
 E(A)\le\eta_R W(A),\qquad
 \left|S_{\rm near}(A)+\tfrac23 A_c\lambda_H\ell_B\mathcal C_R W(A)\right|
 +\left|S_{\rm far}(A)-2 A_c\lambda_H\ell_B\mathcal C_R W(A)\right|
 \le \eta_R W(A).                                                   \tag{2}
$$
后两项对每个普通腿 $H$ 和差腿 $L_B$ 的基本分裂分别成立。第一式直接用 (1)，甚至允许非对称的 $A$。再看[完整球面展开 (2)](thin-spherical-shell.md)：对半径 $r$ 的每一条立方轨道 $O$，已有 $\sum_{s\in O}s_q^2=r^2|O|/3$，且 $O$ 在纵向反射下闭合。逐角一致的普通腿和差腿渐近、上窗一次展开的余差均可逐点取绝对值。因此该计算在每一条轨道上分别成立，单轨道误差至多 $o(1)|O|/r$，累加即得 (2)。这给指定整数球面上的相对误差，即使该面的格点数远高于平均也成立。

取 $b_R\to\infty$ 使 $b_R\eta_R\to0$ 且 $b_R=o(L)$。将轨道按平方半径排序，在每个半径内任选固定次序，依次累加磁权，首次达到 $b_R$ 时结束一段。每个轨道不超过 $48$ 点，单次越界至多 $48/L$。末尾不足一段时并入前段。故整个环被划成 $\asymp L^2/b_R$ 个互不相交的真实格点集，每段有 $b_R\le W\le 2b_R+O(1/L)$，至多两个端球面被分开，内部所有球面都完整。没有舍去任何方向或半径。每段上六点全连通补回四次的全部原分裂，八点全连通补回六次的三组分裂，逐锚逐端的绝对误差一致为 $o(1)$；按[原系数符号](moving-source-line.md)，每段四次净分裂为 $-\Theta(b_R)$，六次三组分别为 $+\Theta(b_R)$。

如要求两端球面也必须完整，可以覆盖 $1-O(1/b_R)$ 的环磁权。令 $W_n=r_3(n)/\sqrt n$，先隔开所有 $W_n>b_R$ 的球面。因[等径格点对界 (4)](thin-spherical-shell.md)给 $\sum_n W_n^2\le C L^2$，这些球面的合计权至多 $CL^2/b_R$，个数至多 $CL^2/b_R^2$。在剩下的每个连续区段中照同一阈值逐个整数半径累加；每段尾部不足阈值至多损失 $b_R$。总损失仍为 $O(L^2/b_R)$，而整环权 $\asymp L^2$。留下的各段由连续的完整球面构成，均有 $W\in[b_R,2b_R]$ 并满足同一绝对精度。先前按平方半径等长分段的正比例结论没有给出如此覆盖率；这里各段的径向长度依实际格磁质量变化。

在弱分支，(1) 在任何定比宏观环上仍给 $E(A)\le C |A|a_R\sqrt{\epsilon(c_\rho R)}$。因而在该环中任意预定位置的实心立方体，只要其体积为 $O(b_R/a_R)$ 且 $b_R\sqrt{\epsilon(c_\rho R)}\to0$，也有绝对 $o(1)$。在足够小的固定外半径内，原正接触记录还给这种立方体一个独立的检验。对每个 $s$，将差腿接到 $z$ 的那种放置有 $\sum_{y,z}\omega_{yz}D(z-y+s)=2\mathcal C_R+O(\rho+R^{-1})\ge c$，由原上窗平移及带缓冲的磁梯度包络得到。$G(s)\asymp_\rho a_R$ 由记录上的 MMS 比较给出。故这一放置在每格都有 $-\Theta_\rho(a_R)$ 的十组四次净分裂和各 $+\Theta_\rho(a_R)$ 的三类六次分裂，适用于所有角方向：普通腿对 $q$ 反射不变，含 $d$ 的磁腿接在始终同侧的 $z$；原权下的逐放置比较见[四次式 (1b) 的证明](mesoscopic-bulk-coefficient.md)和[六次式 (1)–(2)](reflected-ursell-response.md)。在 $s_q\le0$ 的整个外向半环，近放置与远放置同号（$s_q=0$ 时近放置为零），两个放置的绝对上盖又都是每格 $C_\rho a_R$。于是该半环内任意 $|A|\asymp b_R/a_R$ 的位移集在两分支均有上述 $\mp\Theta_\rho(b_R)$ 的**完整**原分裂与绝对 $o(1)$ 的本族余项。式 (2) 的库仑系数只在正分支使用。即使在该分支，整环所有段的误差直接累加也只得 $O(\eta_R L^2)$；不同段之间以及环外的带符号阶一匹配仍待估计。
