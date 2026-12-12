# 任意形状的正源在不同切线及倍率下的统一比较

使用[原格能量定理](energy.md)、[磁响应传递][mag]、[单面迹][plane]、[全尺度两点输入][upper]。全部结论按候选推导使用。$X$ 是任一实际切线，单位可乘固定正常数。对非负紧支光滑源 $f$，记
$$
       Q_X(f)=\mathcal L_X(e^{X(f)})/E e^{X(f)},\qquad
                         K_X(t)=E[X(0)X(te_1)] .
$$
可在 $d=3$ 的体上或 $d=2$ 的固定平面上读，$\mathcal L_X(X(f))=\int f$。$K_X$ 始终取原三维径向核。令 $D(x,y,z)$ 为欧氏直径，$K_X(0)=+\infty$，
$$
 \mathcal E_X(\nu)=\iiint K_X(D(x,y,z))\,\nu(dx)\nu(dy)\nu(dz),
 \qquad \mathcal C_X(f)=\sup_{0\le\nu\le f\,dx,\ \mathcal E_X(\nu)\le|\nu|}
                                                 |\nu|.
$$

**结论。** 存在模型常数 $0<c<C$，不依赖场、源的形状、支撑、幅度，
$$
                  c\,\mathcal C_X(f)\le Q_X(f)\le C\,\mathcal C_X(f). \tag{1}
$$
设 $Y$ 是另一条实际切线，$g_Z(r)=\sqrt{K_Z(r)}$，则
$$
 \boxed{\quad
      \sup_{f\ge0,\, f\ne0}\frac{Q_X(f)}{Q_Y(f)}
           \asymp \max\left(1,\sup_{r>0}\frac{g_Y(r)}{g_X(r)}\right).
       \quad}                                                       \tag{2}
$$
两端可同为无穷。对所有正实倍率 $\lambda\ge1$，$f_\lambda(x)=\lambda^{-d}f(x/\lambda)$，有
$$
             \sup_{f\ge0,\,f\ne0} Q_X(f_\lambda)/Q_X(f)
                           \asymp \sup_{r>0}g_X(r)/g_X(\lambda r).   \tag{3}
$$
特别地，最坏正源的放大率上盖为 $C\lambda^\beta$，$\beta<3/4$，下盖为 $c\lambda^\alpha$，$\alpha>1/2$。此前[镜像拉开][open]对平面给逐窗倍率的单调性，(3) 控制所有形状的上盖，并适用于体源。

## 原格极限

固定一列格宽分母 $s$，令原格胞密度为 $u_s\sigma$，$u_s\asymp1/g_s$，取得 $X$。平面取格上坐标站镜，通过极限的旋转对称可换方向。原格的外场 $h_i=u_s\int_{\mathrm{胞}_i} f$，积分是所用 $d$ 维体元，平面上只在该层施加。磁荷 $Q(h)/u_s\to Q_X(f)$，体源由[磁响应][mag]，面源先用厚度磨光，二阶误差由面核一致可积及[单面传递][plane]，再用 Wick 和固定支撑的磁泛函一阶上盖传指数权。

将 $0\le\nu_i^{\rm lat}\le h_i$ 化为原格点位置 $i/s$ 的质量 $\nu_i^{\rm lat}/u_s$，对应的三次能量核换为
$$
                     u_s^2 q_{\max_{j,k}|i_j-i_k|_\infty}.
$$
分离处它收敛到 $K_X$ 作用在最大范数直径上的值，与欧氏直径版本只差固定常数，由滑动幂。两种能量若只差常数倍，相应容量也只差常数倍，将可行测度乘较小的常数即可。分离收敛可用 t13s [点核传递][point]。

对上界选取原格容量的近优子测度，取弱聚点 $\nu$，有 $0\le\nu\le f\,dx$。先乘连续截断去掉直径小于 $\epsilon$ 的项再用正性，令 $\epsilon$ 趋零得 $\mathcal E_X(\nu)\le C|\nu|$。对下界把任意可行 $\nu$ 按格胞积分离散。近重合区直径 $\le\epsilon$ 的能量代价一致趋零，因为以三点中的第一点为中心，另两点质量各至多 $C_f(r+s^{-1})^d$，而核至多 $C_X(r+s^{-1})^{-2\beta}$ 于 $r\le1$，二幂求和及最内一项均可支付。故原格离散能量除以 $u_s$ 的上极限至多 $C|\nu|$，将离散质量统一缩小常数倍便可行。允许这一步取极限的起始半径依赖一枚固定的 $f,\nu$，不影响最后的常数。若场单位再乘 $b>0$，两种读数均按 $b^{-1}Q_X(bf)$ 的方式变化，所以 (1) 比较常数不受影响。

## 形状无关的比值

令 $L=\max(1,\sup g_Y/g_X)$，若有限，任一 $X$ 的可行测度 $\nu$ 使 $\nu/L$ 对 $Y$ 可行。由 (1) 得 (2) 上盖。下盖中的一来自弱场极限。为了得到另一项，取固定非负光滑窗 $\rho$ 支在单位球，有一枚正平台。则
$$
          \sup_{t>0}Q_X(t\rho_r)\asymp 1/g_X(r).                   \tag{4}
$$
上盖由整个支撑的最小核。下盖用质量 $c/g_X(r)$ 的平台均匀测度，按 (1) 的近重合积分及严格幂即可。取同一 $t$ 趋无穷，在 $X,Y$ 上用 (4)，再对 $r$ 取上确界，得 (2)。将 $X$ 换为 $X(\lambda\,\cdot)$，$Y$ 取原来的 $X$ 就是 (3)。

## 不丢常数的渐近指数

写 $A_X(\lambda)$ 为 (3) 左边。对 $\lambda,\mu\ge1$，$A_X(\lambda\mu)\le A_X(\lambda)A_X(\mu)$，按窗连续放大两次即可。于是
$$
    \lim_{t\to\infty} t^{-1}\log A_X(e^t)
           =\inf_{t>0}t^{-1}\log A_X(e^t)
           =\lim_{t\to\infty}t^{-1}
                    \sup_{r>0}\log\frac{g_X(r)}{g_X(e^t r)} .        \tag{5}
$$
实轴次可加极限定理只需有界区间上盖，由 (3) 得到。若限定两边都读 $t'\to\infty$ 的正平台极限，并用任意非零光滑紧支非负窗作形状，则其放大比的**下确界**同样与 $\inf_r g_X(r)/g_X(\lambda r)$ 可比。事实上用同一支撑上可被某倍 $f$ 支配的可行测度，放大质量时不再受固定剂量限制，按能量比较得到下盖；上盖仍取 (4) 的两个平台。用超乘得到对应最小渐近指数。两个指数未证相同，即使相同也不能由本页推出 C。

[mag]: ../../20261211-tangent-uniqueness/transport/charge.md
[plane]: ../../20261211-tangent-uniqueness/fk/trace.md
[upper]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[point]: ../../20261211-tangent-uniqueness/field/point-zero.md
[open]: ../../20261211-conformal-locality/choice/magnetic/opening.md
