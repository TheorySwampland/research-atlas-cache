# 把双法向导数的一端做成二次向量

**范围。** 固定一条实际归一磁切线，轴距一磁二点为一。用 [03 混合分部积分](../../20261211-ising-c4-03-even-channel/boundary.md) 和[两端稿的单位](../../20261211-ising-c4-03-even-channel/plane/chain.md)，另用 [05 局部块 (1)](../../20261211-ising-c4-05/energy/block.md)、[近端通量 (1)–(2)](../../20261211-ising-c4-05/energy/profile.md)、[分离二阶型 (1)](../../20261211-ising-c4-05/energy/second.md)、[两点核](../../20261211-ising-c4-05/energy/kernel.md)及下文所列输入。均沿用候选状态。这里的算子作用在原始面磁窗的对偶配对上，只在离开对角的位置先使用法向通量。

## 环带

写 $K(r)=g(r)^2$ 为真实磁二点，$1/2<\alpha\le\beta<3/4$ 为[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)的两端。$A_\epsilon^x$ 是水平位置 $x$、高度 $\epsilon/2$、半径 $\epsilon/16$ 内的光滑径向概率磁窗除以 $g(\epsilon)$。按 [03 点标记](../../20261211-ising-c4-03-even-channel/mark.md)取 $H_x=A_1^x$ 和
$$
 w_\epsilon(x)=\Gamma_\xi(A_\epsilon^x,H_x),\quad
 D_yF=\lim_{\epsilon\downarrow0}\Gamma_\xi(A_\epsilon^y,F)/w_\epsilon(y).
$$
$\xi$ 是真面，$\Gamma_\xi$ 是给定该面后的上半空间协方差。记 $u_F=E[F\mid\xi]$，$L_f=-\mathcal R_3(f)$。取光滑实函数 $q$，支于 $1\le |z|\le4$，$d>0$，置
$$
       q_{d,x}(y)=d^2 q((y-x)/d),\qquad
       Z_{d,\epsilon}(x)
          =\frac{g(\epsilon)}{\epsilon}L_{q_{d,x}}u_{A_\epsilon^x}.
$$
每枚固定正尺度先作预测再用通量，保持 $\epsilon/d$ 充分小。令 $\phi$ 是有界紧支实面窗，下文 $\|\cdot\|_2$ 对随机变量指 $L^2(\pi)$，确定窗的二阶范数取面积。在二次空间有弱极限
$$
 \boxed{\quad
        V_d^q(\phi)=\mathrm{w}\!-\!\lim_{\epsilon\downarrow0}
                    \int \phi(x) Z_{d,\epsilon}(x)\,d^2x .
 \quad}                                                           \tag{1}
$$
存在 $0<\rho<1$，使对一切这样的窗及 $d>0$，
$$
 \boxed{\begin{aligned}
   \|V_d^q(\phi)\|_2
          &\le C_q d\,g(d)\|\phi\|_2,\\
   \|V_d^q(\phi)\|_2
          &\le C_q g(d)\|\phi\|_\infty r^2(d/r)^{\rho/2}
                   &&\text{当 }\operatorname{supp}\phi\subset B_r,\ d\ge r .
 \end{aligned}}                                                    \tag{2}
$$
两式也对极限前向量成立。常数可在切线间统一。只需 $q$ 的固定支撑和 $C^1$ 范数。$x$ 处带标记的单点本身无需有二次极限。

记 $S_n$ 为分离 $n$ 点磁矩，$D_{0j}S_{n+1}$ 表两个不同槽在同一法向各微分一次，槽 $0$ 在 $x$。对 $P=\prod_{j=1}^n \xi(\phi_j)$，$\phi_j$ 光滑紧支，
$$
 \boxed{\quad
  E[V_d^q(\phi)P]
     =\frac12\int \phi(x)\sum_j q_{d,x}(x_j)
          D_{0j} S_{n+1}(x,\mathbf x)
                    \prod_i\phi_i(x_i)\,d^2x\,d\mathbf x .
 \quad}                                                           \tag{3}
$$
此单端公式是[双通量密度 (1)](../../20261211-ising-c4-03-even-channel/plane/score.md)的有向版本，左侧只拿出一枚磁插槽，其余槽不含应力标记。

## 同一小片内的二次估计

由 $X_{[d]}=X(d\,\cdot)/g(d)$ 和[通量的长度换元](../../20261211-ising-c4-05/energy/rank.md)，
$$
          Z_{d,\epsilon}^X(x)
            = g(d)Z_{1,\epsilon/d}^{X_{[d]}}(x/d).
$$
事实上 $A_\epsilon^x$ 恰按新单位化为相应小窗，$L_{q_{d,x}}$ 化为 $d L_{q_{1,x/d}}$。真面条件化未改变。故先证 $d=1$。缩写 $Z=Z_{1,\epsilon}$，$q_x=q_{1,x}$。各向量是水平平移，固定 $\epsilon$ 时由平移表示强连续，积分可用 Bochner 意义。

当 $0<|x-x'|\le1/8$ 时有
$$
                  E|Z(x)Z(x')|\le C_q |x-x'|^{-\rho}.             \tag{4}
$$
说明为何可以把 [05 近端通量 (2)](../../20261211-ising-c4-05/energy/profile.md) 的平方权改为两个不同的近端振幅。先在原格，长度用对应宏观单位。以 $x$ 为中心取固定小比例 $c$ 的侧顶壁，和 $q_x,q_{x'}$ 的支撑均保持固定正距。用给出此壁及内底面的 $A_\epsilon^x$ 预测，减去最小值，除以振幅 $U_x$，得 $0\le J_x\le1$。于是对上述远区单层偶块和 $T_*$，
$$
             \Gamma_\xi(A_\epsilon^x,T_*)
                          = U_x\Gamma_\xi(J_x,T_*).
$$
另一端同理。每端的半盒可互相重叠，因为这里只用各自单端的等式。$U_x$ 只读内底面，且
$$
                      U_x\le C w_\epsilon(x).
$$
这里 $w_\epsilon$ 可先用同一几何的格磁窗。所用输入是[两段比较 (5)](../../20261211-ising-c4-03-even-channel/mark.md)和 [05 贴壁 (1)](../../20261211-ising-c4-05/wall.md)。将两段的中间半径取固定小常数，大端到中间的振幅有固定正下盖。对窗可逐站比较再以正权积分。

把两份水平应力支撑各分成固定个充分小的片，按[外部权块估计 (1)](../../20261211-ising-c4-05/energy/block.md)在每份上用同一外部权 $W=U_x U_{x'}$。取这些片远小于近磁窗到应力支撑的固定间距，使两半盒均在该估计要求的 $K$ 倍片外。于是对高度 $t$、单格权 $C/t$ 的同类应力块和，
$$
          E[W |\Gamma_\xi(J_x,T_*)|^2]
                         \le C_q t^{2\kappa-2} E W ,
$$
另一端在任意高度 $s$ 也成立。按 $W$ 加权 Cauchy 得两份**原始**协方差绝对值之积的期望至多 $C_q t^{\kappa-1}s^{\kappa-1} E[w_\epsilon(x)w_\epsilon(x')]$。这同样适用于固定小正高度的起始层和带 $\partial_a q_x$ 的守恒积分层。按近端通量稿的单层传递，固定 $\epsilon,t,s$ 先用分离壳有界代表及[整面强收敛](../../20261211-tangent-uniqueness/fk/sharp.md)传递，保留的只有实际条件矩，无须给 $U_x,J_x$ 指定场极限。以分离守恒从起始层积分至零，$t^{\kappa-1},s^{\kappa-1}$ 分别可积，得到
$$
       E|Z(x)Z(x')|\le C_q (g(\epsilon)/\epsilon)^2
                                  E[w_\epsilon(x)w_\epsilon(x')].
$$
由 [03 点标记 (9)](../../20261211-ising-c4-03-even-channel/mark.md) 及[曲线稿 (3)](../../20261211-ising-c4-03-even-channel/curve.md)即得 (4)。用单端原平方估计再作无权 Cauchy 会在 $\epsilon\downarrow0$ 损失一个因子 $\epsilon g(\epsilon)^2$。

## 远隔两片之间

当 $R=|x-x'|$ 充分大时，
$$
                 |E[Z(x)Z(x')]|\le C_q R^{-2p},\qquad p>1 .       \tag{5}
$$
此处只对**先取期望**的量作估计。采用 [05 分离二阶型 (1)](../../20261211-ising-c4-05/energy/second.md)。令 $F=A_\epsilon^x,G=A_\epsilon^{x'}$，$B=A_l^y,C=A_m^z$，$y,z$ 分别在两份权的支撑内。其公式是将
$$
  \kappa_\xi(B,C,F)\kappa_\xi(B,C,G)
       -2\Gamma_\xi(B,C)\Gamma_\xi(B,F)\Gamma_\xi(C,G)             \tag{6}
$$
取均值，乘 $d_2(l)d_2(m)$ 与 $q_x(y)q_{x'}(z)$ 对 $y,z$ 积分，再令 $l,m\downarrow0$。这里 $\kappa_\xi$ 是条件三点截断，$d_2(l)\asymp l^{-3}$。这是该稿用[二点核 (1)](../../20261211-ising-c4-05/energy/kernel.md)的等价有限宽度写法，固定 $\epsilon$ 时两内窗比值在分离紧片上一致收敛，测度积有一致可积性。

对 (6) 先在原格逐底面估计。四个窗的位置两两距离至少为一。各自取上述小半盒预测，条件中心化后绝对值至多对应振幅 $U_B,U_C,U_F,U_G$。给出四份侧顶壁后各盒分隔，故联合矩可用这些预测替换。给定整面后，$\{x,y\}$ 和 $\{x',z\}$ 两簇局部读数的条件协方差，受两上确界之积乘 $C R^{-2p}$ 控制。具体地，在两簇各取半宽 $R/8$ 的互不相交半盒，给定侧顶壁后条件独立。每簇预测振幅按[全记录相对影响 (1)](../../20261211-ising-c4-05/oscillation.md)及[壁臂 (6)](../../20261211-ising-c4-03-even-channel/mark.md) 至多为原上确界乘 $C R^{-p}$，取 $p=1+\kappa$。故三点截断可将近两枚中心化预测的乘积视为一簇，另一枚中心化预测为另一簇。二点 $\Gamma_\xi(B,C)$ 也横跨两簇。于是 (6) 绝对值至多
$$
             C R^{-2p} U_B^2 U_C^2 U_F U_G .
$$
再按[真实相对表 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)将四份固定小半盒内记录分开。为此一开始就将 $c$ 选得充分小。平均由四份单点平均之积乘常数上盖，按 $U\lesssim w$ 和点标记稿 (9) 在传格极限后至多
$$
                 C R^{-2p} l^3m^3(\epsilon/g(\epsilon))^2 .
$$
固定正尺度传递只需实际条件矩及 $\prod E w^j$，如前。故乘回四个定标因子、积分及取极限得 (5)。

## 两个尺度的和

在单位尺度按边长 $1/32$ 的格片分割 $x$ 空间。每片内部 (4) 及核行和给积分向量平方范数 $\le C_q\|\phi{\bf1}_{\rm 片}\|_2^2$。片距有界时两端用该界与 Cauchy，故所有近片只付 $C_q\|\phi\|_2^2$。远片用 (5)，由于 $2p>2$，平面行和有界。恢复单位即得 (2) 首行。若窗支撑半径 $r<d/16$，整个区域直接用 (4) 的尺度换元，得第二行。其余 $r\le d\le16r$ 用首行。

## 弱极限与每一腿的系数

取 $P=\Psi(\xi(\phi_1),\ldots,\xi(\phi_n))$，先用具有有界导数的有界光滑函数。由 [03 混合分部积分 (1)](../../20261211-ising-c4-03-even-channel/boundary.md)，
$$
   E\!\left[P\int\phi(x) Z_{d,\epsilon}(x)\,d^2x\right]
    = E\iint \phi(x)q_{d,x}(y)\nabla_y P\,
       \frac{g(\epsilon)}{\epsilon}D_y A_\epsilon^x\,d^2x M_1(dy).
$$
从多项式到复指数按 Wick 及 $M_1$ 局部质量二次上界逐项绝对收敛，再以 Fourier 反演用紧支光滑函数。下文只须有界指数。$D_y A_\epsilon^x / w_\epsilon(x)$ 在这两端分开的紧集上一致有界并趋于 $k(y,x)$。按 [10 一次标定 (1)](../../20261211-ising-c4-10-replica-coupling/boundary/normal.md) 或镜像差，$(g(\epsilon)/\epsilon)E w_\epsilon(x)\to a_1$，因为两个镜像窗中心相距 $\epsilon$。所以右侧趋于
$$
                 E\iint \phi(x)q_{d,x}(y)\nabla_y P\,
                            k(y,x)M_1(dx)M_1(dy).                 \tag{7}
$$
先取连续位置权，沿子列局部弱收敛，乘积一次一致可积由 $M_1$ 总质量的二阶收敛和 Cauchy 给出。一般 $\phi$ 由 (2) 和[两端稿 (2)](../../20261211-ising-c4-03-even-channel/plane/chain.md)的均值核逼近。

为识别 (7)，取 $\nabla_yP=i\zeta(y)e^{i\xi(\zeta)}$。按两端稿 (1) 与 [03 分离位移 (1)](../../20261211-ising-c4-03-even-channel/plane/score.md)，对角外有
$$
  E[e^{i\xi(\zeta)} k(x,y)M_1(dx)M_1(dy)]
   =\frac12\sum_{n\ge0}\frac{i^n}{n!}
       \int D_{01}S_{n+2}(x,y,\mathbf z)
              \prod_j\zeta(z_j)\,d\mathbf z\,d^2x\,d^2y .
$$
确实先把两边乘 $\zeta(x)\zeta(y)$，分别用同一个 $C(f,g)$ 的二阶链式法则与 $2E[C(f,g)e^{i\xi(\zeta)}]$ 的幂级数，两枚梯度的 $i^2$ 及两腿标号相同。对任意实 $\zeta$，先在给定两片上加一个趋零的实常数窗，略过使零集有正面积的至多可数个常数。由两端稿 (2) 在零源的均值式，两边都对面积绝对连续，故可在几乎处处除去两因子。再用支配收敛及[逐边上盖 (4)](../../20261211-conformal-locality/choice/magnetic/planar.md)和 Wick 送常数至零。此论证只需有界指数，不要求两份 $M_1$ 的乘积有二阶矩。

因此任意弱聚点与全部面指数的配对相同。它们总张，(2) 给整个弱极限 (1)。对指数取多窗 Taylor 系数，左边有二次向量和 Wick，右边有同一逐边上盖，便得 (3)。本页未对支撑跨越对角的 $q$ 直接使用二阶法则。
