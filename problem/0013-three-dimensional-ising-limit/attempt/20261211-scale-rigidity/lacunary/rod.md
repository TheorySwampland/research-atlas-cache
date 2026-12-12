# 有号平行线的伸长不等式不损失发散的二次项

在[单轴实源 (1)–(4)](real.md)的候选前提外，采用[曲线扣除 (1)–(2)](../line/entire.md)、[有限实非零性 (2)](../line/energy.md)及[面迹传递][trace]。最后一节另用[点源转移 (1)–(3)](../line/transfer.md)、[能量域分离 (5)](../line/short.md)。不假设在一条线上存在未扣除二阶项的线性迹。

## 平行线与正则化

取有限多个互异的横向位置 $x_j\in\mathbb R^2$，有号实线窗 $h_j$ 有界、分片 Lipschitz、紧支，有限个分片，均以零延拓。记
$$
 \begin{aligned}
   \mathscr D(h)&=\tfrac14\iint(h(t)-h(s))^2 K_X(|t-s|)\,dt\,ds,\\
   C_{jl}&=\iint h_j(t)h_l(s)
                K_X(\sqrt{|x_j-x_l|^2+(t-s)^2})\,dt\,ds
                                      \qquad(j\ne l),\\
   m_h&=\sum_j h_j(t)dt\,\delta_{x_j}(dx),\\
   I_X(h)&=\sum_j\mathscr D(h_j)-\sum_{j<l} C_{jl}
                                   -\log\widehat Z_X(1;m_h).
 \end{aligned}
$$
横向位置表在 $I_X$ 中略去。单线时即为[原格轴能量 (1)](../line/energy.md)。异号窗的 $\widehat Z_X(1;m_h)>0$ 用引稿 (2) 的完整扣方差比较，在原格先施加有号的全表，再传递四阶项。设 $\lambda=q^{-1/2}$，$h^\lambda(t)=h(t/\lambda)$，

$$
           J(q,h)=\sqrt q\, I_X(h^\lambda),\qquad q>0.
$$
**结论。** $J$ 随 $q$ 非减且凹。可保留两端整面信息。具体地，取 $[a,b]$ 包含线窗表时间支撑，用下文的方式定义在时间 $\lambda a,\lambda b$ 的两份倾斜面边际 $\pi_{\ell,q}$，$\ell=a,b$。令
$$
        E_q=\sum_{\ell=a,b}\operatorname{Ent}(\pi_{\ell,q}\mid\pi),
$$
$\pi$ 为真面律。若 $q_1>q_2>0$，则
$$
    \boxed{\quad
      J(q_1,h)-J(q_2,h)
                        \ge\tfrac12(\sqrt{q_1}-\sqrt{q_2})E_{q_1} .
    \quad}                                                         \tag{1}
$$
若 $0<\theta<1$，$q_*=\theta q_1+(1-\theta)q_2$，则
$$
 \boxed{\quad
      J(q_*,h)-\theta J(q_1,h)-(1-\theta)J(q_2,h)
               \ge\tfrac12(\sqrt{q_*}-\theta\sqrt{q_1}
                                 -(1-\theta)\sqrt{q_2}) E_{q_*}.
   \quad}                                                          \tag{2}
$$
特别是每个 $E_q$ 均有限。对任意固定横向点表及固定 $h$，没有按线长度或横向磨光支付额外误差。允许同时改变一份有界面势而保留联合凸性，见下文。这里不改变线窗强度。

## 二次项消去

以横向的紧支非负光滑概率核 $\rho_\epsilon$ 磨光，定义
$$
 \begin{aligned}
   f_\epsilon(t,x)&=\sum_j h_j(t)\rho_\epsilon(x-x_j),\\
   K_\epsilon(v)&=\iint \rho_\epsilon(x)\rho_\epsilon(y)
                       K_X(\sqrt{|x-y|^2+v^2})\,dx\,dy,\qquad
   c_\epsilon=\tfrac12\int_\mathbb R K_\epsilon(v)\,dv .
 \end{aligned}
$$
对每个 $\epsilon>0$，$c_\epsilon$ 有限，由[单轴几何稿](clock.md)的 $J$ 核上盖。对单条线的自配对，按[轴能量稿](../line/energy.md)的平方差恒等式，
$$
 \frac12\iint h_j^\lambda(t) h_j^\lambda(s)K_\epsilon(t-s)\,dt\,ds
      -\lambda c_\epsilon\int h_j^2
          \ \longrightarrow\ -\mathscr D(h_j^\lambda).
$$
极限由 $K_\epsilon(v)\lesssim |v|^{-2\beta}$ 于 $0<|v|\le1$，及远尾 $O(|v|^{-2\alpha})$ 支配。对每枚跳跃，距离 $v$ 时能跨过该点的时间集长度至多 $|v|$。横向不同的线无同点问题。扣方差后按[曲线收敛](../line/entire.md)传递得到
$$
          P(q,f_\epsilon)
            - c_\epsilon\sum_j\int h_j(t)^2\,dt
                             \ \longrightarrow\ -J(q,h).            \tag{3}
$$
这里 $P$ 是[实源稿](real.md)里除以 $\lambda$ 的量，发散项对所有 $q$ **完全相同**。分片的 $h$ 先在固定 $\epsilon$ 用时间方向的有界光滑逼近，故 (3) 各左侧均可使用[实源稿](real.md)。

## 边际及额外的面势

在给定 $q$ 时，按 $\exp X(f_\epsilon(t/\lambda,x))$ 对整场作概率倾斜。两端边际对普通面律的密度在 $L^2(\pi)$ 各有极限，定义 $\pi_{\ell,q}$。事实上先取终点，在时间 $\lambda b$ 给定完整面，未归一权的条件均值乘以
$$
               \exp\left(-\lambda c_\epsilon\sum_j\int h_j^2\right)
$$
称为 $v_\epsilon$。由相对该面反射及分隔，$\langle v_\epsilon,v_\delta\rangle$ 等于原区间加反射区间的两份权相乘后的期望，分别用 $\epsilon,\delta$。两段内部分别用 (3) 的二次扣除。跨段二次项在公共端点的局部上盖为 $C(s+t)^{-2\beta}$，$s,t>0$ 是距端点的时间距离，因此可积。高阶部分对两份磨光合并后使用[曲线收敛 (1)](../line/entire.md)。故内积有共同极限，包括 $\epsilon=\delta$ 及两宽度互异，得强二次收敛。均值趋于 $e^{-I_X(h^\lambda)}>0$。起点相同。由相对熵下半连续、(3) 和[实源稿 (2)–(3)](real.md) 即得 (1)–(2)。

若另取有界的分片常量实面势 $W_t$，可将 (3) 中 $P$ 的指数改为
$$
          X(f_\epsilon(t/\lambda,x))+
                          \lambda\int_a^b W_t(\xi_{\lambda t})\,dt.
$$
扣除项不变。这样改后的 (3) 左侧仍有极限，它关于 $(q,W)$ 联合凸且对固定 $W$ 随 $q$ 非增。为证明极限，只须处理时间积分指数的固定阶。先在纯线倾斜下，对任意固定的中间面给出条件密度。把两份线权在该面切开，每份条件均值有刚证的二次收敛，故相乘再归一在一次范数收敛。对固定有限组时间的面三角多项式，联合倾斜矩按曲线收敛直接传递，跨线面二点可由面上 $2\beta<2$ 积分，不需令时间远离线窗。各面三角多项式生成稠密代数，每份有界可测面读数可在普通面律下用一致有界的三角多项式依概率逼近。具体先取有限坐标上的有界连续逼近，再在大紧方块内延成同上盖的周期函数并作 Fejér 逼近。每个单面密度在一次范数收敛，使这项逼近误差对足够小的磨光宽度一致。故可传递任一固定有限组有界面读数的乘积。对各时间积分及全部阶求和用确定上盖即可。由[实源稿 (4) 及其极限](real.md) 的联合凸性证毕。

## 单线分片常值时的严格性

只取一个横向位置 $x$，$h$ 为分片常值且不几乎处处为零。任一 $q>0$ 的两份端面边际都异于 $\pi$，故 (1)–(2) 的右侧在 $q_1\ne q_2$ 时严格正，第一式仍取 $q_1>q_2$。

确实，用[点源转移 (1)–(3)](../line/transfer.md)把上节 $v=\lim v_\epsilon$ 写成有限次
$S_{x,b}(t)=e^{-t H_{x,b}}$ 作用于 $\Omega=1$，顺序从较早区间作用到较晚区间。横向磨光改成该稿的 $\mathscr D$ 定标，其比值按本页的单线自配对公式趋一。删去末尾空时间的 $P_t$ 后，若输出是常数，则删前删后都必须是常数，由 $P_t$ 单射且保常数。保留的最后一段场值 $b$ 非零，长度严格正，所以输出属于 $\operatorname{Dom}(H_{x,b}^{1/2})$。若为非零常数，便与 $\Omega\in\operatorname{Dom}(H^{1/2})$ 及[能量域分离 (5)](../line/short.md) 矛盾。均值严格正排除零。起点用时间反射，证毕。

上述严格性是固定单位和**固定密度**的线窗在同一条实际切线上的伸长效应。尚未据此将不同格距列的线窗配分判定为相同。

[trace]: ../../20261211-tangent-uniqueness/fk/trace.md
