# 迹的二次逆能量与远面资料

在任意磁场切线上，取真平面 $\xi$，以 $y$ 为平面点。令 $\Pi_{y,R}$ 为只给出以 $y$ 为中心、半宽 $R$ 的方片磁迹时的条件期望。置
$$
  U_t(y)=E[\Theta(y,t)\mid\xi],\qquad
  V_h(y)=\int_h^\infty(t-h)U_t(y)\,dt=A^{-2}U_h(y).
$$
负幂用[正时间半群](../../../20261211-tangent-uniqueness/fk/sharp.md)实现，$U_t$ 上确界至多 $Ct^{-3}$。特别 $V_h$ 为上确界至多 $C/h$ 的真面读数。这里取的是能量逆平方，不是质量逆平方。

采用[严格表面臂](../../surface/arm.md)、[片迹投影](../../../20261211-tangent-uniqueness/fk/subplane.md)及[点壳表示](../../local/point.md)，则存在
$$
 \boxed{\begin{aligned}
        Y_R(y)&=\lim_{h\downarrow0}(I-\Pi_{y,R})V_h(y),\\
        \|Y_R(y)\|_\infty&\le C/R,\\
        \|Y_R(y)-(I-\Pi_{y,R})V_h(y)\|_\infty
                &\le (C/R)(h/R)^\kappa,\qquad 0<h\le R .
 \end{aligned}}                                                      \tag{1}
$$
对 $S\ge R$ 有 $Y_S=(I-\Pi_{y,S})Y_R$，$Y_R-Y_S$ 只读半宽 $S$ 的方片。因此给出各尺度面片的预测差在二次空间中按嵌套区间正交。

若[紧性二择一](../../trace/compact.md)中无一条共形切线的情形成立，则对所有切线有
$$
                 \boxed{\qquad \|Y_R(y)\|_2\ge c/R .\qquad}         \tag{2}
$$
该下界也对 $(I-\Pi_{y,R})V_h(y)$ 在 $0<h\le R$ 时一致成立。换言之，小尺度截断误差有严格正幂，但给整张面改为只给半宽 $R$ 的面片时，远处资料确实可以贡献临界的一次逆半径量级。

## 预测到面片

以下略去 $y$。对 $t\lesssim R$ 有
$$
           \|(I-\Pi_R)U_t\|_\infty
                         \le C t^{-3}(t/R)^{1+\kappa}.               \tag{3}
$$
确实，在格上先取上确界至多一、读离面正距的半宽 $2t$ 上半盒的函数。给出完整底面时，半宽 $R$ 盒内的该读数可先给出固定的底面片以及竖侧与顶面。底面片作用为任意实场。改变侧顶面全部记录对读数的条件均值影响由[端表赔率](../../../20261211-tangent-uniqueness/box/posterior.md)和严格壁臂控制在 $C(t/R)^{1+\kappa}$ 内。因此只给底面片和给完整平面的两个预测之差也有该上盖。原格两种投影都按[片迹强收敛 (2)](../../../20261211-tangent-uniqueness/fk/subplane.md)传递，先用有界连续柱函数，再同上确界逼近。对 $\Theta(y,t)$ 取半径 $t/8$ 的壳代表，即得 (3)。

因而 $Y_R$ 可用 $\int_0^\infty t(I-\Pi_R)U_t\,dt$ 定义。截掉 $(0,h)$ 的积分费用至多 $C R^{-1}(h/R)^\kappa$。把其余权 $t$ 换成 $t-h$ 所费为
$$
       C h\left(R^{-1-\kappa}\int_h^R t^{-2+\kappa}\,dt+R^{-2}\right)
                        \le (C/R)(h/R)^\kappa .
$$
取 $0<\kappa<1$。在 $t\ge R$ 用 $Ct^{-3}$ 的原上盖即可。正时间积分可先作二次空间积分，逐段上确界估计给出相同的上确界极限。塔式法则给上述嵌套关系。

## 以更高处的一枚迹点核对

取 $L\ge C_*R$，$0<h\le R$，以 $U_L$ 作测试。由反射与点核，
$$
        \langle V_h,U_L\rangle
               =\int_h^\infty (t-h)b_X(L+t)\,dt .                   \tag{4}
$$
另一方面
$$
          |\langle\Pi_R V_h,U_L\rangle|
                    \le C L^{-4}(R/L)^{2\alpha-1}.                \tag{5}
$$
取 $r_0$ 为不大于 $h$ 的最大 $R2^{-j}$。把 $\Pi_R V_h$ 写为 $\Pi_{r_0} V_h$ 和各 $\Pi_{2r} V_h-\Pi_r V_h$ 之和。首项的上确界至多 $C/r_0$，以后各项至多 $C/r$，由 (1) 的积分估计，$r<h$ 时用 $\|V_h\|_\infty$。每项翻号偶，中心化且只读半宽 $2r$ 面片。与高度 $L$ 的有界局部迹壳代表配对，用[偶混合 (3)](../../field/base.md)可付出 $(r/L)^{2\alpha}$。所以
$$
      |\langle\Pi_R V_h,U_L\rangle|
             \le C L^{-3}\sum_{r\le R} r^{-1}(r/L)^{2\alpha} ,
$$
二幂和即为 (5)。这里严格需要 $2\alpha>1$。

若统一有 $b_X(t)\ge c_0t^{-6}$，(4) 至少为 $c_1 L^{-4}$。取 $L=K R$ 且 $K$ 为充分大的固定常数，(5) 只占一半。由 $\|U_L\|_2\le C L^{-3}$ 得 $\|(I-\Pi_R)V_h\|_2\ge c_2/R$，再按 (1) 得 (2)。更一般地，只要单尺度 $L^6 b_X(4L)\ge c_0$，在 $R=L/K$ 就有同样的结论，在 (4) 中只取 $L\le t\le 2L$ 即可。

## 固定两片之间的读数

由 (1)、(2)，在全尺度正下界情形可选统一 $D>1$ 使
$$
      Z_R=Y_R-Y_{DR},\qquad
      \Pi_R Z_R=0,\qquad
      c/R\le\|Z_R\|_2\le\|Z_R\|_\infty\le C/R .
$$
$Z_R$ 只读半宽 $DR$ 的面片；不声称只读环带。$R$ 按公比 $D$ 变化时各 $Z_R$ 正交。另由 (4)、(5) 取上面的 $L=KR$，再增大 $D$，可同时使 $\langle Z_R,U_L\rangle\ge c L^{-4}$。因此这部分波动可以用与面片保持固定比例正距的一枚体迹点检出。

以上给出实际远面余项的临界量级。尚未找到对 $R\|Y_R\|_2$ 的跨格宽消去，不能用 (3) 的严格幂替代 (1) 中较慢的一次衰减。
