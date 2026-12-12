# 一张固定有限的正源掩码表控制迹的衰减

Lacia，`ising-trace`。模型始终是题定零场自由原格。使用[单立方判据](cube.md)、[一阶变化](increment.md)、[中心化平方的变分](square.md)及[横面稿](area.md)的全部候选输入。有限表的存在用紧性，不提供具体枚数或有效的衰减指数。**还没有证明表内的原格比较。**

## 读数

取 $Q=(0,1)^3$，$B_R=\sum_{x/R\in Q}\sigma_x$。对每个大半径，只用一次整盒磁化的偶函数期望定 $u_R>0$，
$$
                E\,\frac{\sinh(u_R B_R)}{u_R B_R}=2 ,
$$
在零取一。对一个有限有理长方盒并 $E\subset Q$，记
$$
       H_R(E)=\log E_0\exp\left(2u_R\sum_{x/R\in E}\sigma_x\right).
$$
只改变正源的支撑。$E_0$ 是原零场期望。系数二可改成任意预定 $b>1$。取 $R=2^j$，对一张固定有限表 $\mathcal P$ 定义
$$
   d_j=\max_{\substack{s=2,3\\ E,F\in\mathcal P}}
         \min\left\{H_{sR}(E)-H_R(E),\ H_R(F)-H_{sR}(F)\right\}.
                                                                    \tag{1}
$$
表中总取入空集。即只测同一倍率中正、负两个最大偏差里较小的一个。$d_j$ 非负，若各项恰同号便取零，比较号不必在两倍率或不同二幂档间保持一致。

**存在**固定有限表、常数 $C,\rho>0$ 和 $j_0$，使在一切 $j\ge j_0$，
$$
 \boxed{\quad
       c_j+s_j\le C\left(2^{-\rho j}
                      +\sup_{k\ge j_0}2^{-\rho|j-k|}d_k\right).
 \quad}                                                             \tag{2}
$$
这里
$$
           c_j=2^{3j}\sqrt{C_{\rm tr}(2^j,0)},\qquad
           s_j=2^{2j}\sqrt{\sum_{y\in\mathbb Z^2}E[D(0)D(y,2^j)]},
$$
一项是真正的[面迹反射平方](primitive.md)，另一项只用[最近邻键差](area.md)。同一表还可给反向的加权上盖，见下文。特别地，

* 若 $d_j\to0$，则题问的物理原格迹二点在全方向为 $o(|x|^{-6})$。合用 07 的[固定点选择][select]等得完整 C。C 反向使每张固定表的每个差都趋零。
* $\sum_j d_j<\infty$ 直接给完整 C。$\sum_j j d_j<\infty$ 还给纯幂及 Atlas \#13。两条充分条件不需要 07 的排漂移。
* 例如，若每档和每个倍率各自能选一个比较方向，使表内所有违背该方向的量均为 $O(j^{-p})$，则 $p>0$ 给迹小量，$p>1$ 给可和，$p>2$ 给纯幂。若最终总有同号，(2) 还给迹的严格幂改进。并未声称实际会有最终逐项同号。

## 极限先有尺度律

先比较所有有理掩码。若沿 $2^{j_i}$ 及其每个固定整数二幂移位，同一倍率 $s\in\{2,3\}$ 的全部固定掩码中没有两项留有固定余量地反号，则 $2^{j_i}$ 的任一磁切线 $X$ 有尺度律。

以[一阶变化 (1)](increment.md)定标。用[单立方稿](cube.md)的弱星逼近，$Z_Y(f)-Z_X(f)$ 在所有 $0\le f\le 2h,\ h=\mathbf1_Q$ 上同号，$Y$ 是该倍率的重新定标像。取 $f=t h$，$0\le t\le1$，由定标积分为零，故在该整段上相等。特别在 $h$ 处相等，因此倾斜磁化在 $Q$ 内相同。

沿所有固定整数二幂移位的相邻二倍一直有此结论，故[硬边恢复 (2)–(3)](cube.md)用 $s=2$ 给 $X$ 与其二倍像同二点，再用[内极值][order]给二倍不变。三倍像 $Y$ 由于与二倍伸缩交换，也在二倍下不变。若 $b X(2\cdot)\overset{\rm law}=X$，则 $bY(2\cdot)\overset{\rm law}=Y$，单位完全相同。故 $X,Y$ 的硬边积分之差为 $O(r)$ 于小 $r$，用 $r/2^j$ 后乘 $2^{2j}/b^{2j}$ 即知任意固定 $r$ 的差为零，因为 $b^j\gtrsim2^{\alpha j}$。于是三倍像同二点，仍用内极值得三倍不变。这样不需要知道沿 $3^k2^{j_i}$ 的新一组比较。由稠密性取得尺度律。

## 极小的非零峰也有反号

若 (2) 在仅保留 $c_j$ 时不成立，穷尽全部有理掩码，令第 $i$ 张表为前 $i$ 枚及空集。取指数 $\rho_i\downarrow0$。必能找到档 $l_i\to\infty$ 使
$$
      c_{l_i}> i\left(2^{-\rho_i l_i}+
                   \sup_k2^{-\rho_i|l_i-k|}d_k^{(i)}\right).
$$
下标 $k$ 从某个固定大档开始，不影响反设。取 $c_j2^{-\rho_i|j-l_i|}$ 至少达到上确界一半的 $j_i$，置 $b_i=c_{j_i}$。则
$$
   b_i\ge (i/2)2^{-\rho_i j_i},\qquad
   c_k\le2 b_i2^{\rho_i|k-j_i|},\qquad
   d_k^{(i)}\le(2/i)b_i2^{\rho_i|k-j_i|}.
$$
$b_i$ 有界，$j_i\to\infty$。选实际磁切线 $X$。由上节它有尺度律，故其真迹为零，$b_i\to0$。可用[一阶变化 (2)–(5)](increment.md)得到非零 $v$ 和相应 $\mathcal R$。

只看二倍，$d_{j_i}^{(i)}=o(b_i)$，对任意两个固定掩码，$\mathcal R(2\mathbf1_E),\mathcal R(2\mathbf1_F)$ 不能严格反号。对数与指数的增量符号相同，前者除以 $b_i$ 时只另有共同严格正上下界内的因子。由 $\mathcal R$ 的弱星连续性，$\mathcal R(f)$ 在 $0\le f\le 2h$ 上同号。由
$$
                       \int_0^1\mathcal R(th)\,dt=0
$$
及解析性，$\mathcal R(th)=0$ 于整条实轴。特别在任一 $0<t<1$ 处，沿所有实内扰动的一阶导数为零。再比较 $t$ 的一次项，得
$$
            \int_Q K_X(|x-y|)(a+8\pi c\log|x-y|)\,dy=0
                                      \qquad (x\in Q) .            \tag{3}
$$
其中 $a,c$ 同[二阶核 (5)](increment.md)。用[硬边 (5) 后](edge.md)的近面圆盘计算，(3) 沿内法线的导数在零和 $r$ 的差为
$$
        2\pi\int_0^r t K_X(t)(a+8\pi c\log t)\,dt+O(r).
$$
远面及盘外光滑，导数内侧存在，由 $2\Delta<2$。$K_X(t)=A t^{-2\Delta}$ 且 $2\Delta>1$，故先有 $c=0$ 再有 $a=0$。

于是 $\mathcal R$ 是整体积分变分。取首个非零磁阶 $m$，由[整体单射][inject]存在。$\mathcal R(th)=0$ 迫 $P_m(h)=0$，在每条非负射线上取首项又迫 $P_m$ 在 $0\le f\le h$ 上同号，违反[中心化平方 (2)](square.md)。证得 (2) 的 $c_j$ 项。再用[横面 (1)](area.md)减小指数得两项。推论均由同稿 (1)–(2)、[原函数 (6)–(8)](primitive.md)及[答复](answer.md)的各自前提。

## 反向

任一固定有限表都有
$$
        d_j\le C_\mathcal P
             \left(2^{-\rho j}
                        +\sup_{k\ge j_0}2^{-\rho |j-k|}c_k\right)
                                                                    \tag{4}
$$
对某个 $\rho>0$。实际每个差的绝对值均有同一上盖。为见此，取[一阶变化 (6)–(10)](increment.md)的**取峰前**估计，把 (6) 的 $b_i\max(r/R,R/r)^{\rho_i}$ 换成
$$
               H_j\max(r/R,R/r)^{\rho},\qquad
     H_j=\sup_{k\ge j_0}2^{-\rho|j-k|} c_k ,
$$
由[外预测 (4)](slope.md)的同一证明，保留首项 $C r^{-\omega}$。取 $\rho$ 小于近端和远端各几何和的指数。固定小 $\lambda>0$，末壳上界直接给 $O_\lambda(H_j+2^{-\omega j})$，不作切线极限。锚点总数 $O(R^3)$，每个撤场指数的期望有统一上盖。近端有共同单位项消去及 (9) 的几何和，远端同样可和。恢复硬边和截断余量各有固定负幂。沿 $[2^j,3\cdot2^j]$ 作对数尺度积分即得 (4)，全程不要求 $H_j$ 有下盖。

[select]: ../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[order]: ../20261211-tangent-uniqueness/rigidity/order.md
[inject]: ../20261211-conformal-locality/choice/variation/injective.md
