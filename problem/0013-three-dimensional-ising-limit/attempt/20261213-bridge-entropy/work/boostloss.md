# 复线段上的一族压力与同一个正测度

## 1　结论

继续采用[中点压力稿](pressureloss.md)的真实磁切线、二点规范、长度流及其候选输入。记 $X_s=\sigma_{-s/2}X$，$K_X(1)=1$，$s$ 的方向指向短距。点表示沿 $\sigma$ 求导。将 [t16w 单条线段 (1)][line] 的端点取零的压力取在竖直中线，记
$$
     w_y=(1+iy)/2,\quad P_y(X)=P_X(1,w_y),\qquad
     b_y=1+y^2,\quad s_y=\log b_y,\qquad y\in\mathbb R .
$$
该值为实，且关于 $y$ 为偶。它涉及实光向平移后的磁点，见[截锥稿](boostcone.md)。对每个 $y$ 定义只用磁二点的势
$$
 \begin{aligned}
 L_X(t)&=\log[e^{-t/2}K_X(e^{-t/2})],\\
 V_y(X)&=\frac{b_y}{\pi}\int_{\mathbb R}
        \frac{\int_0^{s_u-s_y}L_X(t)\,dt}{(u-y)^2}\,du .
 \end{aligned}                                                       \tag{1}
$$
内积分可反向。则有
$$
 \boxed{\quad
     4P_y(X)=\tfrac12\dot V_y(X)+E_y(X),\qquad
     \frac{E_y(X_{s_y})}{b_y}
       =\frac1\pi\int_{a>0}\frac{a}{a^2+(v-y)^2}\,dN_X(a,v).
 \quad}                                                             \tag{2}
$$
$N_X$ 是一份非负测度，**不随 $y$ 改变**。它在固定切线上为零。在每个与固定集不交的紧集 $A$ 上，
$$
         \inf_{X\in A,\, y\in\mathbb R} E_y(X_{s_y})>0.               \tag{3}
$$
因此在任一固定 $y$ 处，单次取等就选定整场。$V_0,E_0$ 恰为前稿 $V,\mathcal E$。下文另给一个任意阶的正半定矩阵限制。均为纸面候选。

## 2　先合并各质量窗，再作解析补偿

用 $Q=\Lambda^2$ 表示真实内部长度平方，$u_c=J e^{-cM^2}$，$Z(x)=\|u_{1/(2x)}\|^2$。在以
$$
                d\omega(x)=\sqrt{\pi/x}\,e^{-x/4}dx,\qquad x>0
$$
为底的 Hilbert 直积分中，取全纯向量
$$
     F(z)(x)=e^{xzQ/2}u_{1/(2x(1+z))},\qquad \Re z\ge0 .
                                                                    \tag{4}
$$
正指数的含义是[复热波稿 (2)](anglepoisson.md)中 $\delta=1$ 的向量再乘 $1+z$。此处需要关于 $x$ 一致的估计。按[单向稿 (1)–(3)](anglestop.md)，令 $a_0=1/(2x)$，用 $2a_0$ 作为换元前的参数，则
$$
 \|D_{a_0}(T)\|
  \le 2 e^{-xT/4}\|D_{2a_0}(T)\|
               +C e^{-xT/4}\sqrt{xR(2a_0)},\qquad
  x R(2a_0)\le C Z(x).
$$
这里 $R$ 是该稿的尾平方积分，最后一步用滑动界与非负试波能量。于是
$\int e^{xT/8}\|D_{a_0}(T)\|dT\le C\sqrt{Z(x)}/x$。代回补偿积分，得 $\Re z>-1/4$ 的延拓和
$$
     \|F(z)(x)\|\le C(1+|z|)^2\sqrt{Z(x)} .
$$
直积分可取，因为 $\int Z(x)d\omega(x)=1$。这还给出过虚轴的局部一致导数界。右半平面内，去掉正指数只会减小范数，且 $\Re(1/(1+z))\le1$，故 $\|F(z)\|\ge1$。写
$$
 U(z)=\log\|F(z)\|^2,\qquad
 dN_X(a,v)=\Delta U(a+iv)\,da\,dv
 =4\frac{\|(1-\Pi_{F(z)})F'(z)\|^2}{\|F(z)\|^2}\,da\,dv .           \tag{5}
$$
$\Pi$ 是向量张成的复直线的正交投影。密度在闭右半平面的每个固定紧集上一致有界。$U$ 在右半平面非负，至多对数增长。

## 3　边界法向导数中出现的原始压力

由 (4) 的酉补偿，前稿 (3) 给出
$$
            U(iy)=L_X(s_y).
$$
设 $H(t)=\int e^{-tm^2}d\rho_X(m)$，$q(x)=\partial_{\log x}\log Z(x)$。固定 $y$，记 $x'=b_y x,\ c=(1-iy)/(2x')$。对单个纤维的对数平方范数向右微分，得
$$
 \begin{aligned}
      x\frac{\|\Lambda u_c\|^2}{Z(x')}
                      +\frac{1-y^2}{b_y}q(x')
       &=\frac{2q(x')}{b_y}-\frac{xD_X(\bar c,c)}{Z(x')},\\
 D_X(\bar c,c)&=-4|c|^2H'(1/x')-\|\Lambda u_c\|^2 .
 \end{aligned}
$$
第一行直接对指数及热参量求导，长度域由[单档稿 (3)](anglegap.md)保证。对数导数按 $Z(x')d\omega(x)/\exp L_X(s_y)$ 平均。令 $r=b_y^{-1/2}$，在单条线段 (1) 取 $4l=x'$，注意 $K_X(r)=\exp L_X(s_y)/r$，得到
$$
            \partial_a U(iy)
              =\frac{2L'_X(s_y)-4P_y(X_{s_y})}{b_y} .                \tag{6}
$$
用到了 $P_X(r,w)/K_X(r)=P_{\sigma_{\log r}X}(1,w)$，它由质量、长度互逆换单位得出。对复 $w$ 由线段公式内带的绝对收敛延拓即可。

按[复热波稿第 3 节](anglepoisson.md)把原点平移至 $iy$，在边界项的对称邻域减去一次项。半平面的 Green 公式给
$$
 \partial_a U(iy)=
 \frac1\pi{\rm pv}\!\int\frac{L_X(s_u)-L_X(s_y)}{(u-y)^2}du
       -\frac1\pi\int\frac{a}{a^2+(v-y)^2}\,dN_X .
$$
对调和函数 $2\log|1+z|$ 同样计算，第一项中的分子若为 $s_u-s_y$，结果为 $2/b_y$。故减去 $L_X'(s_y)(s_u-s_y)$ 后不再需要主值。又
$L_{X_s}(t)=L_X(s+t)-L_X(s)$，因此这个余项乘 $-b_y$ 就是 $\dot V_y(X_{s_y})/2$。这证明 (2)。$L'_X$ 及其任意固定阶导数一致有界，故 (1) 及沿流微分的积分在 $u=y$ 处均有界，在无穷处受常数倍 $(1+\log^2|u|)/u^2$ 控制。对固定 $y$，势有界连续。$y=0$ 时对 (1) 换序，$\int_{s_u\ge t}du/(\pi u^2)=2/(\pi\sqrt{e^t-1})$，得到原势。

## 4　统一严格性及总量

在 $y=0$，由[中点压力稿 (1)–(4)](pressureloss.md)，$E_0$ 在 $A$ 上有下界 $\epsilon_A>0$，在固定场上等于零。后者使 $N_X=0$。前者要传给所有 $y$，还须排除正质量逃向无穷远。在正实点 $R\ge2$ 用 Green 公式，利用 $U(R)\ge0$ 和边界上盖，
$$
  \int G(R,z)dN_X\le C\log(2+R),\qquad
  G(R,z)=\frac1{4\pi}\log\!\left(1+\frac{4Ra}{|z-R|^2}\right).
$$
在 $|z|>2R$，$G(R,z)\gtrsim Ra/|z|^2$。因此 $E_0$ 在此尾至多 $C\log(2+R)/R$。小圆 $|z|<\delta$ 的贡献为 $O(\delta)$，因 (5) 在此有一致上盖。可固定 $0<\delta<2R$ 使闭环带上的积分至少为 $\epsilon_A/2$。其上
$$
            \frac{b_y|z|^2}{|z-iy|^2}
                  \ge \frac{\delta^2}{2\max(4R^2,1)}
$$
对所有 $y$ 成立，证得 (3)。同一公式及 Tonelli 还给
$$
    \int_{\mathbb R} E_y(X_{s_y})\frac{dy}{b_y}=N_X(\Re z>0)
$$
允许无穷。

在 02 [回归稿][return]的任一非零反例平衡 $m$ 中，取原来的双向截断 $\mathcal I_L$。固定 $y$，势的端点按该稿消去。用不变性和 (3)，对任一远离固定集的正质量紧集 $A$，
$$
    4\lim_{L\to\infty}\mathcal I_L(P_y)
           =\int E_y\,dm=\int E_y(X_{s_y})\,dm(X)\ge c_A m(A).
                                                                    \tag{7}
$$
这里下界与 $y$ 无关，先取 $L$ 极限。对不变概率直接积分即可。也可将 (2) 的第二式按 $m$ 积分，在扩展正数意义下得到全部压力总量来自同一测度的 Poisson 积分。

## 5　相位也受约束

取无零点标量 $O$，令 $\log |O(z)|^2$ 为 $L_X(s_u)$ 的 Poisson 延拓并规定 $O(1)>0$。半平面单连通保证存在，局部解析边值保证在每个有限虚轴点解析延拓，后者也可先对实部减去局部调和延拓再反射。由 Green 公式，$\Phi=F/O$ 是范数至多一的全纯向量，边界处范数一。对任意有限个互异实数 $y_j$，下列 Hermitian 矩阵半正定，内积第二槽线性，
$$
 B_{jj}=\frac{E_{y_j}(X_{s_{y_j}})}{2b_{y_j}},\qquad
 B_{jk}=\frac{1-\langle\Phi(iy_k),\Phi(iy_j)\rangle}{i(y_j-y_k)}
                         \quad(j\ne k).                              \tag{8}
$$
确实，把 $\Phi$ 的坐标看成从向量 Hardy 空间到标量 Hardy 空间的行乘子，边界范数给算子范数至多一。用再生核测试 $I-MM^*$ 得到内点核，分母为 $z_j+\bar z_k$。令各点同时沿法线趋于边界，对角用 $-\partial_a\log\|\Phi\|^2/2$ 的公式即得。特别，任意两枚补偿波的复内积与一的差，其模至多
$$
             \frac{|y_j-y_k|}{2}
       \sqrt{\frac{E_{y_j}(X_{s_{y_j}})E_{y_k}(X_{s_{y_k}})}
                        {b_{y_j}b_{y_k}}}.
$$
单纯分别使用每个位置的严格正号不会给出这一相位限制。

[line]: ../../20261211-conformal-locality/light/single.md
[return]: ../../20261211-ising-c4-02-entropy/balance/return.md
