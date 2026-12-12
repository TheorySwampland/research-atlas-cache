# 快速支上的磁矩一次项

在[点迹短距稿](limit.md)的前提下记 $\Delta=\Delta_Q$，$d$ 为反向首能级，$a=3-d>0$。本页采用[分离应力](../stress/separated.md)、[平移 Ward](../stress/contact.md)和[热秩一](../../20261211-tangent-uniqueness/thermal/rank.md)等候选输入。另设
$$
                         a<\lambda_1 .                             \tag{1}
$$
这包含全部 $d\ge2$，因为 $\lambda_1>2\Delta>1$。本页在 (1) 下识别磁矩差的首项，未排除实际轨道有其它低能级。

取 $A>0$ 使 $Z_r=r^\Delta X(r\,\cdot)/A$ 在 $r\downarrow0$ 时趋于双窗单位的 $Q$。这样的 $A$ 存在，因 $r^\Delta$ 乘实际双窗标准差的对数在每步长至多一的区间变化 $O((1+|\log r|)^{-3})$，无穷尾可和。对互异点 $\mathbf x=(x_1,\ldots,x_n)$，有
$$
   \begin{aligned}
        \lim_{r\downarrow0} r^{-a}
             \left(\langle\textstyle\prod_i Z_r(x_i)\rangle_X
                      -\langle\textstyle\prod_i Q(x_i)\rangle_Q\right)
           &=\frac1a L_Y(\mathbf x),\\
           L_Y(\mathbf x)&=\int_{\mathbb R^3}
                 \langle O_Y(z)\textstyle\prod_i Q(x_i)\rangle_Q\,d^3z .
   \end{aligned}                                                    \tag{2}
$$
积分绝对收敛，极限在互异点紧集上一致。对任何非零 $Y$，有某个有限磁阶与分离配置使右端非零，见[反演检验](riesz.md)。

## 不需要给定接触系数

先在 $X$ 的物理单位中证明
$$
   \left(n\Delta+\sum_i x_i\cdot\nabla_{x_i}\right)
      \langle\textstyle\prod_i X(x_i)\rangle_X
         =\int_{\mathbb R^3}
                 \langle\Theta_X(z)\textstyle\prod_i X(x_i)\rangle_X\,d^3z .
                                                                      \tag{3}
$$
本步只需 $a>0$。在[分离迹判据](../stress/trace.md)末节的速度 $v_{R,h}$ 中，大环带照旧给 $O(R^{-2\alpha})$，这里 $\alpha>1/2$ 为磁滑动幂。保留纯迹部分，其权是
$$
       \lambda_R(z)-\sum_i \lambda_h(z-x_i),\qquad
       \lambda_s(z)=\chi(z/s)+\tfrac1{3s}z\cdot\nabla\chi(z/s).
$$
在 $R\to\infty,\ h\downarrow0$ 后它给 (3) 的右端。为核实，距最近一枚磁点为 $u\ll1$ 时，按[首能级 (2)](level.md)，迹在半径 $u/8$ 的球面代表一次范数 $\le C u^{-d}$。近磁点在它自己的半径 $u/8$ 球面上的代表上界 $C g_X(u)$。其它磁腿各自有固定分离小球的有界代表。前两项合在一起翻号奇，按[有号奇首项](../../20261211-tangent-uniqueness/higher/signed.md)对远端配对多得 $C/g_X(u)$，抵消上述磁放大。故核至多 $C u^{-d}$，可积。若 $|z|\asymp U\gg1$，迹代表一次范数至多 $C U^{-3}$，和固定磁组的配对另得偶混合的 $C U^{-2\alpha}$，也可积。这些上盖对[分离迹判据](../stress/trace.md)中宽 $h^2$ 的磁概率窗在所保留区域一致。固定分离配置的极限用分离核光滑性。

尚需确定收缩小环带无迹项的系数。记 $q_h$ 为分离迹判据 (7) 的比值，用距本点一的固定正参考窗。任选大的固定 $K$，把该窗按 $Kh$ 放缩到距本点 $Kh$ 的位置，窗宽按相同比例换算，所得比值记 $q_{h,K}$。则
$$
             \limsup_{h\downarrow0}|q_h-q_{h,K}|\le C K^{-\zeta},
                     \qquad \lim_{h\downarrow0} q_{h,K}=\Delta.     \tag{4}
$$
第一式在判据 (7) 的奇投影证明中直接用 $d=Kh/2$，这里 $d$ 仅表示该稿外端距离。两份内读数的一次范数至多 $C g_X(h)$，放缩外窗的至多 $C g_X(Kh)$。将行列式估计除以该两份二点，分母分别与一和 $g_X(Kh)^2$ 可比，余下即 $C K^{-\zeta}$。第二式换到 $h$ 单位，磁场趋于 $Q$。此时无迹应力窗固定、外端固定、内端磁概率窗趋点，由[固定分离核连续性](../trace/compact.md)得 $Q$ 上的比值。$Q$ 取单位接触参数 $\Delta$ 后应力无迹，故在[接触式 (3)](../stress/contact.md)取 $v(z)=\chi(z)z$ 对中心磁点和外窗恰给 $\Delta$ 倍二点。由 (4) 得 $q_h\to\Delta$。小环带在 $v_{R,h}$ 中带负号，移到左端给 (3) 的 $+n\Delta$ 项。

## 远端的真实热传递

在 $X$ 中定义 $p_X(u,v)$ 为[热消去稿](heat.md)两枚热窗分别取长度 $u,v$ 时的协方差，$v/u$ 有界时可改用一。固定倍径改动的常数统一。由[热双臂准乘 (2)](../../20261211-tangent-uniqueness/thermal/product.md)和格上两窗比较，这个量准乘，任意中心化偶读数由内到外有 $C p_X(u,v)$ 的一次范数乘积配对上盖。对任一 $\lambda<\lambda_1$ 有
$$
       p_X(u,v)\le C_{\lambda,X}(u/v)^\lambda,\qquad
                                                0<u\le v\le1 .       \tag{5}
$$
确实对任意固定大 $M$，$\lim_{u\downarrow0}p_X(u,Mu)=p_Q(1,M)\le C_Q M^{-\lambda_1}$，由[热消去 (3)](heat.md)。选 $M$ 使该界的两倍乘准乘常数仍小于 $M^{-\lambda}$，再从充分小的 $u$ 向外按 $M$ 倍迭代，终端固定倍径或距一的有界段直接吸收。更大半径上仍可用一般偶幂 $C v^{-2\alpha}$。

## 取首项

令 $F_r(\mathbf x)=\langle\prod_i Z_r(x_i)\rangle_X$。按 (3) 换单位，
$$
       r\partial_r F_r(\mathbf x)
              =\int\big\langle r^3\Theta_X(r z)
                                \textstyle\prod_i Z_r(x_i)\big\rangle_X\,d^3z.
$$
两边除以 $r^a$。固定分离位置，右侧被积核由[点迹极限 (1)](limit.md)趋于 $Q$ 中的混合核。该稿的磁窗可以收到点，对分离紧集一致。具体地，先将每枚磁点在固定小壳上条件化，再以窄概率窗近似；[磁点导数界](../local/point.md)给外代表一致误差 $O(\delta)$，$\delta$ 为该单位的窗宽。归一后的迹代表有一次范数一致界，故近似误差保留。其余位置的微小平移可按[局部平移](../local/translation.md)将分开的壳代表整体平移，费用同样一致。

近磁点 $u\ll1$ 的上盖仍为 $C u^{-d}$，直接在 (3) 的估计中用 $r^d\Theta_X(rz)$。在远环带 $|z|\asymp U\gg1$，除 $r^a$ 前的积分绝对值上盖为
$$
                 C\min(1,(r U)^a)\,p_X(r,rU) .
$$
这里用[首能级 (2)](level.md)和一般点迹上盖取小，再用热传递比较中心化偶读数。选 $a<\lambda<\lambda_1$，由 (5)，$r U\le1$ 时除法后的费用至多 $C U^{a-\lambda}$。$r U>1$ 时至多 $C r^{\lambda-a}(rU)^{-2\alpha}$，其二幂和趋零。于是 $r^{-a}r\partial_r F_r\to L_Y$。再从零沿 $\log r$ 积分，并用 $F_r\to F_Q$，即得 (2)。
