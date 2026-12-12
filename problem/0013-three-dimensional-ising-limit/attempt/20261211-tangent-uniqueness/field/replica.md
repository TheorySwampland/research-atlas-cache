# 等距实源组的二次相对误差

用[等距稿](array.md)的场单位与布置。这里改进其 (4)，允许每份源有任意符号，换用 t13t 的[双流删根 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)及 t13v 的[零场四点上盖 (1)](../../20261211-ising-kac-fold/weak.md)。不需尺度律。以下均为候选推导。

## 结论

令 $Z$ 在实际切线的统一正紧单位中变化，$K_Z$ 是零场二点。取 $N$ 个实源 $f_i$，支撑都在统一固定盒，振幅有统一上界。令 $x_i=(i+\tfrac12)L e_1/N$，$0\le i<N$，$L/N$ 大于固定的支撑直径倍数，$L\ge1$。则
$$
     \boxed{\quad
     \left|Q_Z\Big(\sum_i\tau_{x_i} f_i\Big)-\sum_i Q_Z(f_i)\right|
                              \le C N^3 K_Z(L e_1) .\quad}          \tag{1}
$$
特别地，[共同极值缺口 (5)](array.md)的 $\rho^{2/13}$ 可换为 $\rho^2$，$\rho=N G_*(L)$。当 $f_i=f\ge0$ 固定非零，$N\ge2$ 且 $N\sqrt{K_Z(Le_1)}$ 足够小时，损失亦至少 $c_f N^3 K_Z(L e_1)$。

## 有号场下加入其余各份

在有限铁磁图上，$G$ 为零场二点，$\Gamma$ 为截断二点，$P$ 为以零场归一的对数配分。固定 $G(x,y)>0$，令 $K$ 为相应零场双流的根分量，写
$$
       A_K(h)=P(h)-P_{\Lambda\setminus K}(h),\qquad
                     U_h=\exp(-2 A_K(h)).
$$
从删根式有 $E U_h=\Gamma_h(x,y)/G(x,y)\le1$。对任意实场，
$$
             A_K(h)\le A_K(|h|),\qquad A_K(|h|)\ge0 .
$$
确实把 $K$ 上的一切关联键从零逐步加回，起始差为 $\sum_{i\in K}\log\cosh h_i$，两方向相同。每键的导数为场中二点减零场二点。[有号单项式比较](../fk/fusion.md)给前一不等式，用 GKS 得后一式。也可将正负源各接一枚鬼点，固定两鬼同号与异号比较任一偶乘积，直接用 GKS。故
$$
             E|1-U_h|\le2 E(1-U_h)_+
                         \le 2(1-E U_{|h|}).                        \tag{2}
$$
第一步只用平均不超过一，未要求有号场下逐个删根比都至多一。[有理数复算](check.py)对六组小图和强度遍历有效符号及有序根对，338 项都满足 (2)，其中按有正权的余图计，46 次出现 $U_h>1$。这也说明不能直接逐个根分量套用非负场下的界。

分别给局部实源 $u$ 和外部实源 $v$，置 $B=\langle |u|,G|u|\rangle$ 和 $T=\langle |u|,G|v|\rangle$。在原图和删图上，二阶混合导数由 FKG、DSS 及零场 GKS 逐项介于零与 $G$ 之间。积分及 $P(u)\ge0$ 给
$$
    |A_K(u+v)-A_K(u)-A_K(v)|\le 2T,\qquad
                            U_u\le e^B .
$$
所以当 $T\le1$ 时，先以 $U_u U_v$ 代替 $U_{u+v}$，再用 (2) 得
$$
 \left|\frac{\Gamma_{u+v}(x,y)-\Gamma_u(x,y)}{G(x,y)}\right|
           \le C e^B\left(T+1-\frac{\Gamma_{|v|}(x,y)}{G(x,y)}\right).
                                                                         \tag{3}
$$
$T>1$ 时左边至多一，故也成立。只须控制**一份**局部源的零场方差。固定有限支撑后可自由耗尽。

## 送一腿到远处

先在格分母 $R$ 上操作，每份场 $h_i$ 是 $\tau_{x_i}f_i$ 按格胞磁单位的真实外场。对任一站 $p$ 记
$$
         b_p(h)=\lim_{|y|\to\infty}\Gamma_h(p,y)/G(p,y)
                           =\partial_{h_p} L(h),
$$
$L$ 是原格磁荷。对有限支撑，这由[远端泛函](../transport/charge.md)的商公式直接成立。对 $p$ 在第 $i$ 份内，取 $u=t h_i$，$v=t\sum_{j\ne i} h_j$，$0\le t\le1$。$B$ 一致有界。按[四点上盖 (1)、(3)](../../20261211-ising-kac-fold/weak.md)先送 $y$ 无穷，得
$$
       1-b_p(|v|)\le C\sum_{z,w}|v_z v_w|
                             q_{1\vee|z-p|_\infty\vee|w-p|_\infty}.
$$
每份场的总绝对质量至多 $C u_R$，其中 $u_R$ 是格胞磁乘子。令 $d=L/N$。按两个外标中较大的指标距离 $k$ 分组，每组至多 $Ck$ 对副本。故
$$
          T+1-b_p(|v|)\le C u_R^2\sum_{k=1}^{N} k\,q_{\lfloor k d R\rfloor}
                     \le C N^2 u_R^2 q_{\lfloor L R\rfloor} .
$$
最后一步用滑动幂 $q_{kdR}/q_{LR}\le C(N/k)^{2b}$ 和 $b<1$。代入 (3)，对每个 $p$ 乘 $|h_i(p)|$，按站和副本求和，再对 $t$ 从零积分。由链式法则，所控制的是总磁荷与各份磁荷之和的差。除以 $u_R$，固定 $L,N$ 送格极限，即得 (1)。

## 正源下的反向

将 $N$ 份分成两半。当 $N\sqrt{K_Z(Le_1)}$ 充分小时，两半的各自磁荷至少 $c_f N$，由 (1) 和单份正磁荷的一致下盖。各半段也可在上述证明中将另一半设为零。整组在半宽 $O(L)$ 的盒内，按 t13w 的[同盒任意两团合并下盖 (1)](../../20261211-scale-rigidity/capacity/loss.md)传格极限，两半间的损失至少 $c_f N^3 K_Z(Le_1)$，内部损失非负。

本页证明的是同一切线内复制的精度。仍缺[强度积分稿 (3)](touch.md)中的跨列控制。
