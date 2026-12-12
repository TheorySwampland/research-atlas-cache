# 单枚磁窗贴面时切向通量的二次展开

沿用 [伸缩接触差](exchange.md)、[平面速度](velocity.md) 及其输入。另用 ising-c4-05 [通量投影 (1)–(2)](../../20261211-ising-c4-05/energy/profile.md) 的分块及远面投影手法。以下为同一实际磁切线上的条件推导。

## 结论

写 $X_h(\phi)=X_{\{x_3=h\}}(\phi)$，$\phi$ 为平面光滑紧支实窗，$m_h(\phi)=u_{X_h(\phi)}$，$m(\phi)=\xi(\phi)$。设 $v$ 为光滑紧支或仿射平面速度，$R(v)=\sum_a\mathcal R_a(v_a)$。则 [相同的有界系数](exchange.md) $q_X(h)$ 满足
$$
 \boxed{\qquad
 \left\|R(v)m_h(\phi)
   -\xi\!\left(-\operatorname{div}(v\phi)
                    +\tfrac12 q_X(h)(\operatorname{div}v)\phi\right)
                  \right\|_2
          \le C_{\phi,v} h^\epsilon
                    \quad (0<h\ll1) .\qquad}                       \tag{1}
$$
$\epsilon>0$。$R(v)$ 只作用在正高度预测上。$m_h$ 可先对小片用离面正距的有界分离壳替换，再按有限和放进算子域。未声称 $R(v)$ 在整面二次空间上可闭。即便 $q_X$ 没有极限，(1) 的误差也是二次强误差。散度为零时，右边的主项就是面磁场在这份速度下移动的导数。

## 一枚局部奇函数的面平均

先给一般的压缩引理。$B_h(x)$ 为随水平 $x$ 平移的翻号奇面函数，$\Pi_l^x$ 为给出 $x$ 旁半宽 $l$ 方片时的预测。设
$$
   \|B_h(x)\|_2\le C g(h),\qquad
   \|(I-\Pi_l^x)B_h(x)\|_2\le C g(h)(h/l)^p,
         \qquad h\le l\le1,\quad p>\beta .                         \tag{2}
$$
$\beta<3/4$ 是 $g(h)\lesssim h^{-\beta}$ 的滑动幂上端。取固定非负非零磁窗 $\psi$，支在与原点隔开的一枚小片，距离与一可比。设 $|c_h|\le C$，且
$$
             E[B_h(0)\xi(\psi)]
                =c_h\int K(|y|)\psi(y)\,d^2 y+O(h^{\epsilon_0})
                                                                    \tag{3}
$$
其中 $K=g^2$。则
$$
          \left\|\int\phi(x) B_h(x)\,d^2x-c_h\,\xi(\phi)\right\|_2
                                           \le C_\phi h^\epsilon . \tag{4}
$$
水平平移的二次强连续性使积分有定义。

先取仅在半宽 $l$ 的片上读取的翻号奇函数 $Y(x)$，平方范数不超过 $N$ 的平方。为免混淆，以下 $Y(x)$ 指同一函数平移，$N$ 是二次范数上界。取固定非负光滑概率窗 $\rho$ 支于单位片的内部，令 $M_l(x)$ 为 $\xi$ 在该位置宽度 $l$ 的相应磁平均。设
$$
       a_l=\frac{E[Y(0)\xi(\psi)]}{E[M_l(0)\xi(\psi)]}.
$$
当 $l$ 小时，分母有统一正下界，等于 $k_*=\int K(|y|)\psi(y)d^2y$ 加 $O(l)$。磁混合给 $|a_l|\le C N/g(l)$。面二点局部可积给 $\|M_l(x)\|_2\le Cg(l)$。写 $\widetilde Y=Y-a_l M_l$。有
$$
          \left\|\int\phi(x)\widetilde Y(x)\,d^2x\right\|_2
                                     \le C_\phi l^\eta N/g(l)       \tag{5}
$$
对某个 $\eta>0$ 成立。

确切地，对于 $|x-y|=d\gg l$，把两枚 $\widetilde Y$ 投到各自半径 $d/8$ 的壳上。每份投影上确界至多 $CN g(d)/g(l)$，由 [磁混合的相对表](../../20261211-conformal-locality/field/base.md)；两端配对保留，因开壳分隔。故 $d<l^\theta$ 的二次积分至多
$$
          C_\phi N^2\left(l^2+\frac{l^{\theta(2-2\beta)}}{g(l)^2}\right).
$$
$d$ 与 $l$ 可比的部分只用 Cauchy。对于 $d\ge l^\theta$，写 $b$ 为 $l^\theta$ 的固定小倍。以 $\widetilde Y(x),M_l(x)$ 作两内端，以 $\xi(\psi(\cdot-x))$ 和 $\widetilde Y(y)$ 投到半径 $b$ 壳后的代表作两外端。后一代表上确界至多 $C N g(b)/g(l)$。注意这次额外外端投影，否则仅靠行列式绝对误差会损失 $g(l)$。第一对配对恰为零，故 [奇秩一 (6)](../../20261211-conformal-locality/stress/trace.md) 给
$$
       |E[\widetilde Y(x)\widetilde Y(y)]|
           \le C (l/b)^\zeta
               \left(\frac{g(b)}{g(l)}\right)^2 N\,g(l)
                                  \frac{N g(b)}{g(l)}
           \le C\frac{N^2}{g(l)^2}l^{\zeta(1-\theta)-3\beta\theta}.
$$
先取 $0<\theta\ll1$，即得 (5)。开壳代表对任一局部二次读数适用，先取有界截断再用相对表上传递。又 $\int\phi M_l=\xi(\phi)+O_{L^2}(l)$，由测试窗的一阶光滑性。

现在把 $B_h$ 按尺度 $h,2h,4h,\ldots$ 的面预测差展开，至一枚固定小尺度 $\ell_0$ 截止。每项半宽 $l$、二次上界 $N_l=Cg(h)(h/l)^p$，第一项同式。余项在二次中为 $O(h^{p-\beta})$。$N_l/g(l)\le C(h/l)^{p-\beta}$。按 (5) 逐项求和，先将 $\eta$ 缩到严格小于 $\min(1,p-\beta)$，总误差至多 $C_\phi h^\eta$。各项 $a_l$ 的和由 (3) 及 $E[M_l(0)\xi(\psi)]=k_*+O(l)$ 知为 $c_h+O(h^{\epsilon'})$。这证明 (4)。

## 单点线性权的局部化

对水平点 $x$、$a,b\in\{1,2\}$，令
$$
        B_{ab,h}(x)=\mathcal R_a(y_b-x_b)u_{X(x,h)} .
$$
此处点磁场取半径 $h/8$ 的分离壳代表，范数至多 $C g(h)$。该代表给出的 $u$ 是用正高度小窗趋点的真面预测，定义不依赖代表。按 [边界通量 (2)](../../20261211-conformal-locality/choice/comparison/flux.md) 有 $\|B_{ab,h}\|_2\le Cg(h)$。我们使用的更强局部性为
$$
        \|(I-\Pi_l^x)B_{ab,h}(x)\|_2
                  \le C g(h)(h/l)^p,\qquad l\ge h,\quad 1<p<3/2 .
                                                                    \tag{6}
$$
取 $p$ 不超过自由壁臂指数。

按 $d=h,2h,\ldots$ 在水平距 $x$ 的二幂环带对权分割，首项为半宽固定大倍 $h$ 的近区。设 $f$ 支在该尺度的一环，$W=\|f\|_\infty+d\|\nabla f\|_\infty$。对 $J=X(x,h)/g(h)$，有
$$
 \begin{split}
       \|\mathcal R_a(f)u_J\|_2
          &\le C (W/d) (h/d)^{3/2},\\
       \|(I-\Pi_l^x)\mathcal R_a(f)u_J\|_2
          &\le C (W/d) (h/d)^{3/2}(d/l)^p,\qquad l\ge Kd .         \tag{7}
 \end{split}
$$
这些是 [法向通量远面投影 (1)–(2)](../../20261211-ising-c4-05/energy/profile.md) 的切向版本。说明三处修改。

* 当 $d\gg h$ 时，侧顶面上的 $J$ 预测振幅 $V$ 满足 $E V^2\le C (h/d)^3$，用 [平方 (1)](../../20261211-ising-c4-05/second.md) 的单站及清洁 Harnack。连续点可先用支持在半宽 $h/32$ 内的正概率窗，这一上界对窗一致。固定 $h$ 时趋点，用 [点壳代表 (1)](../../20261211-conformal-locality/local/point.md) 的对偶范数收敛，所有预测及与正距通量的配对均可传递。初始 $d\asymp h$ 的近区只用 $V\le C$，令 $J$ 取上述有界替身。
* 在正高度 $0<t<c d$ 的一层上，将 $T_{3a}$ 或 $T_{ia}$ 用宽度 $O(t)$ 的偶块代表。近区取 $c$ 小，使它们与 $J$ 的支撑保持距离 $\gtrsim h$，远环有水平间隙。按 [外部权 (1)](../../20261211-ising-c4-05/energy/block.md) 及 [远面补表 (2)](../../20261211-ising-c4-05/energy/profile.md)，$\int f(y)\Gamma_\xi(T_{ia}(y,t),J)d^2y$ 的二次上界为 $C W d^{-1}(t/d)^{\kappa-1}(h/d)^{3/2}$，给出半宽 $l$ 方片后的残差另多 $(d/l)^p$。这一计算只用翻号偶性，允许任意张量分量。近区用远面补表时，$J$ 本身即为远离每个小贴面块的有界读数，不必先在侧顶面替换，补表的分隔壳仍围住全部读数。
* 从高度 $c d$ 积至零，守恒用 $T_{3a}$ 的高度导数换成 $T_{ia}$ 与 $\partial_i f$。因 $\kappa>0$ 得 (7)。

每环的线性权有 $W\le Cd$。对 $d\le l/K$ 用第二行，其余用第一行，因 $p<3/2$ 得 (6)。这里求和前可先取有限环，通量的无穷远截断由 (7) 给一致二次收敛。

## 标定与最终求和

在 (3) 的远处磁窗 $\psi$ 与原点之间，取一枚固定小水平圆盘，圆盘的闭包与 $\psi$ 的支撑互隔。先将 $B_{ab,h}(0)$ 的线性权截到该圆盘内，截断在更小圆盘恒一。按 (7)，与原量的二次误差至多 $C g(h)h^{3/2}$。对截断后的权 $f$，
$$
    E[\xi(\psi)\mathcal R_a(f)u_{X(0,h)}]
       =2\int f(y)\langle T_{3a}(y,0)X(0,h)\xi(\psi)\rangle d^2 y .
$$
这是给出整面后第二项移到镜侧，再用 $T_{3a}$ 的镜像奇性，固定 $h$ 下各端均有间隙。按 [伸缩稿 (5)–(7)](exchange.md) 的同一局部展开，取 $r=h^{1/4}$，半径 $r$ 外的误差仍至多 $C h r^{-2-\beta}$。这里另一枚磁窗始终在零高度，故将 $X(0,h)$ 移回零高度时直接用磁壳的一阶导数，估计相同。半径 $r$ 内，局部首项的磁二点因子是 $E[X(0,h)\xi(\psi)]=k_*+O(h)$。参考球与整个内端一起平移，(5) 的秩一估计仍适用。线性权 $y_b$ 的积分如 [速度稿 (2)](velocity.md)，给
$$
        E[B_{ab,h}(0)\xi(\psi)]
                 =\tfrac12\delta_{ab} q_X(h) k_*+ O(h^{\epsilon_0}).
$$
因此 (2)–(4) 用于 $B_{ab,h}$ 后，面平均得到的主项就是原始面磁窗乘 $\delta_{ab}q_X(h)/2$。

最后在每个 $x$ 处对 $v$ 作一阶 Taylor。扣去常数项与一次项后的剩余速度在上述尺度 $d$ 的 $W$ 至多 $C_v d^2$（$d\le1$）或 $C_v d$（$d\ge1$）。由 (7)，作用于点预测的剩余项二次范数至多
$$
          C_v g(h)\sum_{d\ge h\ {\rm dyadic}}
                            \min(d,1)(h/d)^{3/2}
                     \le C'_v h g(h) .
$$
常速部分由 [通量 (8)](../../20261211-conformal-locality/choice/comparison/flux.md) 取水平导数，乘 $\phi(x)$ 积分后为 $u_{X_h(-\operatorname{div}(v\phi))}$。按任意光滑紧支面窗 $w$，
$$
       \|u_{X_h(w)}-\xi(w)\|_2^2
            \le E|X_h(w)-\xi(w)|^2\le C_w h^{2-2\beta}.
$$
最后一式把二点差在水平距离 $d\le h$ 用 $K(d)$ 上盖，$d>h$ 时用凸性、固定倍率比较得 $C(h/d)^2 K(d)$，逐环积分。上述各点预测与通量的积分交换可先在固定 $h$ 用共同小壳和固定正高度层进行，再按统一层误差和 (7) 的尾和取极限。一次项按 (4) 逐分量用测试窗 $\phi\partial_b v_a$。这就证明 (1)。

## 图极限的约束

若 $q_X(h)$ 在零附近有两个聚点 $\lambda_1\ne\lambda_2$，则沿两列相减，$m_{h_j}(\phi)-m_{k_j}(\phi)\to0$ 于二次空间，但
$$
 R(v)(m_{h_j}(\phi)-m_{k_j}(\phi))
      \longrightarrow\tfrac12(\lambda_1-\lambda_2)
                                     \xi((\operatorname{div}v)\phi).
$$
因而对真面单磁读数，原问题已缩到径向系数 $q_X$ 的行为。单磁方向本身仍不足以排除 t13t 的 [迹点不可闭序列](../../20261211-conformal-locality/choice/comparison/generator.md)，后者使用偶读数。此处也没有证明所有实际切线共用同一个 $q_X$。
