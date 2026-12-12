# 从二次权法向通量读出反对称导数

使用[单腿速度](velocity.md)的全部候选输入。以下先给平方可积域上的反对称导数，再算它在单磁腿上的弱对易子表示。这里实 Hilbert 空间内积为 $E[uv]$。算子公式限于明确的域。

## 反对称导数

令 $\mathscr E$ 由 $\cos\xi(f),\sin\xi(f)$ 的实线性张成给出，$f$ 取实光滑紧支面窗。它是 $L^2(\pi)$ 中的稠密代数。对 $\Phi$ 为多元实三角多项式的读数，
$$
 \begin{split}
       \mathscr L f&=-\operatorname{div}(x f),\\
       \mathscr A\Phi(\xi(f_1),\ldots,\xi(f_n))
            &=\sum_i\Phi_i[\xi(\mathscr L f_i)+V(f_i)] .
 \end{split}                                                       \tag{1}
$$
此式与表示无关。它给出满足乘积公式的反对称可闭算子，其闭包包含每个 $\xi(f)$，且
$$
                \overline{\mathscr A}\,\xi(f)
                            =\xi(\mathscr L f)+V(f).
$$

确实 [速度 (3)](velocity.md) 可用于三角多项式，指数幂级数逐项使用面磁场的指数矩和 $V(f)$ 的二阶矩即可。直接对坐标伸缩求导得 $E\mathscr A\Phi=0$。用在两个表达式之积上给出反对称性，故若某表达式在二次空间为零，其导数与稠密域正交，也为零。取 $\sin(\epsilon\xi(f))/\epsilon$ 同时逼近图的两坐标即可得闭包公式。
若切线有维数 $\Delta$ 的尺度律，(1) 正是单位保持的伸缩酉群生成元在此域的限制。

注意[切向通量 $D$](../../20261211-conformal-locality/choice/comparison/generator.md) 以条件预测为域。此处可闭性没有证明 $D$ 可闭，两者在共同极限上的差可能含有 $V(f)-q_X(h)\xi(f)$ 的项。

## 二次权

写 $L_q$ 为[法向通量](aperture.md)，令
$$
      A=L_1,\qquad B_i=L_{y_i},\qquad
      Q=L_{|y|^2/2},\qquad Q_x=L_{|y-x|^2/2}.
$$
在每个有界紧支正高度读数 $F$ 的面预测 $u_F$ 上，$Q$ 用半径趋于无穷的平滑截断，得到二次强极限。它在此域对称且非负，并且
$$
            Q_x u_F=Q u_F-\sum_i x_i B_i u_F
                                      +\frac{|x|^2}{2}A u_F .       \tag{2}
$$

补充二次强极限所需的远尾。设支撑固定在原点上方的有界区域。对半径 $r\gg1$ 环带上的面权 $\|q_r\|_\infty+r\|\nabla q_r\|_\infty\le r^2$，有
$$
                   \|L_{q_r}u_F\|_2\le C_F r^{1-p}
                         \qquad(p>1).                              \tag{3}
$$
取 $r$ 为单位。把该环带分为固定个小片。固定底面后，先把 $F$ 投到以原点为心、半宽 $c r$ 的半盒侧顶面，减一份只读底面的常数。由[严格贴壁臂](../../20261211-conformal-locality/surface/arm.md)及实场赔率，剩余量上确界至多 $C_F r^{-p}$。这一步和 [05 通量投影](../../20261211-ising-c4-05/energy/profile.md) 同样先取格上替身。应力分块远离该半盒，所以同一替换对起始高度 $c' r$ 及以守恒求导后的所有更低层有效。按[磁标记稿 (4)](aperture.md)使用恒定上盖 $C_F r^{-p}$ 代替 $U_h$，回原单位另付 $r^2/r$，得 (3)。$p>1$ 给二幂尾可和。取非负的截断，由 [05 法向正性 (1)](../../20261211-ising-c4-05/energy/normal.md) 传得非负，对称及 (2) 亦由固定截断的等式传得。这里只须每个固定远读数的向量结论，不主张任意域上的自伴性。

## 单磁腿抵达平面

记 $m_t(f)=e^{-tA}\xi(f)$，$m_t^x=u_{X(x,t)}$，点取有界正高度壳代表。对 $f$ 如上有
$$
 \begin{split}
 U_t(f)&=\int f(x)Q_x m_t^x\,d^2x\\
       &=Qm_t(f)-\sum_i B_i m_t(x_i f)
                           +\tfrac12 A m_t(|x|^2 f),\\
 \boxed{\qquad \lim_{t\downarrow0} U_t(f)/t
                    =\lim_{t\downarrow0} U'_t(f)=V(f)
                                \qquad\text{于 }L^2(\pi).\qquad}    \tag{4}
 \end{split}
$$
固定正高度时，点投影及所需有限阶导数用同一固定壳代表，见 [t13t 点插入末式](../../20261211-conformal-locality/local/point.md)。取有限分片以共用支撑，壳代表关于点位置在上确界中光滑。通量对这种固定支撑的代表是到二次空间的有界线性映射，紧区由[通量 (1)–(2)](../../20261211-conformal-locality/choice/comparison/flux.md)，远区由 (3)。所以可微分、积分并使用 (2)。$m_t(f)$ 的识别用 [t13s 真面半群](../../20261211-tangent-uniqueness/fk/sharp.md)。

以下证明第一极限和 $\|t U''_t(f)\|_2\le C_f$。用以 $r$ 为单位的二幂分割处理 $|x-y|\ge Kt$，$K$ 是充分大固定数，最内档把 $|x-y|\le 2Kt$ 合在一起，大小按 $t$ 计。对每一档，把标记端换成
$$
       Z_{x,t}^{(j)}=\frac{t^j}{g(t)}\,\partial_t^j X(x,t),
                       \qquad j=0,2 .
$$
这里只在磁端微分，不微分二幂分割、$g$ 或法向权。取 $j=0$ 时对应 $U_t/t$，取 $j=2$ 时对应 $t U''_t$；两种都另乘 $g(t)/t$。

* 在 $r\ge Kt$ 的各档，[磁标记稿 (1)–(5)](aperture.md) 的一致上盖、挖孔及协方差估计仍成立，$h$ 用 $t$。为核对这一点，在原格先用任意有界局部读数替代 $Z^{(j)}$ 的壳代表，支撑在 $(x,t)$ 旁半径 $t/4$ 内，上确界由固定常数控制。它对半宽 $c r$ 的侧顶面振幅至多常数乘[点标记 (5)](../../20261211-ising-c4-03-even-channel/mark.md)的近端振幅。证明是在高 $C t$ 的小半盒侧顶面先做预测，由 [05 全记录相对影响 (1)](../../20261211-ising-c4-05/oscillation.md) 以远端事件作外读数，比较两份侧顶面图样时用相对密度和固定倍 Harnack。也可直接用该稿 (1) 后的内外表差，内端取原有界读数，外端取侧顶面事件。这里近端振幅可取只读内底面的版本，与标准正窗协方差双向可比。先给同一个 $c r$ 半盒的侧顶壁，再改变远底面，前稿最后一节的 $I_h,U_h$ 均保留。于是各估计对有号壳代表仍成立。可先对有限个 $x$ 取和，用固定正尺度的整面及片迹强收敛。近端振幅的二次积分对连续 $x$ 用与标准正窗的比较及曲线稿 (3)；若用 Riemann 和逼近，先固定 $t,r$ 再细分，振幅此时有固定上盖，近对角收敛无碍。
* 在最内档按 $t$ 换元。磁端有界且离面正距，$x$ 和 $y$ 的水平支撑允许重叠。在高度小于磁端高度余量一半的各层，同样可用贴面偶块及守恒，按[通量 (1)–(4)](../../20261211-conformal-locality/choice/comparison/flux.md) 得到单位尺度的一致二次上盖。在另一远片开孔的费用仍多 $(1+d)^{-2p}$，这里补充说明。用[磁标记稿最后一节](aperture.md)的 $l_0$，取内读数为磁壳代表本身，$U_h$ 用常数。此时 $l_0$ 只读大盒侧顶面和内圈以外底面。磁壳与各贴面格保持正距，故每组改权仍可套用 [05 外部权 (1)](../../20261211-ising-c4-05/energy/block.md)。$L_q$ 对孔外函数的零配对与水平分离无关。因而在单位尺度的小片和上也有相同的协方差上盖。
* 由此两种情况均得到[速度 (6)](velocity.md)的每档代价，最内档为 $C_f t g(t)$。故 $\|t U''_t(f)\|_2$ 一致有界。对 $U_t/t$，去掉任意小的两头后只剩有限个固定分离档。在这里可以把近面正窗改成点磁端。具体地，[磁标记稿 (6)](aperture.md) 中的 $\Gamma_\xi(A_h^x,H_x)$ 换成 $\Gamma_\xi(X(x,t)/g(t),H_x)$。按 [07 贴面入口 (6) 及其后](../../20261211-ising-c4-07-radial-comparison/shell/entrance.md)，后一条件协方差乘 $g(t)/(2t)$ 后按光滑紧支面权取二次极限给同一 $M_1$；相对响应的极限也相同。这里先保留固定正高度的应力壳端，故只需该稿中磁点与窄正窗的替换步骤。亦可先用中心在高度 $t$ 的标准径向窗，最后用 [05 单梯度 (2)](../../20261211-ising-c4-05/energy/rank.md) 的同盒正窗比较换成点。镜像差现在为 $2t a_1+O(t^2)$，恰与新系数相合。应力端的高度再用[磁标记稿 (5)](aperture.md)送到零。故逐个固定分离档得到 $J(W_r)/2$，可和尾给第一极限。

最后以 $\delta t$ 为步长取向前差分，$\delta\in(0,1)$。导数与差分差的二次范数至多 $C_f\delta$，固定 $\delta$ 时差分趋于 $V(f)$，故 (4) 的第二极限也成立。

## 弱对易子

在有界紧支正高度读数的预测域上定义
$$
         \mathfrak c(u,v)=\langle Q u,A v\rangle
                                      -\langle A u,Q v\rangle .
$$
这是把 $[A,Q]u$ 与 $v$ 配对的弱式。固定该域内任意 $v$，则
$$
   \boxed{\qquad
           \lim_{t\downarrow0}\mathfrak c(m_t(f),v)
                   =\langle\overline{\mathscr A}\xi(f),v\rangle .
           \qquad}                                                 \tag{5}
$$
把 (2) 在每个 $x$ 展开。共同的 $A$ 与自己给零；$B_i$ 项由 [05 二阶型 (6)](../../20261211-ising-c4-05/energy/second.md) 的 $[A,B_i]=\partial_i$ 给 $-\sum_i\langle m_t(\partial_i(x_i f)),v\rangle$。$Q_x$ 项用对称性及 $A m_t=-\partial_t m_t$，得到
$$
       \mathfrak c(m_t(f),v)
          =\langle U_t(f), A v\rangle
             +\langle U'_t(f)+m_t(\mathscr L f),v\rangle .
$$
由 (4) 与真面半群强连续性，得 (5)。

这里的 (5) 只固定另一端，并没有证明 $Qm_t(f)\in\operatorname{Dom}A$，也不识别两个算子乘积的强极限。即使 (1) 可闭，仍需控制它作用在局部面函数时是否保持支撑。
