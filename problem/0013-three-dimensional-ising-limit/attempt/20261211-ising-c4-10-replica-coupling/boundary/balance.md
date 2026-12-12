# 回归和等维返回上的同高度有号量

ising-10（t17r）内部稿。沿用[单热波 (1)–(5)](heat.md)的候选条件，另用 t16w 的[中点上盖 (1)、(5)–(6)](../../20261211-conformal-locality/escape/length/upper.md)、[中点定标 (2)–(3)](../../20261211-conformal-locality/escape/length/README.md)、[可积轨道的端点](../../20261211-conformal-locality/escape/height/flux.md#轨道的有限变差)，02 的[端点回归 (1)、(6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)和[实中点绝对可积 (2)](../../20261211-ising-c4-02-entropy/glide/real.md)。未独立复查全链。

## 结论

取[热窗定标](heat.md#热窗定标)的 $\delta,A,h_X,D$。另以 $\nu(X)$ 表 t16w 的中点定标，写 $d(X)=\nu(X)-1/2$。在非固定的实际切线集 $S$ 上考虑两种伸缩不变测度 $m$。

* 若 C 失败，取 02 的非零回归测度。
* 也可只取一枚非固定切线 $X$，满足 $\int_0^\infty v_X(r)\,dr/r<\infty$，其中 $v_X(r)^2=r^6\langle\Theta(0)\Theta(r e_1)\rangle_X$。以 $s\mapsto\sigma_sX$ 推前整条实轴的 $ds$ 得 $m$。此时有唯一的短距和长距固定端点，维数记为 $\Delta_-,\Delta_+$。

定义
$$
 \begin{aligned}
     I(X)&=\frac{\pi D(X)}{h_X(1)A(X)},\qquad
     G(X)=\frac{\pi\|W_{1/2}^{\delta(X)}\|^2}{h_X(1)A(X)},\\
     B(X)&= I(X)+\partial_s|_0(d-\delta)(\sigma_sX).
 \end{aligned}
$$
则
$$
 \boxed{\qquad
      B=G+\dot d\in L^1(m),\qquad 0<\int G\,dm<\infty,\qquad
      \int B\,dm=
       \begin{cases}
          \int G\,dm &\text{回归测度},\\
          \Delta_+-\Delta_-+\int G\,dm &\text{单条轨道}.
       \end{cases}
       \qquad}                                                     \tag{1}
$$
因此**非固定而等维返回或反向连接**即 $\Delta_-\le\Delta_+$ 时，同高度的 $B$ 总量严格正，且 $I$ 的两端反常积分存在并等于同一正数。回归测度上 $I$ 的 [02 扩展平均 (7)](../../20261211-ising-c4-02-entropy/balance/return.md#正性和较弱的端点条件)也等于 $\int G\,dm>0$。下面另证 $I\in L^2(m)$，没有给出 $I$ 在无穷测度下的普通绝对可积性。

## 一份固定热波的上盖

两种测度都有 $\int_S v_X(1)dm<\infty$。单条轨道时它在 $S$ 上局部有限，因为两端趋固定点。设 $P(X)=P_X(1,1/2)$，$A_K(X)>0$ 是 t16w 中点定标的导数。由 02 的实中点估计，$P\in L^1(m)$。于是
$$
 \begin{aligned}
      P(X)-\frac{A_K(X)}{4\pi}\dot d(X)
          &=\mathcal R_{\nu(X)}(X,0)\\
          &=2\sqrt\pi\int_0^\infty
             v^{1/2} e^{-v}\|W_{1/(8v)}^{d(X)}\|^2\,dv\ \ge0
 \end{aligned}                                                       \tag{2}
$$
给 $(\dot d)_+\in L^1(m)$，因 $A_K$ 上下有正界。回归情形对 $-\dot d$ 用 02 (7)，得 $\dot d$ 绝对可积且积分为零。单条轨道时在有限区间积分再取两端极限，因 $d$ 有端值，负部也可积，积分为 $\Delta_+-\Delta_-$。故 (2) 右侧可积。限制到 $1/(8v)\in[2,3]$ 及[缩短热时 (2)](heat.md#缩短热时)，得到
$$
                L(X):=\|W_2^{d(X)}\|\ \in L^2(m) .                \tag{3}
$$
所用标量可测性也可由 [05 的角频率弱极限 (1)](../../20261211-ising-c4-05/boost/spin.md)用有界截断读出实际长度矩，详见[同高度表示](bridge.md)。参考项只用磁质量。[单热波 (5)](heat.md#热窗定标)经换单位即给任意正热时、任意正参考参数的模平方。

## 换到热窗选取的参数

以下令 $d=d(X)$。记
$$
                      u(X)=-h_X'(1)/h_X(1).
$$
有
$$
                     |u(X)-d(X)|\le C L(X).                       \tag{4}
$$
确实取 $a=1/3,\ b=2/3$，用长度支撑和 $G_{a,T}$ 定义，
$$
  4 a d\, h_X(1)+4a^2 h_X'(1)
       -\langle\Lambda J f_a,\Lambda J f_b\rangle
                     =\int_0^\infty\langle W_a^d(T),J f_b\rangle\,dT .
$$
右侧由[缩短热时 (3)](heat.md#缩短热时)以 $C L(X)$ 控制。交换 $a,b$ 相减，实际长度项因实对称抵消。用 $h_X(1)$ 的正下界得 (4)。

写 $u_s=u(\sigma_s X)$，$d_s=d(\sigma_s X)$。在 $\Phi_{d(X)}(X)$ 中，
$$
       \log\left[e^{-2 d_0 l}\frac{h_X(e^{-2l})}{h_X(1)}\right]
                       = 2\int_{-l}^0(u_s-d_0)\,ds .
$$
括号内比值至多 $C e^{2\delta_+ l}$，$2\delta_+<1/2$。由 $|1-e^v|\le(1+e^v)|v|$、不变性、(4) 及 $\dot d\in L^1\cap L^\infty$，
$$
 \|\Phi_{d(X)}(X)\|_{L^2(m)}
       \le C\int_0^\infty k(l)e^{2\delta_+ l}
           \left(l\|L\|_{L^2(m)}+l^2\|\dot d\|_{L^2(m)}\right)\,dl<\infty .
$$
$d,\delta$ 都落在 $(0,\infty)$ 的共同紧段内，$\Phi$ 的参数导数在此段有统一正下界。故
$$
                \delta-d\in L^2(m),\qquad \dot\delta\in L^2(m).    \tag{5}
$$
第二项用隐函数公式，轨道微分固定参数下的括号只多乘 $2(u_0-u_{-l})$，而其二次范数至多 $C\|L\|_2+l\|\dot d\|_2$。

固定热时 $1/2$，$W_{1/2}^{d}$ 对 $d$ 在共同紧段一致 Lipschitz 于向量范数。按[参考截断 (3)–(4)](../../20261211-conformal-locality/escape/length/upper.md#任意参考维数下的长度截断)，只须在 Plancherel 公式对参数求导。$B_{1/2}(p,M)$ 多乘 $-\log(1-2ip)$，分子在 $p=0$ 为一阶，远处平方范数除以 $p^2$ 后有 $C(1+\log^2|p|)|p|^{2\delta_+-2}$ 上盖。$J$ 是等距且后续投影压缩。由 (2)–(5) 得
$$
            \|W_{1/2}^{\delta(X)}\|\le C(L(X)+|\delta(X)-d(X)|),
            \qquad G\in L^1(m).
$$
$G$ 有界且在 $S$ 逐点严格正。由[单热波 (1)](heat.md#记号和结论)和 (5) 有 $I\in L^2(m)$，并得 (1)。单条轨道时两种参数在两端分别取同一个值，故补偿导数在两端的反常积分和为零。

## 尚缺的方向

按[同高度表示](bridge.md)，$D$ 等于对一枚高频率面磁波的参考横向二次变化减去真实的同高度角向变化。若在 C 失败给出的回归测度上，能用真实标记的空间结构证明 $\int B\,dm\le0$，就会排除该测度。只证某一条轨道上 $\int B>0$ 仍与 (1) 相容。这里的严格正项来自同一份长度投影，符号尚未逆转。
