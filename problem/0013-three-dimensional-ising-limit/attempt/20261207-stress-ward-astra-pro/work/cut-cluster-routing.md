# 整张单位切面上两种不交簇配向的带符号通量

取[原磁窗、格距与切口](flat-flux-calibration.md)。上磁端为 $y$，下磁端为 $z$，$z_q<y_q$，$q=e_1,n=e_3$。令 $x=(j,p)$ 为切面格点，$x^-,x^+$ 为相邻的下、上层。两条面对角按下、上顺序为 $(x^-,(x+q)^+)$ 与 $((x+q)^-,x^+)$，符号记为 $+,-$。记 $\omega_{yz}=R f(z/R)g(y/R)/A_R^2$，$A_R^2=R^3\chi_R$，$a_R=\chi_R/R^3,\ \delta_R=Ra_R$，$\gamma=\sinh(2\beta_c)/4$。

对其中任一面对角 $(b,c)$，用两个独立副本的重叠符号和条件 FK 簇。$P_1$ 是 $b,z$ 同簇、$c,y$ 同另一簇且两簇重叠符号相反的概率，$P_2$ 交换 $y,z$。设 $g_1=G(b-z)G(c-y),\ g_2=G(b-y)G(c-z),\ d=g_1-g_2$。原有限自由盒中的两个恒等式及其穷尽为
$$
 C=\operatorname{Cov}(\sigma_b\sigma_c,\sigma_y\sigma_z)=2(P_1+P_2),\qquad d=2(P_1-P_2).
$$
[两条不交重叠簇的原权及随机流表达 (1)–(2)](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-stress-renormalization/work/disjoint-arm-shear.md)

对每行先取两个面对角的差，最后沿 $p$ 穷尽。以 $N=\gamma\sum\omega(C_+-C_-)$ 为原单位切面读数，定义
$$
 J=\gamma\sum\omega(d_+-d_-),\qquad L_i=4\gamma\sum\omega(P_{+,i}-P_{-,i}).
$$
求和含所有 $x,y,z$。有 $L_1=N+J,\ L_2=N-J$。下文证明，沿[两点有轴向落差的非零接触尺度](reflected-split.md)，
$$
 J\asymp\chi_R/R,\qquad L_1=J+O((\chi_R/R)\epsilon(cR)),\qquad
 L_2=-J+O((\chi_R/R)\epsilon(cR)).                                  \tag{1}
$$
这里 $\epsilon$ 是[近根避让输入及其整面界](cut-avoidance-bound.md)。因 $\chi_R/R\gtrsim R^{1/3}$，在该输入下两个指定连接的有向读数分别趋于正、负无穷。$J$ 的符号和下界独立于避让输入。式 (1) 比较的是同一配向在正、负面对角之间的差。每份原概率先按上述有限区间作差即可，无须给单张面对角的概率面积积分单独赋值。

## 每行的反射和轴向落差

对固定 $p,y,z$，令 $Z^\pm(j)=G((j,p)^\pm-z)$，$Y^\pm(j)=G((j,p)^\pm-y)$。对 $Z,Y$ 写
$$
 D(Z,Y)=\sum_j[Z(j)Y(j+1)-Z(j+1)Y(j)].
$$
记 $U=D(Z^-,Y^+),\ V=D(Z^+,Y^-)$。$d_+-d_-$ 的行和是 $U+V$，而原 Wick 交叉配对的行和是 $U-V$。每个 $D$ 都有精确的单边求和式
$$
 \sum_{t\ge1}[Z(y_q-t)-Z(y_q+t)]
                   [Y(y_q-t+1)-Y(y_q-t-1)]\ \ge0.                     \tag{2}
$$
先把一步移到 $Y$，再绕 $y_q$ 镜射。两括号均比较相同奇偶的轴坐标，第一个因 $z_q<y_q$ 非负，第二个因 $Y$ 的镜中心在 $y_q$ 非负。这里用的是原格点的坐标反射单调性。法向及另一切向位置可以任意不同。换元端点由两点衰减消失。

写 $Q(k)=G(kq)$。取 $R=N_0+2$，其中 $Q(N_0)-Q(2N_0)\ge c a_R$。可把磁端限制在各自窗中心的小固定盒内，使 $|(y_q-z_q)/R-1.5|<0.02$，其余第二坐标小于 $0.01R$，两端至两壁层的法向距离均小于 $0.06R$。该两盒在原磁窗下总权至少为 $cR^7/A_R^2$。取 $|p|\le0.01R$，$0.65R\le t\le2.25R$。第一个括号左项至 $z$ 的一范数小于 $N_0$，右项的无穷范数大于 $2N_0$。由 MMS 夹在轴向值之间，它至少为 $Q(N_0)-Q(2N_0)$。第二个括号沿这段 $t$ 求和后只留下各两枚端值。同样的范数比较给至少 $2[Q(N_0)-Q(2N_0)]$；舍入常数由固定严格余量吸收。因此同一格行上，$U,V$ 在这批真实磁端的读数分别至少为 $c a_R^2$。其余所有端点对由 (2) 同号。带回 $\gamma\omega$，得到 $J(p)\ge c\delta_R$。

相反方向，对所有 $p$ 有 $0\le J(p)\le C\delta_R(1+|p|/R)^{-2}$。在 $O(R)$ 距离用 $G\le Ca_R,\ |\nabla_qG|\le Ca_R/R$，远处距离 $l$ 用 $G\le C\delta_R/l,\ |\nabla_q G|\le C\delta_R/l^2$。在中心差分表达上沿 $j$ 绝对求和即可。[原格点梯度、滑动红外界及其切面远尾](flat-flux-exhaustion.md) 求和 $p$ 得 (1) 中 $J$ 的双边界；$N$ 的界正是[整线估计 (1)–(2)](cut-avoidance-bound.md)。由此每行的真实概率差均有上面的穷尽极限，所得行读数还对 $p$ 绝对可和。

## 保留整条纵线的增长条带

在 $\Gamma_w=\{(j,p):j\in\mathbb Z,\ |p|\le w\}$ 上仍使用原两磁窗。由 (2) 及同一整线避让界，在 $0\le w\le0.01R$ 时有
$$
 c(2w+1)\delta_R\le J(\Gamma_w)\le C(2w+1)\delta_R,\qquad
 |N(\Gamma_w)|\le C(2w+1)\delta_R\epsilon(cR).                       \tag{3}
$$
整线两面对角的原和与横向插入 $T_n$ 的和相等，其端点协方差在无穷处消失，见[行端点恒等式 (1)](remote-cut-ray.md)。因 $R\delta_R\to\infty,\ \delta_R=O(1)$，可选 $h_R\to\infty$，使 $h_R=o(R\delta_R),\ h_R\epsilon(cR)\to0$。取 $w=\lceil h_R/\delta_R\rceil$。两种真实连接在这块穿过整个磁端投影区并延至两侧无穷的条带上，读数分别为 $+J(\Gamma_w)+o(1)$ 与 $-J(\Gamma_w)+o(1)$，且 $J(\Gamma_w)\asymp h_R$。

整个平面上，达到固定接触需要 $rL_2=\mathcal C_R-rJ+o(1)$，等价地 $r(L_1+L_2)=2\mathcal C_R+o(1)$。式 (2) 已用原两点给出可直接计算的 $J$。式 (3) 限定了条带外的任务，但 (1) 在整面留下的绝对误差仍可能超过常数。

## 较小配向在幂律两点切线上的整面系数

每个面对角现在单独选较轻的连接。由开关恒等式，仍有 $C=|d|+4\min(P_1,P_2)$。用 $J_{\rm abs}=\gamma\sum\omega(|d_+|-|d_-|)$，并令 $L_{\min}=N-J_{\rm abs}$。这个选择会随面元和实际磁端而变，故 (2) 无法直接对它定号。以下额外假定，所取真实子列在分离点上的盒单位两点切线是 $K(X)=c_*|X|^{-p_0}$，$p_0>0,c_*>0$，并采用其[分离格差极限 (3)](https://github.com/TheorySwampland/ising-model-cache/blob/bab77164816a545e8ff8b47089768de46764065a/research/critical-3d-ising-stress-renormalization/work/paired-current-shear.md)。这包括[正经典留数的库内分支](fixed-shift-spectrum.md)。把极限切面平移为 $X_n=0$，$Y,Z$ 是真实上、下端的宏观坐标。令 $K_y=K(X-Y),\ K_z=K(X-Z)$，$D=\nabla_X\log K_y-\nabla_X\log K_z$。则
$$
 \frac{J_{\rm abs}}{\chi_R/R}\longrightarrow
 j_{\min}=\gamma\int g(Y)f(Z)\,dY\,dZ\int_{X_n=0} K_yK_z
       (|D_n+D_q|-|D_n-D_q|)\,d^2X>0.                                \tag{4}
$$
确实，每枚面对角的 $R d_\pm/a_R^2$ 在紧集一致趋于 $K_y K_z(D_n\pm D_q)$。取绝对值保持收敛。距原点 $l\gg R$ 的每个格点，两种 $|d_\pm|$ 均至多 $C\delta_R^2/l^3$，因为同一条对角上的一次格差已可从两个乘积中提出。乘磁窗权并除以 $\chi_R/R$ 后，半径 $MR$ 之外的总尾至多 $C/M$。故完整切面上得到 (4) 的积分。

严格号可以逐对端点、逐条切向纵线证明。固定 $X_2$，在该线上取到 $Y,Z$ 等距的唯一一点 $x_0$，公共距离为 $k>0$。用 $t=X_q-x_0,\ y'=Y_q-x_0,\ z'=Z_q-x_0$，写 $A=t^2-2y't+k^2,\ B=t^2-2z't+k^2$ 为至两端的距离平方。两磁端至切面的深度为 $h_y,h_z>0$。直接求导得
$$
 D_n=p_0(h_y/A+h_z/B)>0,\qquad D_q=p_0(y'-z')(k^2-t^2)/(AB).
$$
在 $0<|t|<k$ 作反演 $t'=k^2/t$，写 $\lambda=k/|t|$。$A,B$ 各乘 $\lambda^2$，$(D_n,D_q)$ 变为 $\lambda^{-2}(D_n,-D_q)$，而 $|dt'|=\lambda^2 |dt|$。于是外段折回内段后，整行等于内段积分，原被积函数多乘因子 $1-(|t|/k)^{2p_0}$。因 $y'>z'$，内段的 $D_q>0$，$|D_n+D_q|-|D_n-D_q|=2\min(D_n,D_q)>0$。全行严格正，继而原非负磁窗积分也严格正。这给出了 (4) 的符号。

因此在这条分支上，$L_{\min}/(\chi_R/R)\to-j_{\min}$。即使每处只取较小的那种真实连接，整张切面仍要支付一个确定的负系数。这一极限用 $N=o(\chi_R/R)$；对一般非齐次磁切线，前两节仍给指定配向的双边界，(4) 的反演定号需要幂律。
