# 任意稀疏竖键削弱的剂量补偿

ising-04，Lacia。固定 [题定原格](../../../problem.md) 同一列的两份独立副本作双层，使用 [固定尺度两根比较 (1)–(3)](../route.md)、[弱竖键内向估计](../order/local.md) 和 [挖洞下盖 (1)–(7)](../order/hole.md) 及其明确引用的同题候选输入。这里两份磁切线取同一 $X$，单位一致，不假设尺度律。记 $\lambda_w$ 为 [局部平移稿](local.md) 的竖键均值密度，采用自由耗尽。

## 补偿

取 $0<a<b<\infty$。存在仅依 $a,b$ 与归一族参数的 $C,\eta_0>0$，使得对任意可测 $t:\mathbb R^3\to[a,b]$，任何可测 $0\le v\le t$，只要
$$
       \sup_{z\in\mathbb R^3}\int_{z+[0,1]^3}v(y)\,dy
                               \le\eta\le\eta_0 ,
$$
就有
$$
       \boxed{\quad
          \lambda_{t-C\eta}(x)\le \lambda_{t-v}(x)
                         \le \lambda_t(x)
         \quad \text{在 }\operatorname{dist}(x,\operatorname{supp} v)>R_0
         \text{ 的几乎处处}.
        \quad}                                                      \tag{1}
$$
$R_0$ 是足够大的固定常数。允许 $v$ 在稀疏集上完全删掉耦合。右界全域成立，由 GKS。这里 $t-C\eta$ 是逐点减去常数。小量阈值可保证新剂量仍至少为 $a/2$。若两层原先统一乘一正常数，吸收入剂量即可。

## 挖洞时保留一份未削弱的标记

先在格宽 $1/n$ 上证明，单层单位 $1/g_n$。为避免符号混用，本节写 $\ell=b/(n^3q_n)$，$q_n=g_n^2$。与 [固定尺度稿 (3)](../route.md#一个物理单位上的比较) 一样，取 $s=\lfloor\rho n\rfloor$，$\rho>0$ 充分小固定。设在所用完整区内，竖键强度 $\ell_y$ 不超过 $\ell$，并且每枚 $B_{32s}$ 中除去至多 $\delta s^3$ 个位置后都有 $\ell_y\ge c_0\ell$，$c_0>0$ 固定。$\delta$ 可依赖固定尺度稿中选好的好中心阈值，预先取得足够小。

称 $\ell_y\ge c_0\ell$ 的位置为好位置。更一般地，允许指定额外的坏位置，只要求全部坏位置满足同一个计数界。此时该稿 (1) 和 [内向估计 (2)](../order/local.md) 不需改动，使用的只有上界。对 [挖洞下盖](../order/hole.md)，写 $H=B_{32s}$，$Y_p=\sigma_{p,1}\sigma_{p,2}$，$B=\sigma_i\sigma_j$ 是远标，$V=\sum_{p\in H:\text{好}}Y_p$，$W=\sum_{p\in H}\ell_p Y_p$。在洞图中令
$$
                  Z(r)=E_0 e^{rW},\qquad N(r)=E_0 B e^{rW}.
$$
对恢复作用 $rW$ 的协方差，$Z(r)^2\operatorname{Cov}_r(B,V)$ 的全部 Taylor 系数非负。按 [正系数证明 (2)–(3)](../order/hole.md#竖键的正系数)，两份自旋的差积仍用 $B,V$，和的幂改为 $W(\sigma)+W(\tau)$ 即可。因此
$$
        \operatorname{Cov}(B,V)
           \ge c\big(\operatorname{Cov}_0(B,V)
                         +\operatorname{Cov}_0(B,VW)\big).
$$
$Z(1)$ 一致有界仍由内向稿给出。异层标记只用第一项，原下盖有正比例的不同同位点，删去至多 $\delta s^3$ 个坏位置后仍有正比例。同层标记在原证明中有至少 $c_1s^6$ 个有序对 $(x,y)$ 满足 [二竖键换源 (7)](../order/hole.md#两枚标记在同一层)。删掉任一坐标为坏位置的对，至多损失 $C\delta s^6$ 项。剩余各项的第二枚竖键都有足额权，故恢复挖洞下盖，常数可依 $c_0$。随后 [固定尺度稿 (2)–(3)](../route.md) 原样成立，因每次换中心仍有上述例外点计数。两式右侧含响应的和现在可只在好位置求和。

## 微分不等式

在固定中心大立方 $B_L$ 和更大的活动盒 $D=B_{4L}$ 内比较如下作用，$D$ 外不加任何竖键。在 $B_L$ 内取
$$
          w_\theta=t-(1-\theta)C\eta-\theta v,\qquad 0\le\theta\le1 .
$$
在 $D\setminus B_L$ 内取
$$
          w_\theta=t-v-(1-\theta)C\eta\,\mathbf1_{\{v\le a/4\}}.
$$
格胞耦合取格胞平均值 $\bar w_{\theta,y}$ 除以 $n^3 q_n$。指定 $\bar v_y\le a/8$ 的为好位置，故 $\bar w_{\theta,y}\ge a/2$，且在 $D$ 内部好位置的补偿速度至少为 $C\eta/2$。在每个 $32s$ 盒，例外点至多 $C_a\eta n^3$，选 $\eta_0$ 足够小即适用上段。$D$ 预留足够大的边距，下面每次调用两根比较的整块物理区域均在 $D$ 内。取 $x$ 代表一枚与削弱区分离的目标格胞，$H_x(y)=\operatorname{Cov}_{w_\theta}(Y_x,Y_y)$。以下格点 $p\in B_{3L}$ 表示格胞在相应物理盒内。对 $\overline{v\mathbf1_{B_L}}_y>0$ 的位置用 [固定尺度稿 (3)](../route.md#一个物理单位上的比较)，外根是 $x$ 上的两个物理站，内标取 $y$ 上一枚竖键，所用 $R$ 取 $|x-y|_\infty/n$ 的小固定倍。乘 $\overline{v\mathbf1_{B_L}}_y/n^3$ 后求和即得
$$
         \sum_y\frac{\overline{v\mathbf1_{B_L}}_y H_x(y)}{n^3q_n^2}
                   \le C'\eta
                        \left(1+\sum_{p\in B_{3L}:\text{好}}\frac{H_x(p)}{n^3q_n^2}\right).
                                                                    \tag{2}
$$
确实在任意中心上，$\bar v_y$ 乘物理距离的负指数作体积求和至多 $C\eta$。所有削弱所需比较的位置都在 $B_L$ 或它的格胞余量内，故所用的内区完整盒可放在 $B_{3L}$ 中。

括号中的一可吸收。原格自由态下任意近处两枚同层磁点的二点有 $c q_{|x-p|_\infty}$ 下界。GKS 和 [异层二点 (5)](../gradient/layer.md#全部格宽共用的层间二点界) 给 $H_x(p)/q_n^2\ge c (q_{|x-p|_\infty}/q_n)^2-C_b$。因此在 $x$ 周围的一枚充分小、固定正物理半径的环带上至少为一。不涉及竖键的外层原格可先取无限自由态；有限图证明先作大宿主极限。由正幂下盖，括号中的和有固定正下界。

现在把目标格胞均值 $\langle Y_x\rangle/q_n$ 对 $\theta$ 求导，所得至少为
$$
   \frac{C\eta}2\sum_{p\in B_{3L}:\text{好}}
                    \frac{H_x(p)}{n^3q_n^2}
     -\sum_y
          \frac{\overline{v\mathbf1_{B_L}}_y H_x(y)}{n^3q_n^2}.
$$
取 $C$ 足够大即非负，再缩小 $\eta_0$。起点在 $B_L$ 外仍有非负作用，故按 GKS 下盖到只在 $B_L$ 内取 $t-C\eta$ 的强度。终点恰是在 $D$ 内取 $t-v$ 的强度。因此积分后先按固定域传格胞极限，在目标处以非负窗测试，位置只需在固定紧集，后送 $L$ 至无穷。两端都按递增域自由耗尽。这解释了为何要留一圈只补偿、不再削弱的外层，避免用从上方逼近的无穷域掩膜判定自由相。

## 应用于薄间隙

固定 $t\in[a,b]$，记 $E(t)=tP'_-(t)$，[薄间隙 (1)](slit.md) 中 $W_h$ 的边长可固定增大到 $4R_0+10$。对远处削弱用 (1)，$\eta=b h$，得
$$
   \boxed{\quad
     \left|h E(t)-B_t(h)-t^2\int_0^h (h-s)U_X(s)\,ds\right|
       \le C h^2+C h\,[P'_-(t)-P'_-(t-Ch)]
        \qquad (h\text{ 充分小}).
       \quad}                                                       \tag{3}
$$
这里右端第二项用常数剂量均值密度 $P'_-(t)$。近场只用 [薄间隙 (5)–(6)](slit.md#再去掉靠近测点的部分)。因而在 $P'$ 有限可微点，余项改进为 $O_t(h^2)$。还可在固定正紧剂量段上直接积分，得到 $O(h^2)$ 的一次平均上盖。该结论比 [薄间隙 (1)](slit.md) 多用同格两根比较的前提。

**边界。** 本页未声称在所有剂量处有一致 Lipschitz 二阶上盖。所用响应的两枚外根处于削弱区以外。若目标也在削弱区，仍须单独估计局部近场。
