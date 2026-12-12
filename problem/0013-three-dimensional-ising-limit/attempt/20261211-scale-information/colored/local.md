# 临界块观测的局部二次响应

ising-c4-04，Lacia。沿用 [多尺度块估计](block.md) 与 [加强版](bound.md) 的全部输入，分别以 B 和 A 引用式号。另用 [t13s 任意有号局部读数的远端磁投影](../../20261211-tangent-uniqueness/higher/signed.md)。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。本页是 [块观测替换](swap.md) 的局部估计。

## 几何和精度

$R\to\infty$。沿用 (B1)–(B2)，$1<\beta<4/3$。各报告的宽度 $k_i\le R$，信号为 $u_i S_i$。在每个二幂区间内仍只有固定数量的不同宽度，但允许一档内的中心任意稠密，计数改成加权版
$$
         \sum_{i:k_i=k,\ x_i\in Q_t(z)} u_i^2
               \le C_0(t/k)^3 e_k^2,\qquad t\ge k .                \tag{1}
$$
$e_k=B_R k^{(3-\beta)/2}g_k$。初始只取有限组，允许各 $u_i$ 同乘 $\sqrt\lambda$，$0\le\lambda\le1$。另可同时读逐站报告 $v_x\sigma_x$ 加标准高斯噪声，$v_x^2\le M/\mathcal C_R$。强度是确定的，仪器噪声相互独立。固定常数 $c_0>0$，所有 $k<c_0R$ 的块有精确零和。假设
$$
            e_R\to0,\qquad
      D_R^2=\sum_{k\le R} e_k^6\mathcal C_R/\mathcal C_k=O(1).
                                                                    \tag{2}
$$
求和仍只计实际宽度，每档一次。固定大常数 $B_*$ 超过 $1+\sqrt M+\sup_R D_R$，置 $d_t=B_*\sqrt{\mathcal C_t/\mathcal C_R}$。所有常数允许依赖这些固定上界。

以 $r$ 为归纳半径时，(B7) 基线增加当前 $Q_r(x)\cap D$ 内的全部站报告。对目标 $\sigma_x$ 同样定义 $H^\sigma_{x,r}$，无报告的全格版本记作 $m^0_{x,r}=E[\sigma_x\mid\sigma_{Q_r(x)^c}]$。在 $r\le c_1 R$、$c_1>0$ 充分小且固定时，(B9) 的加强版成立，$d_t$ 用上面的值，且
$$
 \begin{split}
          \|H^\sigma_{x,r}\|_p&\le C p g_r &&\text{全格或长方体},\\
          \|H^\sigma_{x,r}-m^0_{x,r}\|_p
                      &\le C p^5 g_r E_r &&\text{全格},
        \qquad E_t=e_t+(1+K_2p^{20})d_t .
 \end{split}                                                        \tag{3}
$$
第二行在固定 $p$ 下也允许条件盒换成包含 $Q_{r/2}(x)$、含于 $Q_{2r}(x)$ 的轴向长方体，用同一个条件盒定义 $m^0$。此时只要求 $r$ 再缩小固定倍数。

### 加权版的核对

使用 (B9) 与 (A2) 的 $A'_{kr},b'_{kr},W'_{kr}$。令 $N=\lfloor c_1 R\rfloor$，$p_r=p_0(N/r)^\epsilon$，$100\epsilon<\rho$ 如加强稿。$p_0$ 可取任意充分大的固定数。因 $D_t\le d_t$ 且 $d_N$ 可随 $c_1$ 取得任意小，(A3) 和吸收余项所需的一切小量要求仍成立。$N<c_0 R$，更宽的报告只在 (B18) 用到，无须零和。

(B10)、(A4)、(B16)–(B21) 中的加权行均用实际 $u_i^2$。分层计数时先把中心归入边长 $k$ 的小盒，每个小盒总权 $\le C e_k^2$。为了在 (B12) 的条件正交中也使用这一计数，可在每个小盒独立地按 $u_i^2$ 比例选一枚代表，权改成全盒权，空盒略去。给定条件协方差表，原行的平方恰为所选行平方在这种选择下的平均。$p\ge2$，由 $L^{p/2}$ 三角不等式，原行的 $p$ 范数至多为各次所选行的 $p$ 范数上确界。当前后验始终使用所有当前报告，选取仅用于估计协方差行。代表之间可按原稿分色。其余 (B10) 的壁层计数、(B14) 的单端报告组及 (B18) 的长报告同样只须每档加权平方和。

### 逐站腿的核对

将 (3) 第一行与 (B9) 同时归纳，暂记第一行常数为 $K_\sigma$。更新 (A4) 的两行时，站腿的平方和开根后至多
$$
       C K_\sigma p\sqrt{M/\mathcal C_R}\, t^{3/2}g_t
                              \le C K_\sigma p\,d_t .
$$
它们全部计入余项。故先取 $K_2$ 大于 $K_\sigma$ 的固定大倍，(A4) 仍成立，$E_t$ 如 (3)。在 (B12) 的 Bessel 层，站腿可按宽度一组，在同一颜色中用 $C K_\sigma p d_t$ 的同样计数。最内层直接用 $|\sigma_x|\le1$。在 (B13) 的远离中心组只需把外端代为 $H^\sigma$，在 (B23) 首段的近中心计算中，若新增站报告离大目标内部的读取位置很近，仍围绕该站将大目标分环，用 (3) 第一行及 (B15) 中 $g_u/g_t\le C(t/u)^b$。因此 (A5) 仍成立。半径有界、没有小盒可用的站报告，可统一用 $|\sigma|\le1$，费用也由 $C d_t$ 支付。

当中心目标为 $\sigma_x$，在全格无报告时 $\|m^0_{x,r}\|_\infty\le C g_r$。不做翻号抵消。较小半径的中心腿费用 $C K_\sigma p g_t$，外端按 (A4) 及壁估计 $C K_W p E_t$。覆盖中心的长块按 (B14)–(B15) 同样估计。远环直接 (B20) 和一次密度差，故每环增量至多
$$
        C K_\sigma K_W p^4 (g_r/g_t) g_t E_t ,
$$
近环用 $g_r/g_t\asymp1$。最后长报告阶段仍只用 $e_r$。对全部 $t\le r$ 相加用 $\sum E_t\le C E_r$，证明第二行。任一有界起步半径直接用 (B5) 和 (4) 的原变量二次界，这里的 (4) 指 [块稿 (B4)](block.md)。外图样给在所述偏心长方体外时，按 $x$ 为心揭示报告到半径 $2r$。距真外部相隔大倍径的环仍有 (B19)，余下有界个环用长方体 (B16)，最后只留宽度 $>2r/H$ 的长报告；读到但不触及偏心盒的报告可在全过程掩掉。

在有壁长方体中，$w\ge B_0r$ 时按全格估计投影。$w<B_0r$ 时从半径 $\lfloor w/(2B_0)\rfloor$ 起步，小于一时保留原变量。距 $r$ 足够远的初值费用为 $C (w/r)^{\lambda_0}g_w\le C g_r$，其余为 $C g_r$。以后的远环把上式 $g_r/g_t$ 换成 $(t/r)^{\lambda_0}$，因 $\lambda_0>b$ 仍可求和。先取 $K_\sigma$ 及 $K_W$ 超过各自静态及起步常数的大倍，随后固定 $K_1,K_2,K_3$，最后缩小 $c_1$ 并取大 $R$，吸收含 $p^4 E_r$ 的余项。远壁初值的常数只用全格第一行静态上盖加已缩小到 $g_r$ 的增量。归纳无同层循环。

## 临界区的系数

下面 $H_{i,d}$ 指全格版本，$i$ 为报告之一，$k=k_i$。取 $d=\lfloor\delta R\rfloor$，$0<\delta<c_1$。固定常数 $A\gg HLL_0$ 和 $B\gg1$，用 (B7) 的分母常数 $H$。令
$$
 \begin{split}
 \mathcal J_i(A,B)
   &=\{j: k/B\le k_j\le Ak/H,\quad
                 \operatorname{supp} f_j\cap Q_{Ak}(x_i)\ne\varnothing\},\\
 a_{ijl}&=\ell(S_i S_j S_l),\qquad
 T_i^{A,B}(z)=\tfrac12\sum_{j,l\in\mathcal J_i(A,B)}
                  u_j u_l a_{ijl}(z_jz_l-\mathbf1_{j=l}) .
 \end{split}                                                        \tag{4}
$$
$\ell$ 是原格以单自旋为一的 [远端磁泛函](../../20261211-tangent-uniqueness/transport/charge.md)，允许重复指标。$\mathcal J_i$ 只列块报告。只对 $k\le d/(C_* A)$ 使用下式，$C_*$ 是 (B19) 足够大的固定常数。采用实际块报告 $\zeta_j=\sqrt\lambda\,u_j S_j+\xi_j$。对 $p=2,4$，存在与 $A,B$ 无关的 $\eta>0$ 使
$$
 \begin{split}
 \|H_{i,d}-\lambda T_i^{A,B}(\zeta)m^0_{x_i,d}\|_p
 &\le C_{A,B}\left[a_{kd}+e_k(g_d/g_k)^2
                    +(g_d/g_k)(d_k+e_k^3+ e_k^2(k/d)^\eta)\right] \\
 &\quad + C(g_d/g_k)e_k^2
                          [A^{-\eta}+C_A B^{-\eta}+E_d] .
 \end{split}                                                        \tag{5}
$$
这里 $E_d=e_d+C d_d$ 可取固定阶常数，$d_d=B_*\sqrt{\mathcal C_d/\mathcal C_R}$。字母 $d$ 本身为半径。常数可依赖 $B_*$，不依赖当前 $\lambda$ 或站精度掩膜。

### 远于局部组的项

用 (B7) 的揭示顺序，但把首半径改成 $Ak$。从此以外的短报告按 (A5) 求和，再付 (B18)。凡产生 $e_k^2 g_d/g_k$ 的 (B24) 后两行，从 $t\ge Ak$ 开始求，额外有 $C A^{-\eta}$，可取 $\eta$ 小于 $2a+\beta-2$ 和 $2a-(3-\beta)/2$。其余由 (A6)–(A7) 给 (5) 的上盖，尤其 $E_d b'_{kd}$ 中的 $e_k^2$ 项须保留 $E_d$。此处所有半径比和分隔常数都按原稿固定，改变起始半径不改变后续各环常数。

首半径内先读 (4) 的报告，再一起增加该处被略过的更细报告与全部该处站报告。后半段采用 (B23) 的首段交换两端，在尺度 $t=Ak$，把主目标 $S_i$ 以围绕新增 $j$ 的环分开。因为 $t/k=A$ 固定，估计常数可以依赖 $A$。限制 $l=k_j<k/B$ 后，(B10) 的前两项在平方和开根后分别至多
$$
        C_A e_k B^{-(2-\beta)/2},\qquad
        C_A e_k^2 B^{-(3-2\beta)/2}.
$$
其余及站腿至多 $C_A d_k$。结合 (B22)，纯静态外端还乘 $C[(g_d/g_t)^2+(g_d/g_t) E_t]$；含余项及站腿只乘 $C g_d/g_t$。漂移用同一批行估计。因此略项至多
$$
        C_A\left[e_k(g_d/g_k)^2+
                      (g_d/g_k)(e_k^2 B^{-\eta}+d_k)\right] .
$$
$\eta$ 必要时再缩小。整个比较在原先验上完成，没有用已读局部信号后仍有先验混合的假设。

### 局部组的 Taylor 展开

固定 $Q_d(x_i)$ 外真图样 $\omega$。用 $\Delta_\omega$ 表给定 $\omega$ 与全格两先验之差。局部盒 $Q_{2Ak}(x_i)$ 上密度差至多 $C_A g_d/g_k$，偶部至多 $C_A(g_d/g_k)^2$。对固定报告向量 $z$，在局部组以
$$
       \exp\left(s\sum_j u_j z_j S_j-\tfrac12s^2\sum_j u_j^2 S_j^2\right)
$$
倾斜，比较两份对 $S_i$ 的条件预测，取 $s=\sqrt\lambda$、$z=\zeta$。保留到 $s^2$ 项得到
$$
 \begin{split}
 E^\omega S_i
 &+s\sum_j u_j z_j\Delta_\omega\operatorname{Cov}(S_i,S_j) \\
 &+\tfrac{s^2}{2}\sum_{j,l}u_ju_lz_jz_l
                                        \Delta_\omega\kappa(S_i,S_j,S_l)
 -\tfrac{s^2}{2}\sum_j u_j^2
                            \Delta_\omega\operatorname{Cov}(S_i,S_j^2)
 +O_{L^p,A,B}\big((g_d/g_k)e_k^3\big).
 \end{split}                                                        \tag{6}
$$
下面说明尾项常数不要求报告个数有界。设 $C_{AB}$ 仅依赖固定几何 $A,B$ 的允许常数，$\sum_{j\in\mathcal J_i}u_j^2\le C_{AB}e_k^2$。参照先验下令 $s'=(u_j S'_j)_j$，$s'$ 的自旋独立于真实报告。记 $s_0=(u_j S_j)_j$ 为真实信号。由 (B4) 和平方和三角不等式，$\||s'|\|_q+\||s_0|\|_q\le C_{AB}\sqrt q\,e_k$，$q\ge2$，其中竖线为欧氏范数。给定局部自旋后 $\xi\cdot s'$ 是方差 $|s'|^2$ 的中心高斯。由此
$$
  \|\zeta\cdot s'\|_q\le C_{AB} q e_k,\qquad
             \||s'|^2\|_q\le C_{AB} q e_k^2 .
$$
任意固定倍数的 $|\zeta\cdot s'|+|s'|^2$ 在大 $R$ 时有统一指数矩。全格倾斜分母由 Jensen 及无场奇均值为零下盖于 $\exp(-C_{AB}e_k^2)$，给定 $\omega$ 的分母与之可比。每个归一化导数差按乘积法则都可提出密度差 $C_Ag_d/g_k$，三阶导数余项的其余因子按刚才的估计和 Hölder 至少带 $e_k^3$。这证明 (6)。

对任意系数表 $c_{jl}$，$z=\xi$ 时所需的二次型按 Wick 得
$$
  \left\|\sum u_j u_l c_{jl}\xi_j\xi_l\right\|_p
                 \le C_{AB,p} e_k^2\max_{jl}|c_{jl}| .
$$
换 $z=\zeta$ 时先给定自旋，交叉项按独立高斯积分，$\sum u_j^2 |S_j|$ 的 $q$ 范数至多 $C_{AB,q}e_k^2$，所以换元的右侧多一个 $e_k$。线性项同理用 $C_{AB,p} e_k$。这些式子允许系数依赖原自旋，取确定性上界即可。

现用 (B9) 的静态梯度，各目标均是零和，$|E^\omega S_j|\le C_{AB} a_{kd}$，包括 $i$。协方差差至多 $C_{AB}(g_d/g_k)^2$，用偶部密度差和均值界。三阶累积量与第三矩之差、末项中的均值修正至多 $C_{AB}a_{kd}$。原先验第三矩为零，给定 $\omega$ 时按奇投影有
$$
 E^\omega S_i S_j S_l
          = a_{ijl} m^0_{x_i,d}
                      + O_{A,B}((g_d/g_k)(k/d)^\eta),\qquad
          |a_{ijl}|\le C_{AB}/g_k .
$$
这里对局部乘积用的是绝对一阶矩上盖，(B4) 足够。结合 (6) 和各环开销，证明 (5)。尤其对固定 $A,B$，
$$
 \|T_i^{A,B}(\zeta)-T_i^{A,B}(\xi)\|_p\le C_{A,B,p}e_k^3/g_k .      \tag{7}
$$
当系数乘当前后验中的随机均值时，应先保留报告可测的 $\zeta$ 版本，最后才用 (7)。

## 平方和核对

对半宽 $O(R)$ 的任意中心区域，求和只取 $k\le d/(C_*A)$。对误差 $U_i$ 用
$\|U\|_{p,*}=(\sum_i u_i^2\|U_i\|_p^2)^{1/2}$。则
$$
 \limsup_R \|H-\lambda T^{A,B}(\zeta)m^0\|_{p,*}
 \le C\delta^{-b}\big(A^{-\eta}+C_A B^{-\eta}
                                          +\delta^{3/2-b}\big).      \tag{8}
$$
事实上，(5) 第一行的 $a_{kd}$、$e_k(g_d/g_k)^2$、$(g_d/g_k)d_k$ 用 (B10)、(A4) 的计算，分别至多 $C(R/d)^{3/2}$ 乘 $e_d,e_d^2,e_d d_d$，固定 $\delta$ 后趋零。剩余项以
$$
     \sum_i u_i^2 e_{k_i}^4 (g_d/g_{k_i})^2
                \le C(R/d)^3 D_d^2
                \le C(g_d/g_R)^2                                   \tag{9}
$$
为上盖。带 $e_k$ 的额外因子由 $\sup_{k\le R}e_k\to0$ 消去。带 $(k/d)^\eta$ 的先把 $k/d$ 限在很小，再对剩下的有限倍径档用 $e_R\to0$。最后 $g_d/g_R\lesssim\delta^{-b}$，$d_d\lesssim\delta^{3/2-b}$。这说明先固定 $\delta,A,B$ 取格极限，随后依次令 $B,A$ 增大、$\delta$ 减小时右侧趋零。
