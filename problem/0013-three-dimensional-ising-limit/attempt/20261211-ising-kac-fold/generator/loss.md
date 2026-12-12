# 二次位置权的正损失及其零高度导数

**范围。** 用[强入口 (1)](strong.md)、[响应偏移 (1)–(3)](offset.md)、[07 标记闭型的第一段](../../20261211-ising-c4-07-radial-comparison/shell/transfer.md)、[05 正梯度及能量](../../20261211-ising-c4-05/energy/normal.md)、[刚体通量](../../20261211-conformal-locality/choice/comparison/flux.md)、[t13s 磁质量谱](../../20261211-tangent-uniqueness/rigidity/inverse.md#切线上的三个量)及[谱锥](../../20261211-tangent-uniqueness/fk/single.md)。所用各稿保持其候选状态。正交投影步骤参照 t13s 在应力迹上的[反对称检测 (2)–(3)](../../20261211-tangent-uniqueness/shell/stationary/circulation.md)。本页处理翻号奇的真磁读数，其零高度向量不在物理型域内。没有使用 07 的额外入域条件。

## 物理梯度与一次位置

沿用偏移稿的固定参考 $H$ 和 $M$。写 $\mathcal H=L^2(\pi)$，$D$ 是闭的物理梯度，$\operatorname{Dom}D=\operatorname{Dom} A^{1/2}$，
$$
     D u_F(y)=b_F(y),\qquad
      \mathcal E=L^2(\pi(d\xi)M(dy)),\qquad
      \Pi=\operatorname{proj}_{\overline{\operatorname{Ran}D}} .
$$
$Y_i$ 为 $\mathcal E$ 上的乘子 $y_i$。置 $\partial_i$ 为支撑向第 $i$ 方向平移的实导数，故 $\partial_i \xi(f)=\xi(-\partial_{x_i}f)$。平移生成元的平方和写作 $-|p|^2$。令
$$
             u_t(f)=P_t\xi(f),\quad P_t=e^{-tA},
             \qquad B_i=L_{y_i}\qquad(i=1,2).
$$
$t>0$，$f$ 初取光滑紧支。用物理法向一次权作刚体旋转得到
$$
           B_i u_t(f)=A u_t(x_i f)+t\partial_i u_t(f).             \tag{1}
$$
具体地，$-B_i$ 使正高度点按速度 $(v_3,v_i)=(x_i,-t)$ 移动，用[07 真面重心 (1)](../../20261211-ising-c4-07-radial-comparison/shell/bridge.md)中同一个旋转即可。$A^{-1}\partial_i$ 在去常数空间有界，由谱锥。对 $u=u_t(f)$，
$$
         Y_i D u\in\mathcal E,\qquad
                     \Pi Y_i Du=D A^{-1}B_i u .                    \tag{2}
$$
首句可将 $Y_i$ 分为 $x_i$ 和 $y_i-x_i$，前项用真面能量，后项用下节 (6) 的绝对值上盖。次句按能量公式与预测梯度配对，左边得到 $\langle B_i u,u_G\rangle$，右边也如此。由 (1)，$A^{-1} B_i u$ 在物理型域，故投影成立。

## 二次位置的正余项

在上述 $u_t(f)$ 的线性域定义
$$
    W u=L_{|y|^2}u-\sum_i B_i A^{-1} B_i u .
$$
二次权以大圆盘截断，$L_{|y|^2}u$ 在 $\mathcal H$ 的强极限由[强入口](strong.md)末段和 (1) 得到，亦可先逐点以 $|y|^2=|y-x|^2+2x\cdot y-|x|^2$ 计算。截断中心改变一段固定有界距离时，余项支在同阶远环，尺度范数至多固定倍半径平方，同一尾界适用。后一项中的 $B_i$ 取正高度预测上对称算子的闭包。它确实可作用于 $A^{-1} B_i u$，见下节。于是
$$
  \boxed{\qquad
       \langle v,W u\rangle
         =\sum_i\langle(1-\Pi)Y_i Dv,(1-\Pi)Y_i Du\rangle_{\mathcal E} .
       \qquad}                                                     \tag{3}
$$
先以非负截断将二次法向权配对写成两个一次位置向量的内积，再用 (2) 即得。$W$ 对称非负。这里的初始定义域未必在整个 $\mathcal H$ 中稠密，也未取任何自伴延拓。其向量值允许在磁正高度线性张成以外。

有两个定量结论。首个是任一光滑实 Schwartz 窗 $f$ 下的强极限与严格正损失，
$$
 \boxed{\begin{aligned}
     \frac{W u_t(f)}{2t}
         &\longrightarrow V(f)-V_0(f)\quad\text{于 }\mathcal H,\\
        V_0(f)&=\left(1-\frac{|p|^2}{2 A^2}\right)\xi(f),\\
     \langle u_t(f),W u_t(f)\rangle
        &= j_X(t)\|f\|_{L^2(d^2x)}^2+O_f(t^{5/2}g(t)),\\
     j_X(t)&\asymp t^3g(t)^2 .
 \end{aligned}}                                                    \tag{4}
$$
误差是严格低阶，因 $\sqrt t\,g(t)\to\infty$。第二个是任意正高度下与真面线性窗的精确正交，
$$
             \boxed{\quad \langle \xi(h),W u_t(f)\rangle=0 .\quad}  \tag{5}
$$
这两式不要求该切线有尺度律。特别，(4) 末两行的严格损失不能本身作为非尺度性的判定。

## 严格损失的主项

置
$$
        R_t(f)(y)=\int (x-y) f(x) B_t^x(y)\,d^2x .
$$
按[偏移稿 (2)](offset.md)分档 $d=t,2t,\ldots$。每档绝对积分的 $\mathcal E$ 范数至多 $C t\sqrt d\,g(d)\|f\|_{L^2(d^2x)}$。若将 $f(x)$ 换成 $f(x)-f(y)$，则上盖中的窗范数可换成 $\min(2\|f\|_2,2d\|\nabla f\|_2)$，中心圆盘允许固定倍数。确实展开平方后，$B_t^x(y)B_t^w(y)M(dy)$ 的平均密度在固定 $x-y,w-y$ 后与 $y$ 无关。先把这两个差作为积分变量，再对 $y$ 用 Cauchy 以及平移差的二阶范数上盖，余项正是偏移稿的单环。故按 $\alpha>1/2,\ \beta<3/4$，对 $t\le1$，
$$
 \begin{aligned}
         \|R_t(f)\|_{\mathcal E^2}&\le C t^{3/2} g(t)\|f\|_2,\\
       \|R_t(f)-f J(t,\cdot)\|_{\mathcal E^2}&\le C_f t .          \tag{6}
 \end{aligned}
$$
第一式亦适用于取绝对值的积分。第二式的小环多一个 $d$，大环直接求和。故 $R_t(f)$ 的平方范数给出 (4) 的主项与所示误差。再由 (1)–(3)，
$$
     \langle u_t(f),W u_t(f)\rangle
        =\|R_t(f)\|_{\mathcal E^2}^2
                 -t^2\sum_i\|A^{-1/2}\partial_i u_t(f)\|_2^2 .
$$
被减项至多 $t^2\langle\xi(f),|p|\xi(f)\rangle=O_f(t^2)$，只用谱锥和面磁窗的平移导数，故可放入误差。这证明 (4) 后半。

## 磁质量变量中的计算

取 $\widehat f(p)=\int e^{-ip\cdot x}f(x)\,d^2x$。按照 t13s 的质量谱，$K(r)=(4\pi r)^{-1}\int e^{-mr}d\rho(m)$，$d\rho$ 是相应 Stieltjes 测度按正平方根的像。令
$$
         a=(m^2+|p|^2)^{1/2},\qquad
               d\nu=\frac{d^2p}{(2\pi)^2}\frac{d\rho(m)}{2a}.
$$
将体二点的动量密度 $(m^2+|p|^2+p_3^2)^{-1}$ 在法向求逆变换即得，全部 $u_t(f)$ 及 $\xi(f)$ 的内积等于 $L^2(\nu)$ 中 $e^{-ta}\widehat f(p)$ 的内积，包括 $t=0$。$A$ 在该闭张成上对应 $a$，$\partial_i$ 对应 $-ip_i$。以下只对这些向量及其已证收敛的极限使用该表示。(1) 中 $B_i$ 恰是 $ia\partial_{p_i}$。

确证 (3) 所需的算子域。由 (1) 只须处理
$$
            A^{-1}\partial_i u_t(f)=\int_t^\infty\partial_i u_r(f)\,dr .
$$
上式在 $B_i$ 图范数收敛。$r\ge1$ 时 $\|u_r(h)\|_2\le C_h g(r)$，用两枚相隔 $2r$ 的磁窗及径向二点即可。每次作用 $A$ 或 $\partial_i$ 可按谱锥多取 $O(1/r)$，先留一半高度。故由 (1)，$\|\partial_i u_r(f)\|_2+\|B_i\partial_i u_r(f)\|_2\le C_f g(r)/r$。有限高度的图连续性也由 (1) 得出。可在谱变量中先对有限区间微分，再用图收敛取极限。因此 $\sum B_i A^{-1} B_i u_t(f)$ 对应 $-a\Delta_p(e^{-ta}\widehat f)$。

另一方面，
$$
  C_t(f)=L_{|y|^2}u_t(f)-2\sum_i B_i u_t(x_i f)+ A u_t(|x|^2 f).
$$
减去 $W u_t(f)$ 后，全部 $\widehat f$ 的导数项相消，剩下的磁谱表示为
$$
 \begin{aligned}
      -a(\Delta_p e^{-ta})\,\widehat f
         &=t e^{-ta}
             \left(2-\frac{|p|^2}{a^2}-\frac{t |p|^2}{a}\right)\widehat f .
                                                                    \tag{7}
 \end{aligned}
$$
除以 $2t$ 后各乘子一致有界，强趋 $V_0$。由[强入口 (1)](strong.md)即得 (4) 首式。对固定 $t$，以上向量与范数界对 Schwartz 窗均由紧支逼近传递。

为证 (5)，对 $u_s(h)$ 用 (3) 和 Cauchy，再按 (4) 后半送 $s\downarrow0$。这也说明为什么 (4) 的强入口中不能只保留常数乘原磁场。事实上 $V_0$ 和 $V$ 有同一个面磁线性投影，但 $V_0$ 是带物理时间谱乘子的磁向量。

## 单窗符号还需比较的两个量

令 $b=|p|^2/a^2$，$\phi$ 为标准高斯面窗，$F$ 如[弱交换稿](commutator.md)。由谱表示按 $p\mapsto e^{-u}p$ 换元，密度的一阶对数导数为 $-2+b$，二阶对数导数为 $-2b(1-b)$，都在 $u=0$ 取值。故
$$
 \begin{aligned}
   \tfrac14 F''(0)&=\|V_0(\phi)\|_2^2-\tfrac12 I,\qquad
     I=\int b(1-b)|\widehat\phi|^2\,d\nu>0,\\
   \boxed{\quad Z(0)
      =\|U\|_2^2-\langle U,b\,\xi(\phi)\rangle+\tfrac12 I ,
       \qquad U=\lim_{t\downarrow0}\frac{W u_t(\phi)}{2t} .\quad}     \tag{8}
 \end{aligned}
$$
这里 $b\,\xi$ 表联合谱演算的向量。$I>0$ 因磁质量谱有正质量部分，纯零质量与严格超过 $1/2$ 的滑动幂不合。第二式用 (5) 的 $\langle U,\xi(\phi)\rangle=0$。于是欲得 $Z\le0$，只需也必须跨过下列估计，
$$
   \lim_{t\downarrow0}\frac1{2t}
       \int_0^\infty s\,\langle W u_t(\phi),u_s(-\Delta\phi)\rangle ds
                              \ \ge\ \|U\|_2^2+\tfrac12 I .        \tag{9}
$$
积分向量恒等式 $\int_0^\infty s\,u_s(-\Delta\phi)ds=b\,\xi(\phi)$ 来自谱和上述大高度估计。这里固定 $t$ 后只用 $W$ 在正高度的定义。(3) 给对角正性，(4) 给严格的对角主项。(9) 还比较不同高度并插入了 $-\Delta$。这两个步骤都不能从严格的对角主项直接推出。
