# 一枚正高度磁点的二次位置权检验

取[统一谱隙 (1)–(3)](trap.md)中的自伴算子 $T_{r,x}$。令 $u_r^x$ 为磁点 $X(x,r)$ 在真面迹上的预测，以[分离点壳][point]解释。它是有界、翻号奇的面函数，
$$
           \|u_r^x\|^2=K_X(2r)>0 .
$$
本文还用 t13v [速度强入口 (1)][strong]及[逐槽判据 (4)–(5)][velocity]、t13t [迹与共形提升][trace]及下引各稿。跨切线的充分性采用主端所列的 [07 尺度律后消漂][selection]候选链。均未作独立复核。

## 固定尺度的标量判据

对任一实际切线，取 $T=T_{1,0}$，$u=u_1^0$。考察无源型值与将 $u$ 作为静态势得到的响应，
$$
          A_X=\langle u,T u\rangle,\qquad
          B_X=\langle u,T^{-1}u\rangle .
$$
按[统一谱隙 (3)](trap.md)，$B_X$ 是简单真空本征值对该势的负二阶导数之半。恒有 $A_X B_X\ge K_X(2)^2$。下列单向上盖与完整 C 等价，
$$
 \boxed{\qquad A_X B_X\ \le\ K_X(2)^2
                   \qquad\text{对每条实际切线}.\qquad}             \tag{1}
$$
换磁单位不改变检验。这里的一个位置同时指定了二次权的中心和正高度插入的水平坐标。等价地可用无逆的弱式，对所有有界正高度紧支读数的中心化预测 $v$ 要求
$$
       A_X|\langle u,v\rangle|^2\le
                   K_X(2)^2\,\mathfrak t_{1,0}(v).                 \tag{2}
$$
由型域的定义这些向量是型核，取上确界即可。等号条件为 $u$ 本身是 $T$ 的本征向量，因为这是 $T^{1/2}u$、$T^{-1/2}u$ 的 Cauchy 不等式。没有要求它是最低的非真空态。

## 从饱和到尺度律

若 (1) 在每条实际切线上成立，则在任一固定切线内有
$$
           T_{r,x}u_r^x=c(r)u_r^x\quad(r>0,\ x\in\mathbb R^2).
                                                                    \tag{3}
$$
事实上将长度 $r$ 作单位并重定标磁场，仍为实际切线。按[能量位置换元][offset]或[应力的换元][stress]，$H$ 在新单位下对应 $rH$，$L_{|y|^2}$ 对应 $r^{-1}L_{|y|^2}$。平移给所有 $x$，$c(r)$ 不随 $x$ 变。由[统一谱隙](trap.md)有 $c(r)\ge1/2$。

写 $Q_x=L_{|y-x|^2/2}$。以实光滑紧支面窗 $f$ 乘 (3) 并积分，得
$$
      r^{-1}\int f(x)Q_x u_r^x\,d^2x
          =c(r) P_r\xi(f)-\tfrac12 rH P_r\xi(f) .                  \tag{4}
$$
左边按[速度强入口][strong]在 $r\downarrow0$ 时二次强趋于真面单磁腿速度 $V(f)$。右边第二项强趋零，因为 $rH P_r$ 一致有界且逐谱点趋零。先对一枚非零非负面窗与 $\xi(f)$ 配对，得到 $c(r)$ 在零端有有限极限 $\Delta$。代回所有 $f$ 给 $V=\Delta\xi$。由[逐槽判据][velocity]得到该切线有尺度律。全部实际切线都有尺度律后，按 [07 消漂][selection]及其前提得到 C。

事实上只要对每条固定切线有一列 $r\downarrow0$ 满足 (3)，并且允许把 (3) 的右端加上二次范数为 $o(1)$ 的绝对误差，就可沿该列重复 (4)。若只知相对误差趋零，不能直接这样代入，因为 $\|u_r^x\|=g_X(2r)$ 发散。

## 有尺度律时的正高度等式

固定有尺度律的切线，磁维数 $\Delta$。主张对每一 $r>0$，
$$
              L_{|y|^2}u_r^0=2r\Delta u_r^0-r^2H u_r^0 .             \tag{5}
$$
这给 (3) 及 (1)。证明须兼顾真空扣除，下面只与有界紧支面柱函数 $v$ 配对，先取实数值。

设 $\mathcal T_{33}$ 为 t13t 的应力分量。用 $\chi_R$ 表半径 $R$ 的光滑截断。由[通量 (1)][flux]和[二次权通量 (3)](../traceprobe/bracket.md)，
$$
 \langle v,L_{|y|^2}u_r^0\rangle
    =-\lim_{R\to\infty}\lim_{s\downarrow0}\int |y|^2\chi_R(y)
          E[\mathcal T_{33}(y,s)\,(X(0,r)-X(0,-r))\,v]\,d^2y .
                                                                    \tag{6}
$$
正高度 $s<r/4$，真面分隔将扣掉的条件均值项恰换成反射磁点。对远距 $d$ 的二幂环，$s$ 小于 $r/4$ 时可在应力处用半径 $c d$ 的壳，中心化翻号偶、上确界 $O(d^{-3})$。磁点用固定壳，$v$ 在固定紧集内。由[翻号偶相对混合][even]，乘权后整环费用 $O_{r,v}(d^{1-2\alpha})$，其中 $\alpha>1/2$。故可先在每个 $s>0$ 取无截断积分，再送 $s\downarrow0$。这里没有把单独的二次权真空预测断言为全空间二次向量。

在三维坐标 $(y,t)$ 取以高度 $s$ 为基准的无穷小共形速度
$$
          w(y,t)=(-2(t-s)y,\ |y|^2-(t-s)^2),\qquad
          \lambda_w=\operatorname{div}(w)/3=-2(t-s).
$$
在离 $s$ 的很窄高度带将该速度从下方零平滑升到上方全值。由[分离 Ward][ward]及[迹判据最后一节][trace]，上升带的应力配对就是位于上方的磁插入按 $w\cdot\nabla+\Delta\lambda_w$ 的响应之和。说明此处的使用方式。大截断的费用由该稿给 $O(R^{1-2\alpha})$。离开上升带及插入邻域，速度的应变只有迹，在有尺度律时不贡献。磁点处改成平移及反对称一阶部分，恢复窄窗的代价按该稿局部接触计算恰给 $\Delta\lambda_w$。在上升带的应变中，除零迹项外只余高度截断导数乘 $w$ 与法向的对称积。缩窄带宽，在高度 $s$ 有 $w_\parallel=0,w_3=|y|^2$。这给所用的面通量，正负号与[常权 (8)][flux]相同。整个步骤可先对分离磁多项式作，低于上升带的 $v$ 只作旁观读数。取面窗积分时用分离应力壳、磁点壳及 Wick 的面可积上盖；由指数矩和有界柱函数逼近传到上述 $v$。在任一固定 $s>0$，窄带与底面有正距。

故 (6) 内无截断积分的负高度磁点部分为零，正高度部分为
$$
       \big[-(r-s)^2\partial_r-2(r-s)\Delta\big]\,
                                  E[X(0,r)v] .
$$
由 $\partial_r u_r^0=-H u_r^0$ 和 (6) 的负号得 (5)。有界紧支面柱函数在二次空间中稠密，故是向量等式。

C 若成立，唯一归一切线伸缩后仍为同一条归一切线。乘性和连续性给尺度律，故 (5) 适用。当前缺口仍为 (1) 的上盖或足以使 (4) 右边误差消失的估计。

[point]: ../../20261211-conformal-locality/local/point.md
[strong]: ../../20261211-ising-kac-fold/generator/strong.md
[velocity]: ../../20261211-ising-kac-fold/generator/velocity.md
[trace]: ../../20261211-conformal-locality/stress/trace.md
[selection]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[offset]: ../../20261211-ising-kac-fold/generator/offset.md
[stress]: ../../20261211-conformal-locality/stress/separated.md
[flux]: ../../20261211-conformal-locality/choice/comparison/flux.md
[even]: ../../20261211-conformal-locality/field/base.md
[ward]: ../../20261211-conformal-locality/stress/ward.md
