# 唯一极限所需的圆角势上界与端值

沿用[移动角表][lift]、[圆角势][fillet]、[零直长闭环][loop]与[有号半径][disk]的记号。本稿只证明其中两段条件归约。原格取等、弧上截断估计和极限磁律对熵的恢复各有独立前件，均未在此假定为已有 Lean 定理。

## 下降段只需任意晚的上界

设 $M_\epsilon$ 是一张固定角表上的势，访问时刻 $n_i\to\infty$，每次在 $[n_i,n_i+\tau]$ 上净升至少 $\Delta>0$，各段不交。在充分晚的时刻有 $M_\epsilon'\ge-e_\epsilon$，而长窗半宽 $L_\epsilon$ 满足 $e_\epsilon L_\epsilon\to0$。则[下降段选取][closure]用的上界可换成

$$
 \liminf_{t\to\infty}M_\epsilon(t)<+\infty .                         \tag{1}
$$

确实，若每次晚访问后直到下次访问前，势相对 $M_\epsilon(n_i+\tau)$ 从不下降 $\Delta/2$，则访问值逐次至少增 $\Delta/2$，同时整条轨道趋于正无穷。在访问段内用导数下盖即可。这与 (1) 矛盾。所以能在任意晚的间隙选到一个子区间，端值净降至少 $\Delta/2$。从这个子区间两端各删 $5L_\epsilon$，下降损失至多 $10e_\epsilon L_\epsilon$，随后取最大值及其后的最小值，分别向内移 $2L_\epsilon$，各侧的振幅仍至多 $4e_\epsilon L_\epsilon$。磁律留在指定邻域的论证只需所得两点依然远离访问段。特别不要求净降发生在整个间隙的两端。

因 $M_\epsilon$ 关于 $\epsilon$ 非降，证明 (1) 时只须取一张充分小的固定表 $\epsilon_0$。

## 单端比较给出 (1)

令 $N=e^t$，$R,r$ 为固定物理倍率，$x=R+2r$。为免混淆直扫量，在本节写 $X(t)=e^t i_{\rm lat}(2e^t)$、$Y(t)=e^t L(e^t)$，$B(t)=b(e^t)$。由[直扫 (1)–(3)][sweep]，

$$
 B'=\pi(Y-X),\quad Y\ge0,\quad 0\le X\le C,\qquad
 \int_{-\infty}^T Y(t)\,dt\le C(1+T_+).                              \tag{2}
$$

负时间端还用 $L(s)\le 2s\log 2$。写 $k(t)=\frac\alpha2 e^{-\alpha |t|}$，$\mathcal Y=k*Y$。固定时间平移只把 $\mathcal Y$ 放大固定倍，且 $\int_0^T\mathcal Y\le C(1+T)$，后者由 (2) 和核的一阶绝对矩得到。

取 $R,r$ 在 $(1,1)$ 附近，$1/2<R/r<2$，用光滑紧支概率密度 $\mu$。写 $b_s=b(Ns)$，$\Lambda_s=N[Ns\,h(Ns)-\tau]$，故 $2s\Lambda_s=Y(t+\log s)-X(t+\log s)$。$h_0=\pi/8$，$\langle\cdot\rangle_\psi$ 是闭环角 $\psi\in[3h_0,4h_0]$ 上的均值。用[有号半径 (84)、(94)][disk]的符号，$I_{s,u}=N I_*(Ns,Nu;\beta,0)$，$U_{s,u}=(s+u)I_{s,u}$，则

$$
 b_R+b_x
  =J_N^*-P_N(\beta)+2\pi(R+r)
        [2\Lambda_r-\langle L_{r|-R}+L_{r|x}\rangle_\psi].           \tag{3}
$$

零直长时，活动盘包含于环段，故 $P_N,L_{r|x}\ge0$。而[闭环 (1)–(3)][loop]中的两处旧外片均为空，$\Xi,D_j$ 都是非负条件互信息。故 $J_N^*$ 的**上**界只须两份正距互信息 $I(U:V)+I(D_{NR}:D_{Nx}^c)$，取原格正距上盖得 $J_N^*\le C$。给出 (1) 无须恢复这几份量。

对固定 $\epsilon_0/4\le\beta\le\epsilon_0$，记 $\mathcal Y_0(t)=\int_{-A}^A Y(t+v)dv$，$A$ 为足够大的固定数。只在上接头用下列单侧估计

$$
 \int\langle L_{r|-R}\rangle_\psi\,d\mu
 \ \ge\ \int [I_{r,R}-C W_{r|R}/\beta]\,d\mu
         -C_{\epsilon_0}[1+\mathcal Y_0(t)].                          \tag{4}
$$

这里 $W_{r|R}$ 是格半径 $Nr,NR$ 时 $r$ 翼的余量。若用[有号半径 (100)][disk]的固定窗锚定，换真实上接头为两翼参考 $K_\beta$ 的积分绝对误差至多 $C_{\epsilon_0}(1+\int_c^C F_{Ns}(CN)ds)$。凹性给 $F_{Ns}(CN)\le CN L(Ns)$，倍率换元后由 $\mathcal Y_0$ 支付。参考图中 $h-C_0\ge0$，其中 $C_0$ 是孤立单角读数。保留 $C_0-H_{K_\beta}$，由[圆角 (5)–(6)][fillet]的水平分力式，删去 $\phi\ge\beta/2$ 和外射线只损 $CW_{r|R}/\beta$，即得 (4)。这一步尚用到原格的单处锚定费用，完全不要求两接头的传递。

由 (2)，$b_r-b_x\le C$。将 (4) 代入 (3)，在 $t$ 上作 $k$ 卷积，固定窗锚定误差用 $k*\mathcal Y_0\le C_A\mathcal Y$，得

$$
 \int k*H^\beta(t,\log R,\log r)\,d\mu
 \le C_{\epsilon_0}(1+\mathcal Y(t))
    + C\int k*(W_{r|R}/\beta)\,d\mu,\qquad
 H^\beta=\tfrac12(b_R+b_r)+\pi U_{r,R}.                             \tag{5}
$$

若只在 $N\ge1$ 有 (4)，则先对 $t\ge0$ 卷积，负半轴用 $I_*\le\tau(1-\cos\beta)$ 和有界半径的熵界支付。这里测试的两个半径是 $(R,r)$，端值计算才需 $(R,x)$。

在 (5) 中可直接取条件角权 $V_{\epsilon_0}(\beta)d\beta$，条件为 $\beta\ge\epsilon_0/4$。确实 $V=-\beta\rho'$ 非负，$\rho$ 为角表概率密度，且

$$
 \int_s^{\epsilon_0}V(\beta)\,d\beta
   =s\rho(s)+\int_s^{\epsilon_0}\rho(\beta)\,d\beta .
$$

故 $V$ 质量为一，它的条件分布也按尾概率支配 $\rho$。由[角单调][transport]，$H^\beta$ 非降，于是 (5) 左边条件均值上盖 $\int A_{\epsilon_0}(t,\log R,\log r)d\mu$，右边的最后一项由固定倍 $Z_{\epsilon_0}$ 支付。用[移动角表 (1)、(3)][lift]从 $\mu$ 平均换到全倍率平均，得到

$$
 M(t)\le C[1+\mathcal Y(t)+M'(t)],\qquad M=M_{\epsilon_0}.           \tag{6}
$$

这里只使用固定角表，不用对数角导数估计来把 $\epsilon_0/4$ 换回 $\epsilon_0$。

还有一种离散处理。由固定表上 $M'\ge-e_{\epsilon_0}$，将 (6) 从充分晚的整数起点 $t_0$ 积分到 $t_0+n$，再用 (2)，可以取常数 $A,B_0,C>0$ 使

$$
 E_n=\sum_{j<n}M(t_0+j)\le A+B_0n+C M(t_0+n).
$$

令 $D_n=E_n-A-B_0n-CB_0$，则 $D_{n+1}\ge(1+1/C)D_n$。若 $M$ 的正部至多多项式增长，如[圆角 (7) 后][fillet]所述，就只能有 $D_n\le0$。从而任意晚都有 $M(t_0+n)\le B_0+1$，给出 (1)。所以原格上界这一路可舍去[有号半径 (99)–(103)][disk]的同号修补、辅助闭图和特殊半径权。关键是保留 $\mathcal Y$ 的时间平均，不能把它说成逐时有界。

## 修正短臂费用中的割线方向

[整段上盖 (1)][collar] 把 $F$ 的凹性用于 $F(v+w)-F(w)$ 时方向有误。仅由凹性得不到 $d(v,w)\le v[c-F'_+(w)]$。例如 $F(t)=\min(t,1)$，$c=F'_+(0)=1$，$v=w=3/4$ 时 $d(v,w)=1/2$ 而右端为零。

实际需要的是 $0\le v,w$、$v+w\le s$ 时

$$
 \begin{aligned}
 d(v,w)&=F(v)+F(w)-F(v+w)\\
       &\le v[c-F'_+(v+w)]
        \le v\left[c-\frac{F(2s)-F(s)}s\right]=v\,\widetilde\omega(s),
               \qquad s>0 .
 \end{aligned}
$$

第一步用 $F(v)\le cv$ 和区间 $[w,w+v]$ 割线斜率至少为右端点的右导数。也可不引入 $F'_+(v+w)$，直接比较 $[w,w+v]$ 和 $[s,2s]$ 的割线。由 $F(0)=0$ 且 $F(t)/t\to c$，有 $\widetilde\omega(s)\to0$。这个版本只用一次凹割线比较与零点右极限。

在[整段上盖 (4)、(5)][collar]分别取 $v,w\le Cb$ 和 $v\le Chb,\ w\le Cb$，$0<h\le1$。取 $s=2Cb$，便分别得到 $Cb\widetilde\omega(2Cb)$ 与 $Chb\widetilde\omega(2Cb)$。该稿 (6)–(8) 及[沿环滚动 (3)][roll]中的误差只需相同代换。取极限时必须保留后一种估计中的 $h$，仅用 $d(Cb,Cb)=o(b)$ 无法在固定 $b$ 下再除以 $h$。

## 端值的显式四弧修补

以下只取 $x=R+2r$，$d=x-r=r+R$，正的 $R,r$ 均在 $1$ 附近。设 $n(\theta)=(\sin\theta,\cos\theta)$，$\tau(\theta)=(\cos\theta,-\sin\theta)$。从半径 $x$ 的底圆顶点出发，沿边界依次走有号半径

$$
                    x\mid r\mid -R\mid r\mid -R\mid x .
$$

接点法向依次为 $n_0,\ldots,n_4$。对小常数 $a>0$ 设

$$
 \begin{aligned}
 n_0&=n(0),\quad n_2=n(-a),\quad n_4=n(12a),\\
 v&=n_4+\tfrac12(n_2-n_0),\qquad
 w=\frac{(v_z,-v_x)}{|v|},\\
 n_1&=v-\sqrt{1-|v|^2}\,w,\qquad n_3=v+\sqrt{1-|v|^2}\,w .
 \end{aligned}                                                       \tag{7}
$$

因 $v=n_4-\sin(a/2)\tau(-a/2)$，

$$
 1-|v|^2=\sin(a/2)[2\sin(25a/2)-\sin(a/2)]\sim 49a^2/4 .
$$

所以各法向为单位向量，取零附近的角 $\theta_i$，则 $(\theta_0,\theta_1,\theta_2,\theta_3,\theta_4)/a\to(0,8,-1,15,12)$。四段转角分别渐近于 $8a,-9a,16a,-3a$，因而切向连续且横坐标严格增加。四段位移减去底圆位移为

$$
 (r-x)(n_1-n_0+n_3-n_2)+(-R-x)(n_2-n_1+n_4-n_3)
  =d(n_0+n_1-n_2+n_3-2n_4)=0 .
$$

故接回底圆，末点为 $x n_4$。当 $a$ 小时全段在圆顶附近，底圆余下部分在该横坐标区间内只剩下半圆，闭图简单。角表参数改变时这一构造不依赖半径。这里既无需一般半径的隐函数定理，也无需给辅助半径再取独立平均。

## 两张修补图消去法向压力

给定极限列，先送 $N\to\infty$，再送 $\eta\downarrow0$。角窗为 $\eta/4\le\beta\le\eta/3$。取 $a=c_0\eta$ 和 $2a$，$c_0$ 为足够大的固定常数，两图均用同一 $\beta$。记 $\simeq$ 表在同一光滑紧支半径测试及角窗平均下误差趋零。需要下列局部输入，使用[有号半径 (84)、(87)–(88)][disk]的符号。

* 异号接头按各自有号圆盘减去常值压力。在端角 $[0,\beta/2]$ 上，其正弦读数 $L_{s|-u}\simeq\Lambda_s+I_{s,u}$。余弦读数 $P_{s|-u}$ 换为同一双翼参考 $P^0_{s|-u}$ 的误差乘 $\eta$ 后消失。这里 $s,u$ 是正半径，两端可交换，负弧取补。
* 首个同号接头的小盘侧 $L_{r|x}$ 与真实环段下接头的同侧正弦读数之差消失。四条小弧中距接点 $\beta/2$ 以外的整盘压力误差，按无权绝对值积分后乘 $\eta$ 消失。
* 上述读数误差按所用有界半径密度受控。第一项中正弦替换的误差不乘 $\eta$。最后一项的整盘压力误差须在已乘 $N^2$ 的单位中读取。没有对 $P^0_{s|-u}$、$\Lambda_s$ 本身假设任何上盖。

底圆心为转心，接点 $p_i$ 的两个分量是 $j_i=p_i\cdot n_i$、$v_i=p_i\cdot\tau(\theta_i)$。首末 $v_0=v_4=0$，其余 $v_i=O(\eta)$。有号弧法向为 $n$，半径为 $s$，则 $d(p\cdot n)/d\ell=(p\cdot \tau)/s$。故整盘常值压力乘力臂 $p\cdot\tau$ 后，只给端点差。接头的前后两条有号半径记为 $s_1,s_2$，按[有号半径 (91)][disk]展开，两边的角距分别给 $\cos\phi,\sin\phi$ 投影，其贡献精确为

$$
 j_i(\Lambda_{|s_1|}-\Lambda_{|s_2|}-L_1+L_2)
 +s_1L_1-s_2L_2-v_i(\operatorname{sgn}(s_1)P_1+\operatorname{sgn}(s_2)P_2).
                                                                        \tag{8}
$$

底圆未替换段力臂恒为零。首接头贡献为 $x(\Lambda_x-\Lambda_r)+dL_{r|x}$，不用估计 $x$ 侧压力。异号接头在代入正弦读数后，首括号相消，第二项给从 $+s$ 走向 $-u$ 时的 $s\Lambda_s+u\Lambda_u+U_{s,u}$，反向取负。前面三处按正、负、正相加，末处按负取 $(x,R)$。由总转动力矩为零，

$$
 D +\kappa(a)H\simeq0,\qquad
 \begin{cases}
 D=-d(\Lambda_r-L_{r|x})+U_{r,R}-U_{x,R},\\
 H=P^0_{R|-r}-P^0_{r|-R},\\
 \kappa(a)=v_1+v_2+v_3 .
 \end{cases}                                                         \tag{9}
$$

三处 $H$ 符号相同，因为 (8) 的余弦项对前后交换对称。真实读数换到同一参考体的成本已乘 $O(\eta)$。由 (7) 及四段位移，

$$
 \begin{aligned}
 v_1/d&=-\sin\theta_1,\\
 v_2/d&=-\sin\theta_2+\sin(\theta_1-\theta_2),\\
 v_3/d&=2\sin(\theta_4-\theta_3).
 \end{aligned}
$$

所以 $\kappa(a)=d\,g(a)$，$g(a)/a\to-8+10-6=-4$。对角长 $2a$ 的图，(9) 中的 $D,H$ 不变。将第一式乘 $g(2a)/(g(2a)-g(a))$，第二式乘 $-g(a)/(g(2a)-g(a))$ 后相加。系数只依赖角长，一致有界，未知压力精确抵消。因此

$$
                d(\Lambda_r-L_{r|x})\simeq U_{r,R}-U_{x,R}.         \tag{10}
$$

这给出所需的[有号半径 (92)][disk]特例，完全绕过该稿 (89) 对 $H$ 自身的估计。即使 $H$ 发散，消元仍在每个固定格距上精确成立。

把 (10) 与环段上端 $L_{r|-R}\simeq\Lambda_r+I_{r,R}$ 代入 (3)，直接得到

$$
                b_R+b_x+2\pi U_{x,R}\simeq J_N^*-P_N(\beta).        \tag{11}
$$

若两列的极限磁律相同，使用同一测试，只需证明 (11) 右边在两列上之差消失，再由[移动角表 (9)][lift]即得两列势差消失。这样无需单独证明各列的绝对端值存在。

## 仍须核实的输入

(6) 还依赖原格单处锚定、倍率偏导估计、角单调和增长控制。(11) 的局部输入尤须注意同号接头与两张修补图几何的统一性。原格几何固定后送格距至零，才可缩小物理角窗。尚须证明可观测的极限磁律确实决定 $J_N^*-P_N(\beta)$ 在两列上的差，及对相同的端点列能执行[移动角表 (4)–(9)][lift]的传递。因此上述消元本身不推出无条件的唯一 CFT。

[closure]: ../../20261214-absolute-magnetization/work/closure.md
[lift]: ../../20261214-absolute-magnetization/work/lift.md
[fillet]: ../../20261214-absolute-magnetization/work/fillet.md
[loop]: ../../20261214-absolute-magnetization/work/loop.md
[disk]: ../../20261214-absolute-magnetization/work/disk.md
[transport]: ../../20261214-absolute-magnetization/work/transport.md
[collar]: ../../20261214-absolute-magnetization/work/collar.md
[roll]: ../../20261214-absolute-magnetization/work/roll.md
[sweep]: ../../20261214-fixed-point-subtraction/work/sweep.md
