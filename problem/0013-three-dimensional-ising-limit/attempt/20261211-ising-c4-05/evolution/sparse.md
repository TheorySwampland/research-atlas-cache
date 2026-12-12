# 有限原子和稀疏光面支撑上的更细纵向集中

**ising-c4-05 子研究，Lacia 的条件证明。** 用[实空间截断 (1)–(6)](tomita.md)、本端[真空势 (1)–(8)](../boost/potential.md)、[大推进 (3)](../boost/limit.md)、[变权 (1)](../action/vary.md)、[收缩纵条 (1)](../action/narrow.md)、t16w [远面资料 (3)](../../20261211-conformal-locality/choice/comparison/remote.md)及[点壳 (1)–(2)](../../20261211-conformal-locality/local/point.md)的候选输入。以下逐条实际磁切线进行，未预设内部概率为原子型。

## 结论

设 $1<p<3/2$ 是可取的自由壁臂幂。$0<\theta\le1$，记 $\mathcal H_\theta$ 为[位置谱事件 (5)](tomita.md#只涉及位置支撑的版本)对所有有限 $K$ 的并所在的闭子空间，真空另行补入。即按内部共同谱分解，概率支撑的 $r$ 邻域长度至多为样本常数乘 $r^\theta$。令
$$
       \gamma_\theta=\frac{4p+\theta}{8p+2\theta-2p\theta}
                        >\frac12,\qquad
       \tau=\sqrt2\,t,\qquad J_t=D A^{-1/2}B_t^*
$$
真空上 $J_t=0$。则对每个 $0<\gamma<\gamma_\theta$，
$$
 \boxed{\qquad
     \|\mathbf1_{\{|x|>t^\gamma\}}J_t\psi\|\longrightarrow0
                              \qquad(\psi\in\mathcal H_\theta).
       \qquad}                                                      \tag{1}
$$
$\theta=1$ 恰为有限原子谱，此时 $\gamma_1=(4p+1)/(6p+2)>5/8$。本页未假定这个子空间有非真空向量。结论不要求 $\psi$ 有任何能量图正则性。若另有 $\psi\in\operatorname{Dom}\sqrt A$，还可把 (1) 中 $J_t\psi$ 换为 $\sqrt\tau D B_t^*\psi$，因 $\sqrt{b+t^2a}\,\psi\to\sqrt b\,\psi$ 且 $\sqrt b$ 保持所列支撑。

特别对有界 Lipschitz 横窗 $g$，$Q_f=(DA^{-1/2})^*f(DA^{-1/2})$，$\chi$ 在零连续且有界，
$$
      B_t Q_{\chi(x/t^\gamma)g(y)} B_t^*\psi
                       \longrightarrow \chi(0)G_g\psi
                                   \qquad(\psi\in\mathcal H_\theta).
                                                                    \tag{2}
$$
用 (1) 取稍大允许幂次，再用[固定位置权强极限](../boost/strong.md)即得。(2) 对 $\chi$ 有界 Borel 且在零连续即可。

## 一侧位置窗的有界势残差

取实光滑面权 $f_r$，支在 $c_0 r\le x\le C_0r$、$|y|\le C_0$，$0<r\le1$。设
$$
        \|f_r\|_1\le C r,\qquad
        \sum_{i,j}\|\partial_i\partial_j f_r\|_1\le C/r .
$$
若 $C$ 是左楔内局域的有界算子并对时空平移共轭光滑，$C_t=B_t^* C B_t$，则存在实有界真面乘子 $W_r$，使
$$
      \boxed{\quad
           L_{f_r} C_t\Omega=[W_r,C_t]\Omega,\qquad
           W_r=\sum_{s=2^m r,\ m\ge0} W_{r,s}.
          \quad}                                                    \tag{3}
$$
每个 $W_{r,s}$ 是局部中心化乘子的积分。每一乘子只读 $|x|<C_1 s,\ |y-q|<C_1 s$ 的面片，$q$ 可随积分参数变化。各自上确界按绝对值积分合计至多
$$
                           C r^{-2}(r/s)^p .                        \tag{4}
$$
乘子均值、常数和本节的 $W$ 不依赖 $C$ 或 $t$。

证明先按[实时间法向式 (3)](../boost/limit.md#法向能量在时间零的值)作型配对。$T^M_{00}(f_r)$ 与 $C_t$ 对易，因 $f_r$ 严在右半面。可先将应力在足够薄的时间层涂抹以保持类空，再在两槽平移光滑的向量上撤回。$L_{f_r}\Omega=0$，故
$$
            L_{f_r} C_t\Omega=[\mathcal U_{f_r},C_t]\Omega
$$
在图对偶中成立。这里 $C_t,C_t^*$ 保型域，因其与 $A$ 的对易子对每个固定 $t$ 均有界。用[真空势稿 (8)](../boost/potential.md)的积分，逐项记 $z$ 为二维位置，$h$ 为正高度。$0<h<r$ 时取 $\partial_i\partial_j f_r(z)$ 乘 $U_{ij}(z,h)$。$h\ge r$ 时先在 $z$ 分部两次，取 $f_r(z)$ 乘 $\partial_i\partial_j U_{ij}(z,h)$。后者是对水平位置求导。此步在任何条件区域改变前完成。两者均带 $h\,dh\,d^2 z$。各点预测记 $V(z,h)$，其导数阶数 $k$ 分别为零和二。

令 $P_{z,l}$ 只给 $z$ 周围半宽 $l$ 的完整面片。先从 $V$ 减去 $P_{z,c r}V$，$c>0$ 足够小使该片完全落在右半面。所减乘子与 $C_t$ 对易。余下用 $P_{z,2c s}V-P_{z,c s}V$ 逐二幂展开。点壳与远面估计给
$$
     \|P_{z,2c s}V-P_{z,c s}V\|_\infty
              \le C h^{-3-k}\min\{1,(h/s)^p\}.
$$
对二阶导数使用[点插入 (1)](../../20261211-conformal-locality/local/point.md)的导数壳代替原壳，远面比较不变。每项均值为零。$h<r$ 的上确界总费用至多
$$
        C r^{-1}s^{-p}\int_0^r h^{p-2}dh
                           \le C r^{-2}(r/s)^p .
$$
$h\ge r$ 的费用至多
$$
        C r\int_r^\infty h^{-4}\min\{1,(h/s)^p\}dh
                           \le C r^{-2}(r/s)^p ,
$$
因为 $1<p<3$。至此得到 (4) 和上确界可和的 $W_r$。严格地先将原势的高度限在一个正紧段，所减项为有界右半面乘子。再撤去两端截断，原势配对按真空势稿的型收敛，余项交换差按上述可积界在二次空间收敛。投影可按固定几何的平移及可数生成的条件期望取联合可测版本。$L_{f_r} C_t\Omega$ 本身为二次向量，由[变权 (1)](../action/vary.md)，故 (3) 是二次空间等式。未把未减的 $\mathcal U_{f_r}\Omega$ 当作二次向量。

## 一个共同的光向平移

令 $d=t^\gamma$，只需处理 $\gamma>1/2$。先在 $\mathcal H_\theta$ 中取 $\psi$ 支在某个固定 $K$ 的事件上，$\psi\in\operatorname{Dom}S$ 且 $\psi,S\psi\in\operatorname{Dom}k$，$S$ 为右楔 Tomita 算子。这样的向量稠密，因为支撑投影与模群、模共轭及横移交换，可在模生成元上做高斯磨光，再截横动量。以下不要求 $\psi$ 属于 $\sqrt a$ 的域。

取 $d\le W\le1$，$Z=e^{-i L t W a}$，$L$ 按 (4) 的固定几何选取。对 $s\le W$，把 $W_{r,s}$ 中每一乘子按其上盖归一为 $F$，记 $X=B_t F B_t^*$。由[穿片公式 (6)](tomita.md)和该稿 (4)，
$$
 \begin{aligned}
    |\langle B_t[F,C_t]\Omega,Z\psi\rangle|
       &\le |\langle C\Omega,X Z\psi\rangle|
                         +|\langle X\Omega,C^* Z\psi\rangle|\\
       &\le C_{C,\psi}(sW)^{\theta/4}.
 \end{aligned}                                                      \tag{5}
$$
第一行用 $F$ 实。第二份向量 $C^*Z\psi$ 有一致横动量图上盖，因 $k$ 与 $Z$ 交换。整个估计只用 $Z$ 的同一取值，允许每个 $F$ 在不同横向小片中。$s>W$ 时用常数上盖。故当 $r\le W$，
$$
       \tau|\langle B_t L_{f_r}B_t^* C\Omega,Z\psi\rangle|
           \le C_{C,\psi}\,t r^{-2}
                            \left[(rW)^{\theta/4}+(r/W)^p\right].
                                                                    \tag{6}
$$
$r>W$ 时直接用 $C_{C,\psi}t r^{-2}$。这里没有把 $Z\psi$ 逐片换回 $\psi$。

## 取幂次和回到正位置型

选择 $0\le f_t\le1$ 支在 $x>0$，纵向在 $d\le x\le r_0$ 恒一，$x<d/2$ 和 $x>2r_0$ 时为零，乘固定的非负横窗，$r_0$ 为充分小的固定正数。取平滑过渡，使 $\operatorname{Lip} f_t\le C/d$。沿纵向以光滑二幂分割，得到 (3) 所用的一组 $f_r$，$d\lesssim r\lesssim1$。对 (6) 及其尾求和，由 $p<2$ 得
$$
        \tau|\langle B_t L_{f_t}B_t^* C\Omega,Z\psi\rangle|
           \le C_{C,\psi}\,t d^{-2}
                           \left[(d W)^{\theta/4}+(d/W)^p\right].   \tag{7}
$$
$r>W$ 的和为 $O(t/W^2)$，已被第二项吸收。置 $D=t/d^2\to\infty$，选 $W=d D^{1/p+\epsilon}$。$\epsilon>0$ 足够小时，$W\to0$，且
$$
         D(d/W)^p=D^{-p\epsilon},\qquad
         D(dW)^{\theta/4}
            = d^{\theta/2} D^{\,1+\theta/(4p)+\theta\epsilon/4}
                     \longrightarrow0 ,
$$
后一式正用 $\gamma<\gamma_\theta$。

令 $Q_t=B_t Q_{f_t}B_t^*$。按[变权 (1)](../action/vary.md)及 $\tau/d\to0$，
$$
           \tau B_t L_{f_t} B_t^* C\Omega
                          = Q_t b C\Omega+o(1).
$$
故整份左槽一致有界。现在才以 $Z\psi\to\psi$ 换回固定测试，得 $\langle Q_t b C\Omega,\psi\rangle\to0$。左楔紧局域平移光滑输入在 $A$ 图稠密，先按真空循环性作二次逼近，再在固定小的时间区间卷积以取得图逼近，见[大推进稿 (7) 后](../boost/limit.md)。$b\le\sqrt2 A$，且 $b$ 的核只含真空，故这些 $bC\Omega$ 的线性张成在真空外稠密。由 $0\le Q_t\le1$ 及 $\psi$ 的上述稠密性，得到
$$
          \| f_t^{1/2} J_t\psi\|^2
                  =\langle\psi,Q_t\psi\rangle\longrightarrow0
                                \qquad (\psi\in\mathcal H_\theta).
$$
负半面用相反楔重复。具体用 $u,v$ 同时变号及其模共轭，$a,b$ 保持，$S$ 换为左楔 Tomita 算子，几何中的正负平移一起反向，$\mathcal H_\theta$ 不变。最后用固定位置权下的紧性去掉横向紧窗和外截断 $r_0$，得 (1)。$\gamma\le1/2$ 由稍大允许指数直接推出。

**界限。** 支撑有正长度的概率不在所用的谱子空间内。即使支撑很稀，若没有统一的正余量 $\theta$，(1) 的严格幂次也不由此给出。没有从 (1) 得到固定倍数 $t$ 内的能量下盖。
