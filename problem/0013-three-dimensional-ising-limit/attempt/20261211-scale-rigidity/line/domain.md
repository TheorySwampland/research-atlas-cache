# 用同一个有界算子把有源能量域送到无源域

沿用[短时展开 (1)–(6)](short.md)及其前提，$P_t=e^{-tH}$，$\mathcal E_0=\operatorname{Dom}H^{1/2}$。$x$ 为给定的面内空间点。

## 夹在两个正时间之间的磁点

对 $r,s>0$，有界算子 $B_x(r,s)$ 的矩阵元按
$$
      \langle v,B_x(r,s)w\rangle=
                    E[\overline{v(\xi_{-r})}\ X(0,x)\ w(\xi_s)]
$$
定义。右侧中磁点表示取分离点核后的读数。成立
$$
 \begin{aligned}
   \|B_x(r,s)\| &\le C g_X(r\wedge s),\qquad B_x(r,s)^*=B_x(s,r),\\
    P_a B_x(r,s) P_b&=B_x(r+a,s+b),\\
             A_x(t)&=\int_0^t B_x(u,t-u)\,du .                    \tag{1}
 \end{aligned}
$$
具体先在两面磁多项式上作原格分离点极限。各面内近对角可由 Wick 上盖控制，固定点与两面有正距离。对未定的两个面函数，格上先给两面所有自旋，中央站条件均值被 $C g_{\lfloor (r\wedge s)R\rfloor}$ 控制，由[实场振幅][real]或零场的接线臂。取原格单位 $u_R$ 乘该式，Cauchy 给第一行。给中心磁点作体窗磨光，支撑半径小于 $(r\wedge s)/2$，同样有界。用真面 Markov 性作第二行，再将磨光送零即可，时间反射给伴随。由第二行和 $P$ 在正时间的范数连续性，$B$ 在开象限范数连续。最后一行即一次积分插入，端点可积因为 $\beta<1$。由此以下所有 $B$ 积分均可用算子范数。

## 有界变换

对 $0<\rho\le1$ 令
$$
         R_x=\int_0^\rho B_x(u,u)\,du,\qquad
         J_{x,b}=I-bR_x .
$$
$R_x$ 自伴且 $\|R_x\|\le C\rho^{1-\beta}$。给定任意强度有界集合，可取同一个小 $\rho$ 使所有 $J_{x,b}$ 正、有界可逆。则
$$
   \boxed{\quad \operatorname{Dom}(H_{x,b}^{1/2})=
                           J_{x,b}^{-1}\mathcal E_0 .\quad}         \tag{2}
$$
两边取图范数时双向连续。截断 $\rho$ 的选择不改变该集合。本页没有给出变换后两份能量的等号。

固定
$$
                 \beta-\tfrac12<\delta<1-\beta .                  \tag{3}
$$
此处再一次用到 $\beta<3/4$。写 $\mathcal H^\delta=\operatorname{Dom}(I+H)^\delta$。先有 $R_x:\mathcal H\to\mathcal H^\delta$ 连续，因为把左侧的半段时间 $P_{u/2}$ 提出，$\|(I+H)^\delta B_x(u,u)\|\le C u^{-\delta-\beta}$ 可积。又
$$
 \operatorname{Dom}(H_{x,b}^{1/2})\ \subset\ \mathcal H^\delta .
$$
确实 (1) 及[短时 (1)](short.md)给 $\|(I-P_t)v\|\le\sqrt t\|H_{x,b}^{1/2}v\|+C_b t^{1-\beta}\|v\|$ 于小 $t$，按 $dt/t^{1+2\delta}$ 平方积分后用谱定理。若 $J_{x,b}v\in\mathcal E_0$，由 $v=J_{x,b}v+bR_xv$ 也有 $v\in\mathcal H^\delta$。

关键的线性消去为
$$
 \big\|\big((I-P_t)R_x-A_x(t)\big)v\big\|
       \le C_{\rho,\delta}\,t^{1-\beta+\delta}\|v\|_{\mathcal H^\delta},
                                      \qquad 0<t<\rho/2 .           \tag{4}
$$
按 (1)，左侧括号为
$$
 \begin{aligned}
     &\int_0^t[B_x(u,u)-B_x(u,t-u)]\,du\\
     &\qquad+\int_t^\rho[B_x(u,u)-B_x(u,u-t)]\,du
                  -\int_\rho^{\rho+t}B_x(u,u-t)\,du .
 \end{aligned}
$$
第一段先取右时间较小者为共同因子，其余是 $I-P_{|2u-t|}$ 作用在 $v$ 上，故以 $C(u\wedge(t-u))^{-\beta}t^\delta$ 积分。第二段在 $t<u<2t$ 用 $C(u-t)^{-\beta}t^\delta$。在 $2t<u<\rho$ 从右侧公共时间取一半给 $I-P_t$，用
$$
     \|P_{(u-t)/2}(I-P_t)v\|\le C t u^{-1+\delta}\|v\|_{\mathcal H^\delta}.
$$
乘 $C u^{-\beta}$ 后积分，自 $\delta<\beta$ 得所需幂。尾段为 $O_\rho(t)$。这证明 (4)。

因 $1-\beta+\delta>1/2$，(4) 的平方按 $dt/t^2$ 可积。对上述任一边的向量，
$$
  (I-P_t)J_{x,b}v
       =(I-P_t)v-bA_x(t)v
               +O_{\rho,b,\delta}(t^{1-\beta+\delta}\|v\|_{\mathcal H^\delta}).
$$
于是[短时 (6)](short.md)与同一谱积分判据给 (2) 的两向蕴含。连续双射和逆的连续性也可直接用两个闭算子图范数下的闭图定理，因 $J$ 在底空间有界可逆。

## 双点的差

任给 $x,y$ 与有限 $b,c$，$J_{y,c}^{-1}J_{x,b}$ 把对应两份能量域同构地映到彼此。即便 $x\ne y$ 或 $b\ne c$，这个映射通过减小 $\rho$ 在底空间范数上可以任意接近恒等。不能以此认定未作变换的两个定义域有公共核，[短时 (5)](short.md)已排除这样的非零向量。若要进一步比较压强，仍需能量值的比较。

[real]: ../../20261211-tangent-uniqueness/fk/trace.md
