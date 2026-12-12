# 热核宽度两侧的法向壳

本端 Lacia，条件证明。沿用 [五分之六阶法向壳](shell.md)、03 [纵向积分](../../20261211-ising-c4-03-even-channel/seam/mellin.md)、[反向零旋转合格](../../20261211-ising-c4-03-even-channel/seam/cell.md)、[双侧有界逼近](../../20261211-ising-c4-03-even-channel/seam/pair.md)、[高矩中的能带求和](../../20261211-ising-c4-03-even-channel/segment/gevrey.md)以及所列候选上游。本页只用一条实际切线的单位对数轨道窗，$x=A\Omega=A'\Omega$ 为一枚原点推进 Gaussian 测试或同侧有限复张成，$A$ 在右楔，$A'$ 在对楔。$R_x=A'-A$。反侧用楔反射。常数可依赖 $x$，不对输入单位球取上确界。

## 壳估计

写 $\Lambda=b\rho$ 为完整光向动量测度，$H_f=\Lambda(f)$，$\mathbb E_x$ 表 $x$ 的交换谱积分，$\omega(y)=(1+y^2)^{-1}$。固定
$$
       1/3<\alpha<2/3,\qquad d>2,\qquad
             \theta=3d+(1+d)(1-\alpha).
$$
在 $t\ge0$ 定义
$$
 \begin{split}
 F_s(\lambda;w)
    &=\mathbb E_x\sum_{i\in\mathbb Z}\omega(ir-w)
                 \min\big(\Lambda([ir,(i+1)r)),\lambda r\big),
                                    \qquad r=e^{-s},\\
 U(t)&=\sup_{s\ge t,\ \lambda>0,\ w\in\mathbb R}
                            \lambda^{-\alpha}F_s(\lambda;w).
 \end{split}                                                         \tag{1}
$$
有 $F_s\lesssim_x\min(1,\lambda)$，从而 $U$ 有限。取标准 Gaussian 密度 $h$，令
$$
  A_y=H_{h'((y-\,\cdot\,)/r)},\qquad K=\sqrt{2a},\qquad
 \|v\|_w^2=\int\omega(y-w)\|v_y\|^2dy .
$$
对任意固定 $B,D\ge1$ 存在 $C_0,C$，使得以下结论成立。令 $n\ge1$ 为整数，$s\ge t+C_0 n$，且 $|\log(Sr^{3/2})|\le B n$。则
$$
 \boxed{\quad
   \|\mathbf1_{\{S\le K\le2S\}} A_y x\|_w
     \le C r^{-(1+3\alpha)/2} S^{-1-\alpha}
                         \big(n^\theta\sqrt{U(t)}+e^{-Dn}\big).
       \quad}                                                       \tag{2}
$$
相同的 $x$ 出现在 (1) 和 (2)。这点用于[密度迭代](density.md)。证明把纵窗的横向尺度 $\sigma$ 与热核宽度 $r$ 比较。$\sigma\le r$ 时用反向零旋转加平方，$\sigma>r$ 时用横窗的一次范数。这两侧的可和条件恰给 $\alpha$ 的开区间。

## 改在正频率分割

取 $P\ge2$，$\delta=P^{-3}$，$E=\mathbf1_{\{1\le\delta a\le2\}}$。在 $z>0$ 取
$$
        G(z)=c_d\exp(-z^{1/d}-z^{-1/d}),\qquad
                  \int_0^\infty G(z)\frac{dz}{z}=1.
$$
在右楔用 $\widehat\eta(\xi)=G(\xi)$ 的下半平面边值和 $\widehat\phi(\xi)=iG(\xi)/\xi$ 的上半平面边值，Fourier 用正相位。另一楔交换两种半平面，正频率上的值不变。由 [03 高矩稿 (5)–(6)](../../20261211-ising-c4-03-even-channel/segment/gevrey.md#两种平坦窗) 的圆盘估计及半圆积分，$\eta,\phi$ 分别支在闭负、闭正半轴，原点平坦，两尾及各固定阶导数有 $C_j\exp(-c_j |v|^{1/(1+d)})$ 上盖。乘 $\xi^{-1}$ 在零点由 $G$ 的平坦性支付，在圆盘估计中也一样。

对支在固定宽度平移窗、$\|f''\|_2\le1$ 的光滑 $f$，先要求各固定阶导数至多是 $P$ 的固定幂。记 $g=f''$，$l=L/P$，
$$
  J_L(g)=P^{-1/2}\int
         \eta(u/\delta)\phi(v/L)g(z)T_{yy}(u,v,z)\Omega\,du\,dv\,dz .
$$
则有
$$
 \begin{split}
   P^{5/2}\|E H_f x\|
     &\le C_x P^{-1/8}+
          C\int_{l\ge P^{-3/2}}\|E R_x J_L(g)\|\frac{dl}{l},\\
   \|J_L(g)\|&\le C l^{-1/4}\|g\|_2 .
 \end{split}                                                         \tag{3}
$$
说明所换的法向窗。用[纵向积分稿 (4)](../../20261211-ising-c4-03-even-channel/seam/mellin.md#壳的平均)取 $\epsilon=\delta$，乘 $P^{1/4}$，保留其 $\Pi=\mathbf1_{\{b\le P^{1/32}\}}$。先以该稿的紧支窗 $\rho_0$ 代 $\eta$，相应波记 $J_L^0$。在 $b>0$ 有
$\int L\widehat\phi(bL)\,dL/L=i/b$，故积分仍给半轴窗。按该稿 (2) 的证明，$J_L^0,J_L$ 均有 (3) 第二行，另有 $(1+b)^{-2}$ 加权后的 $C P^{1/4}L\|g\|_2$ 上盖。用 $\Pi$ 的损失 $O(P^{1/16})$ 即可去掉 $L<P^{-1/2}$，费用 $O_x(P^{-3/16})$。无真空项及非真空零射线项。若 $f$ 已有上述导数控制，直接用该稿 (4) 前的[法向分部](modulation.md#两次法向分部)，不需额外横向卷积。

取 $\chi$ 光滑紧支于正轴、在 $[1,2]$ 为一，$m=\chi\widehat{\rho_0}/G$。有
$\chi(\delta a)J_L^0=m(\delta a)J_L$。把 $\chi(\delta a)$ 从 $E$ 送过 $R_x$，再将 $m(\delta a)$ 反送，每次误差至多 $C_x\delta l^{-1/4}$，因为 $[a,R_x]$ 有界。按 $dl/l$ 积分仅付 $O_x(P^{-3+3/8})$。这就可在 $E$ 上使用 $J_L$，取范数去掉右边的 $\Pi$。左边的 $1-\Pi$ 项由 $x$ 在 $b$ 的各阶图上支付，得 (3)。全部中心平移沿用[平移稿](shell.md#平移频带的一致性)。

## 单格的谱截断

置 $\sigma=\sqrt{\delta L}=P^{-1}\sqrt l$。先在缩放后的单位上取
$$
    v=T_{yy}(\eta\phi H)\Omega,\qquad
               \operatorname{supp} H\subset[-2,2],\quad\|H\|_1\le1 .
$$
以下也允许 $v$ 换为 $Nv$，这时先要求 $\|H'\|_1\le1$，$N$ 是反向零旋转。按 [03 横格稿 (3)](../../20261211-ising-c4-03-even-channel/seam/cell.md#单格估计和格数)，$Nv$ 的窗涉及 $z\partial_u$ 和 $v_{\rm long}\partial_z$ 及固定的指标变换。后者的横导数就作用在 $H$ 上，不另花能量。因 $a,b\ge0$，在真空波上可把整份窗换为对楔的两种边值，$Nv$ 亦然。

对任意 $D_1\ge1$ 取 $m\ge1$ 整数。令 $Q=C_{D_1} m^{1+d}$。右楔先将 $-u,v_{\rm long}$ 截在 $[0,2Q]$，在 $[0,Q]$ 保留，取固定 Gevrey 二阶截断的缩放。边界零处仍平坦，若要紧含在楔内，可再截掉 $[0,arepsilon]$ 并令 $\varepsilon\downarrow0$。后一个截断只用于从属性逼近，计算高矩时直接保留平坦端点。由两端的真空上盖，截去无穷端的误差至多 $C_{D_1}e^{-2D_1m}$。左楔不需截紧盒。

写 $T_0$ 为以上一侧涂抹在平移光滑域的闭包。对所有整数 $j\ge1$ 有
$$
                 \||T_0|^j\Omega\|\le C^{1+j}(j!)^{3d}.             \tag{4}
$$
具体地，按 [03 高矩稿 (9)–(11)](../../20261211-ising-c4-03-even-channel/segment/gevrey.md#高矩中共享能带损失)，窗的通常时间导数的 $L^1$ 范数至多 $C^{k+1} k!^d$。乘固定的坐标幂或取固定阶导数仍有这个形式。截去无穷端的各阶界带额外的 $C\exp(-c Q^{1/(1+d)})$，由该稿 (9) 先优化一次空间权及 Leibniz 即得。因而第 $i,h$ 通常时间单位能带间的矩阵范数至多
$C(1+i+h)^3\exp(-c|i-h|^{1/d})$。在 $j$ 份的积中从真空起步，把能带差记作 $u_i$。每份的多项式至多 $C(1+\sum|u_i|)^3$，而 $(\sum|u_i|)^{1/d}\le\sum|u_i|^{1/d}$。用半份指数支付所有多项式至多 $C^j(j!)^{3d}$，其余指数可按能带差独立求和。取 $j$ 偶数时交替用形式伴随与原涂抹，奇数由谱插值给出 (4)。闭图和分片从属性沿用[双侧稿的分片论证](../../20261211-ising-c4-03-even-channel/seam/pair.md#不微分横向振幅的图界)，零端由内截断在各固定能量图逼近即可。

在 $C_{D_1}m^{3d}$ 作右谱截断，(4) 给真空误差至多 $C_{D_1}e^{-D_1m}$，两份代表的算子范数均至多 $C_{D_1}m^{3d}$。对于几何分离，在右楔用[薄剖面稿 (3)](../../20261211-ising-c4-03-even-channel/seam/barrier.md#把一枚紧集放在变形楔的类空补)取法向位移 $-4Q$、平台高和半宽均为 $C Q$。代入时支撑只需 $-u,v_{\rm long}\le2Q$，并不要求远离零端的统一正下界。从属性可分两次证明。取稍大的开盒，允许跨过零端，几何分离因有余量而仍成立。用上述闭图论证得到对盒代数的从属。另对楔从属，用对楔元先向对楔内微移再作平移磨光，按 [03 高矩波包的从属性](../../20261211-ising-c4-03-even-channel/segment/packet.md) 传到全楔。故同一右谱截断同时具有两份所需对易。记 $U_c$ 为回原单位并移到中心 $c$ 的酉，记
$$
 d_x(c;t,h)=\mathbb E_x\min(1,t\Lambda([c-h,c+h])) .
$$
代入[薄剖面稿 (4)](../../20261211-ising-c4-03-even-channel/seam/barrier.md#两侧分别逼近)，得
$$
 \|R_x U_c v\|\le C_{x,D_1}\left[
   e^{-D_1m}+m^{3d}\left(Q\delta+
                \sqrt{d_x(c;C Q L,C Q\sigma)}\right)\right].
                                                                     \tag{5}
$$
整个论证只在该式的位移误差中用 $x$ 的光向动量分布。

## 固定宽度窗内合格

在 (3) 取
$$
 f_y(z)=r^{3/2}\zeta(z-y)h'((y-z)/r),\qquad g_y=f_y'' ,
$$
$\zeta$ 为固定实光滑截断，支在 $[-2,2]$，在 $[-1,1]$ 为一。固定常数倍规范不影响以下上盖。去掉 $\zeta$ 的误差在 $H_{f_y}x$ 中由 $\|bx\|$ 乘 Gaussian 尾控制。取 $S=\sqrt2 P^{3/2}$，则 $|\log(Pr)|\le Bn+1$，$\log P\ge s-Bn-1$。取 $J$ 充分大，稍后固定，$C_0$ 允许在 $J$ 后取大。先看
$$
                     P^{-3/2}\le l\le e^{Jn}\le P^{1/20}.
$$
可先排除 $|y|>P^{2/3}$，此处 $\|R_x J_L(g_y)\|=O_{x,M}(P^{-M})$，任意固定 $M$。确实按[横格稿的无穷远横窗](../../20261211-ising-c4-03-even-channel/seam/cell.md#移到无穷远的横窗)，取 $H_0=P^{1/48}$，在两个半轴坐标上截到 $[1/(2H_0),2H_0]$。去掉部分在每个固定能量图上的误差为任意逆幂，因 $\eta,\phi$ 是平坦的 Schwartz 窗，原单位的时间导数和体积只花 $P$ 的固定幂。原测试的实推进参数截到 $|\tau|\le\log H_0$ 亦只损失任意逆幂，且 $H_0^2(1+L)=o(P^{4/3})$，于是所用类空分离和对易仍成立。

用光滑单位分割将 $g_y$ 在 $c_i=y+i\sigma$ 周围拆成 $g_i$，支在 $|z-c_i|\le2\sigma$。写
$$
 H_i(z)=\frac{\sqrt\sigma}{e_i}g_i(c_i+\sigma z),
          \qquad J_L(g_i)=e_i l^{-1/4}U_{c_i}v_i ,
$$
其中 $v_i$ 是以 $H_i$ 作横窗的前节真空波，略去零项。分成两种情形。

若 $\sigma\le r$，从 $|g_y^{(j)}(z)|\le C_M r^{-1/2-j}(1+|z-y|/r)^{-M}$，$j=0,1$，可取
$e_i=C(\sigma/r)^{1/2}(1+|i|\sigma/r)^{-3}$，使 $\|H_i\|_1+\|H_i'\|_1\le1$，且 $\sum_i e_i^2\le C$。用[横格稿 (3)–(4)](../../20261211-ising-c4-03-even-channel/seam/cell.md#单格估计和格数)的 $N/a$ 加平方。具体地，令 $v_i'=E R_x J_L(g_i)$，则
$$
 \begin{split}
    \|\textstyle\sum_i v_i'\|^2
         &\le C\sum_i\big(\|v_i'\|^2+
                 \sigma^{-2}\|(N/a-c_i)v_i'\|^2\big),\\
   \sigma^{-1}\|(N/a-c_i)v_i'\|
         &\le e_i l^{-1/4}\left[
           \|R_x U_{c_i}Nv_i\|+C_x P^{2/3}\delta/\sigma\right].
 \end{split}                                                        \tag{6}
$$
后一行由 $[N,R_x],[a,R_x]$ 的有界性给出，$N/a$ 只在 $E$ 后读取。$Nv_i$ 在新单位求导。可将 (5) 同时用于两行的波，$m^{3d}$ 不变。

若 $\sigma>r$，取 $e_i=\sigma^{-1/2}\|g_i\|_1$，则 $\|H_i\|_1\le1$。由 $\|g_y\|_1\le C\sqrt r$ 得 $\sum_i e_i\le C\sqrt{r/\sigma}$。直接用三角不等式及 (5)，无需 $Nv_i$。这时 $e_i$ 只取决于 $i,r,\sigma$，因整份分割随 $y$ 同步平移。

记 $z_*=\sigma/r$。在 $e^{-Jn}\le l\le e^{Jn}$ 用 $m=n$，取 $C_0$ 大到 $C Q\sigma\le e^{-t}$。由 (1) 及[区间积分比较 (9)](../../20261211-ising-c4-03-even-channel/seam/dilute.md#换成实际区间)，对任意 $t_1>0$、$0<r_1\le e^{-t}$，
$$
     \int\omega(y-w)d_x(y;t_1,r_1)\,dy
                    \le C U(t)(t_1r_1)^{1-\alpha}.                  \tag{7}
$$
事实上用半宽 $r_1$ 的相邻固定格数并在 (1) 取 $\lambda=(t_1r_1)^{-1}$ 即可。$y$ 换成 $c_i$ 只须把 $w$ 换成 $w+i\sigma$，上盖不变。将 (5) 代入两种合格法，$\|E R_x J_L(g_y)\|_w$ 至多为
$$
 C_{x,D_1} l^{-1/4}\min(1,z_*^{-1/2})
  \left[
     n^\theta l^{3(1-\alpha)/4}\sqrt{U(t)}
      + e^{-D_1 n}+n^{3d} Q\delta+P^{2/3}\delta/\sigma
  \right]+ O_{x,M}(P^{-M}).                                         \tag{8}
$$
最后一项在 $\sigma>r$ 时可省。因为 $L\sigma=l^{3/2}$，取平方根后 $(Q^2 L\sigma)^{(1-\alpha)/2}$ 只多花 $Q^{1-\alpha}$，故得所写 $\theta$。

## 对纵宽积分

在 $P^{-3/2}\le l<e^{-Jn}$ 已有 $\sigma\le r$，只要 $J>2B+2$。取 $m=\lceil|\log l|\rceil$。用 $d_x(c;t_1,r_1)\le C_x t_1r_1$，这是 $k\sqrt b x$ 的一维 Sobolev 界，见[法向图估计](shell.md#只按二次范数付一阶图)。此处只用其固定常数，不迭代 $kx$ 的格估计。在 (5)、(6) 中，除位移和交换子误差，所得上盖为
$$
       C_{x,D_1}\big(l^{D_1-1/4}
             +(1+|\log l|)^{4d+1}l^{1/2}\big).
$$
其 $dl/l$ 积分至多 $C_{x,D_1}e^{-Jn/3}$。两种误差合并 (8) 在内，费用至多
$$
     C_{x,D_1}(1+\log P)^{4d+1}P^{-3+3/8}
        +C_x\int_{P^{-3/2}}^\infty P^{-4/3}l^{-3/4}\frac{dl}{l}
                        =O_{x,D_1}(P^{-1/6}).
$$
在 $l>e^{Jn}$ 用 (3) 第二行即付 $O(e^{-Jn/4})$。

中段在 (8) 的第一项用 $l=(Pr)^2 z_*^2$，有
$$
   \int_0^\infty l^{(2-3\alpha)/4}
           \min(1,z_*^{-1/2})\,\frac{dl}{l}
       = C_\alpha (Pr)^{(2-3\alpha)/2}.                              \tag{9}
$$
两端可积分别要求 $\alpha<2/3$ 和 $\alpha>1/3$。在 (8) 的指数误差付 $C_{x,D_1}e^{-(D_1-J/4)n}$。先取 $J>8(D+B+2)$，再取 $D_1>J+D+B+2$，最后增大 $C_0$。以上全部余项连同 (3) 中的 $P^{-1/8}$，都至多为 $C_{x,D_1}(Pr)^{(2-3\alpha)/2} e^{-Dn}$。因此
$$
 P^{5/2}r^{3/2}\|E A_y x\|_w
       \le C_x(Pr)^{(2-3\alpha)/2}
                        \big(n^\theta\sqrt{U(t)}+e^{-Dn}\big).
$$
去掉紧截断的 Gaussian 尾也小于该余项。由 $S=\sqrt2P^{3/2}$ 并合并两枚相邻 $a$ 壳，得 (2)。

本页证明中的中心 $w$ 还可在单位轨道窗上逐标签可测地变动。此时 (1) 和 (2) 同时采用这一版本。先在标签 $t'$ 将积分自变量改为 $y-w(t')$，所有横窗都随 $w(t')$ 搬动。左右楔和能量截断保持原样，$N/a$ 的合格逐标签进行。近中心与远中心按 $|y|\le P^{2/3}$ 逐标签拆开，远中心上盖保留同一绝对常数，(7) 只把准许的 $w(t')$ 换成 $w(t')+i\sigma$。这里的真空壳上盖来自 [03 纵向积分稿 (2)](../../20261211-ising-c4-03-even-channel/seam/mellin.md#截掉原点和无穷远的费用) 的逐标签质量累积界，横移只乘 Fourier 相位。没有采用轨道平均后才成立的质量密度作逐点控制。
