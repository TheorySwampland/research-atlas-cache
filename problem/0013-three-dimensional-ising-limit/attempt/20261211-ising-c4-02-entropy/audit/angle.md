# 一阶型在角平均后的强导数

本端 ising-c4-02，Lacia。条件推导。取 [跨楔二次域及法向半阶](../review/domain.md#记号与结论) 和 [08 截锥 (2)](../../20261211-ising-c4-08-even-spectrum/parabola.md#几何生成元) 为输入。这里不要求单角的一阶自伴性，不使用全局伸缩酉。

## 定量结论

按 $2du\,dv-dy^2$ 坐标，$n=(\cos\theta,\sin\theta)$，$e=(-\sin\theta,\cos\theta)$。令 $P^0,\mathbf P$ 为能量、空间动量，联合谱在正锥内，
$$
  a_\theta=(P^0+\mathbf P\cdot n)/\sqrt2,\quad
  b_\theta=(P^0-\mathbf P\cdot n)/\sqrt2,\quad
  k_\theta=\mathbf P\cdot e .
$$
在这些方向上取截锥 $Q_\theta=b_\theta(Y_\theta^2+h_\theta)$。$x$ 是任意紧局域有界 Poincaré 平滑算子作用于真空，允许有限和与有限乘积。对 $\chi\in L^2(S^1)$，定义
$$
      F_x(\chi,t)=\int\chi(\theta)e^{it a_\theta}
                Q_\theta e^{-it a_\theta}x\,\frac{d\theta}{2\pi} .
$$
则 $F_x(\cdot,t)$ 是从 $L^2(S^1)$ 到 Hilbert 空间的紧算子，在紧 $t$ 区间按算子范数连续可微。记
$$
              2 D[\chi]x=\left.\frac d{dt}F_x(\chi,t)\right|_{t=0}.
$$
它在共同测试域上按弱对易子等于 $\int\chi(\theta)i[a_\theta,Q_\theta]x\,d\theta/(2\pi)$。若 $\chi$ 为实，则 $D[\chi]$ 在该域对称，因而可闭。对固定 $x$，
$$
            \|D[\chi]x\|\le C_x\|\chi\|_2,\qquad
            \|D[e^{im\cdot}]x\|\longrightarrow0\quad(|m|\to\infty).
                                                                         \tag{1}
$$
常数可由下列式 (2) 的左端上界给出。此处一阶型是 [径向稿](../loss/radial.md) 的物理全空间 $D$，包含横向项。没有把角平均的强导数当作固定方向的强导数。

## 统一的图界

在任意固定紧 $t$ 区间，写 $v=e^{-it a_\theta}x$。则
$$
 \sup_{t,\theta}\left(
     \|Q_\theta v\|+\|Q_\theta a_\theta v\|
      +\|(1+b_\theta+|k_\theta|)\sqrt{a_\theta}Q_\theta v\|
                         \right)<\infty.                             \tag{2}
$$
将方向转回零角后，这些测试及其 Poincaré 导数均在固定有界区域，支撑和每个固定的群光滑半范数一致有界。由 [模尾](../domain.md#实时间光滑窗) 和 [法向半阶](../review/domain.md) 得前两项、第三项不带权版本，以及把 $v$ 换成 $b_\theta v,k_\theta v$ 后的同一上盖。$b_\theta$ 与 $Q_\theta$ 强对易。横向用
$$
   k_\theta Q_\theta v=Q_\theta k_\theta v-2i b_\theta Y_\theta v .
$$
右端第二项中 $b_\theta Y_\theta$ 是零旋转生成元，其作用于平滑局部测试仍有任意固定阶平移矩。横向等式可先把 $k_\theta$ 平移群作用到 $v$，在 $Q_\theta$ 图范数内取差商。具体地，$Q_\theta$ 作用于平移后的 $k_\theta v$ 一致有界，且对再作一次横向导数仍成立，所以由有界谱带逼近及微积分可作图导数。再用 $Y=i\partial_k$ 的横移共轭式即可。因 $a_\theta,k_\theta$ 强对易，这证明 (2)。

上述图向量在转回零角后随测试连续。对含 $\sqrt a Q$ 的向量，将 [半阶估计 (1)](../review/domain.md#记号与结论) 用于两个测试之差。其 $a$ 图差趋零，$Q^2$ 范数差有一致上盖，所以右边趋零。只有 $Q$ 图时用 $\|Q w\|^2\le\|w\|\|Q^2w\|$。最后将方向酉转回。因而 (2) 中各图向量在任一紧参数集上，$P^0>N$ 的尾范数一致趋零。

## 角窗支付一个半阶

对每个实正锥动量 $(p^0,\mathbf p)$ 有
$$
           \int_{S^1}\frac{a_\theta}
              {(1+b_\theta+|k_\theta|)^2}\,\frac{d\theta}{2\pi}
                                    \le C .                          \tag{3}
$$
若 $|\mathbf p|\le p^0/2$，用 $b_\theta\ge p^0/(2\sqrt2)$。其余部分 $a_\theta\le C |\mathbf p|$，而
$\int(1+|\mathbf p|^2\sin^2\theta)^{-1}d\theta/(2\pi)=(1+|\mathbf p|^2)^{-1/2}$。故 (3) 包括质量零在内。同样的估计只用 $b_\theta$ 会损失一个平方根。

设 $P_N=\mathbf1_{P^0\le N}$，$v_\theta$ 为可测向量族。对任一能量谱带投影 $P$ 有
$$
  \left\|\int\chi(\theta) P a_\theta v_\theta\,\frac{d\theta}{2\pi}
          \right\|^2
     \le C\int |\chi(\theta)|^2
         \|P(1+b_\theta+|k_\theta|)\sqrt{a_\theta}v_\theta\|^2
                         \frac{d\theta}{2\pi}.                       \tag{4}
$$
可先在有限能带，把另一槽单位测试乘 $\sqrt{a_\theta}/(1+b_\theta+|k_\theta|)$，在角变量上取 Cauchy–Schwarz，再用联合谱定理和 (3)。

对 $P_N F_x$ 逐角微分，令 $v_\theta=e^{it a_\theta}Q_\theta e^{-it a_\theta}x$。导数两项分别是 $i P_N a_\theta v_\theta$ 和 $-i P_N e^{it a_\theta} Q_\theta a_\theta e^{-it a_\theta} x$。内槽的 $Q_\theta$ 图导数与上节完全相同，由第二法向导数的 $Q_\theta$ 图一致界得出。两项在有限带上对 $\chi$ 均是 Hilbert–Schmidt 积分算子。第一项用 (4) 及 (2) 后的一致尾界，第二项直接用同一尾界，得导数按算子范数局部一致收敛。未微分的算子也如此。故极限按算子范数连续可微，导数是紧算子。这证明 (1)。

## 范围

$\|D[\chi]x\|$ 中的上盖依赖 $x$ 的局部光滑控制。它给 $t\mapsto F_x(\chi,t)$ 在没有单角导数时的强微分，不给 $\chi$ 逼近点质量时的一致上盖，也没有把它认成伸缩生成元。
