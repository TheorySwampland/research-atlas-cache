# 一次固定平面改权的零场压强

Lacia，`ising-trace`。使用[一份面函数 (1)–(5)](density.md)、[去平移差 (1)–(6)](potential.md)、[指数矩 (1)](moment.md)及其上游原格候选。全程取题定三维临界零场无限体积自由态。不需均匀非零场的聚类估计或选择切线。与磁场源的面压强不同，改权只读原自由态下已经定义好的一份有界偶函数。

## 结论

以第三轴为时间，记 $\xi$ 为零时面自旋。写
$$
 \begin{gathered}
      P_i(x)=\sigma_x(\sigma_{x+e_i}+\sigma_{x-e_i})/2,\qquad
      D=P_3-(P_1+P_2)/2,\qquad f(\xi)=\sum_{t\ge2}t E[D(0,t)\mid\xi],\\
     S_D(n)=\sum_{y\in\mathbb Z^2}E[D(0,0)D(y,n)],\qquad
     V_R=\sum_{s,t=2}^R st S_D(s+t),\qquad B_R=[0,R)^2\cap\mathbb Z^2 .
 \end{gathered}
$$
对每一实数 $\lambda$，下式极限存在。零场有双侧渐近
$$
 \boxed{\begin{aligned}
      p(\lambda)&=\lim_{R\to\infty}\frac1{R^2}
             \log E\exp\left(\lambda\sum_{x\in B_R}\tau_x f\right),\\
      p(\lambda)&=\tfrac12\lambda^2 V_{\lfloor1/|\lambda|\rfloor}
                +o\left(\lambda^2(1+V_{\lfloor1/|\lambda|\rfloor})\right)
                                           \quad(\lambda\to0).
 \end{aligned}}                                                       \tag{1}
$$
先送体积，再送改权量。特别
$$
       \lim_{\lambda\to0}\frac{2p(\lambda)}{\lambda^2}
                         = V_\infty\in[0,+\infty].                 \tag{2}
$$
由[面信息 (1)](fisher.md)，只要上式的比值在任意一侧沿一列有界，就得到原格真迹的全距 $o(r^{-6})$，并且真迹有更强的五次权可和性。另用[速度稿第 3 项](speed.md)的 07 选择等候选，这个条件与完整 C 等价。尚未证明其有界。$p$ 是凸函数，(1) 本身不要求它在穿孔区间可微。

## 面片上的极限

区分两种情形，选定一份函数 $h$ 和归一化 $b_L$、常数 $v$，
$$
      (h,b_L,v)=
       \begin{cases}
           (f,V_L,1),& V_L\to\infty,\\
           (g,1,V_\infty),&V_\infty<\infty .
       \end{cases}
$$
$g$ 见[去平移差 (1)](potential.md)，不改变 (1) 的压强。对任意固定个矩形的有界阶梯权 $a$，记 $X_L(a)=L^{-1}\sum_x a(x/L)\tau_x h$。则对一切固定 $z\in\mathbb R$，
$$
      \lim_{L\to\infty}\log E\exp(z X_L(a)/\sqrt{b_L})
                         =\tfrac12 v z^2\int_{\mathbb R^2} a^2 .   \tag{3}
$$
$z$ 可取收敛到该值的实列。由[指数矩 (1)](moment.md)对任意固定实参数的统一上盖，只须证分布收敛。第一种情形用[面分布 (2)](normal.md)及[面函数 (2)](density.md)的有界误差即可。

证明第二种。$U_g$ 绝对可和，和为 $V_\infty$。因而方片的二次矩收敛到 $V_\infty$，一般阶梯权为 $V_\infty\int a^2$。给定离 $B_L$ 至少 $cL$ 的任何面资料 $\mathcal E$，对 $X=X_L(1_{[0,1)^2})$ 有
$$
 \|E[X\mid\mathcal E]\|_\infty
        +\|E[X^2\mid\mathcal E]-V_\infty\|_\infty=o_c(1).            \tag{4}
$$
一次项由[去平移差 (4)](potential.md)的全外部预测。二次项按该页 (1) 展开 $g=\sum_{t\ge3}d_t w_t$，$|d_t|\le C t^2$，$w_t=E[W(0,t)\mid\xi]$。先只留 $t\le L$，尾部对 $X$ 为一致 $o(1)$。条件于 $\mathcal E$ 的 $w_t$ 与 $\tau_y w_s$ 配对可将两枚 $W$ 分放两侧，一枚反射并加负号。和无条件配对之差在 $d=t+s+|y|$ 处有上盖
$$
              C_c\, e_c(d)\, d^{-8}(d/L)^\alpha,\qquad
           \sup_d e_c(d)<\infty,\quad e_c(d)\to0,\quad\alpha>0 .
$$
确实，在 $d\ll cL$ 时可分别改用两端半径为小常数乘 $d$ 的分离壳预测，各付 $o(d^{-4})$，整体再用[相对密度混合 (3) 后][mix]。在 $d\gtrsim cL$ 时只用两个各自离开 $\mathcal E$ 的小壳，半径仍可取依赖 $c$ 的正比例。小 $d$ 用裸读数。固定第一枚的水平位置，每个二幂档至多有 $C d^4$ 组第二位置和两高度，系数乘积至多 $C d^4$。第一枚的位置数抵消 $L^{-2}$。故差额之和趋零。无条件截断二次矩有界，条件二次矩也就一致有界，从而可用 Cauchy 不等式恢复尾部，得 (4)。

把每张方片的读数投到带固定正比例缓冲的有限面记录上，只付一致 $o(1)$，由[去平移差 (4)](potential.md)。所以 (4) 也可用于投影后的一次项和二次项。现按[面分布稿的核心分块](normal.md)，在固定大方形中取边长 $1/m$ 的小片，各留边长 $(1-\delta)/m$ 的同心核心，舍去跨阶梯边界的小片。舍去部分二次范数至多 $C_a(\delta+1/m)^{1/2}+o(1)$。各核心投到不超过缝宽四分之一的缓冲内，固定 $m,\delta$ 时总误差趋零。对各核心特征函数因子依次作二阶 Taylor 替换，给定其它核心用 (4)。每份归一化核心的三阶绝对矩由[指数矩](moment.md)至多 $C_a/m^3$，故换成相应高斯特征函数的总误差上极限至多 $C_a/m$ 乘依赖频率的常数。先送 $m$ 再送 $\delta\downarrow0$ 即得所需高斯律，含 $V_\infty=0$。

## 存在性及两侧分块

对 $R=NL$，用 $N^2$ 张 $L$ 方片平铺 $B_R$。每张留同心边长 $(1-\delta)L$ 的核心，$0<\delta<1/2$，按同一规则取整，余者合称缝。为与 (3) 一致，用缩放区间的指标函数选站。用 $A_N(z),C_N(z),G_N(z)$ 分别记全部、全部核心、全部缝上改权的对数矩母函数，各除以 $N^2$，改权为 $z$ 乘相应区域中 $\tau_x h$ 的总和。单张方片时写 $C_1,G_1$。则对固定 $\delta$ 和充分大 $L$，有
$$
 \begin{aligned}
        |C_N(z)-C_1(z)|&\le C_\delta+C|z|L/\delta,\\
        G_N(z)&\le C_\delta+C|z|L/\delta+\tfrac19G_1(9z).
 \end{aligned}                                                       \tag{5}
$$
第一行将每站的 $h$ 投到半径 $\delta L/10$ 的面内方片。改动每片至多 $C L/\delta$。核心的加宽支撑仍有固定比例空隙，用[双向相对密度][mix]逐片与其余全部片分开，每片对数费用 $C_\delta$。还原单片即得两侧。缝先按所属方片的两坐标模三分成九类，用 Hölder 分开，同一类再作上述比较即得第二行。

固定 $z$，直接删缝另付每片 $C |z|(\delta L^2+L)$。故由 (5) 第一行，$R$ 趋无穷时面积单位压强的上、下极限之差，至多
$$
       C|z|(\delta+L^{-1})+2 C_\delta L^{-2}+ C |z|/(\delta L).
$$
非整倍的余条只用 $h$ 有界即可。先送 $L$ 再送 $\delta\downarrow0$，得极限存在。由[去平移差 (2)](potential.md)，选用 $g$ 或 $f$ 得到同一个 $p$。

## 二次系数

对 $\eta>0$ 用两次 Hölder，
$$
 \begin{aligned}
 A_N(\lambda)
  &\le \frac{C_N((1+\eta)\lambda)}{1+\eta}
              +\frac{\eta}{1+\eta}G_N((1+\eta)\lambda/\eta),\\
 A_N(\lambda)
  &\ge (1+\eta) C_N(\lambda/(1+\eta))
                                   -\eta G_N(-\lambda/\eta).
 \end{aligned}                                                       \tag{6}
$$
下界来自将核心写成全部减去缝。令 $b=b_{\lfloor 1/|\lambda|\rfloor}$，对固定 $K>1$ 取
$$
              L=\left\lfloor K/(|\lambda|\sqrt b)\right\rfloor .
$$
由 $S_D(n)\le C n^{-4}$ 可知 $0\le V_M-V_l\le C(1+\log(M/l))$，$M\ge l\ge2$。故 $L\to\infty$ 且 $b_L/b\to1$。发散情形的差至多 $C(1+\log b+\log K)$。以 $a_\delta=(1-\delta)^2$ 记核心面积比，用 (3)，对任意固定实数 $q$，
$$
       C_1(q\lambda)\longrightarrow \tfrac12 v q^2 K^2 a_\delta ,
       \qquad G_1(q\lambda)\longrightarrow
                                \tfrac12 v q^2 K^2(1-a_\delta).
$$
将 (5) 代入 (6)，先令 $N\to\infty$，再除以 $L^2\lambda^2 b$ 并令 $\lambda\to0$。分母趋 $K^2$。除以分母后，(5) 中的误差上极限至多
$C_{\delta,\eta}/K^2+C_\eta/(K\delta)$。再令 $K\to\infty$，得
$$
 \begin{aligned}
 \limsup_{\lambda\to0}\frac{p(\lambda)}{\lambda^2 b}
    &\le \frac v2\left[(1+\eta)a_\delta+
                  9\frac{1+\eta}{\eta}(1-a_\delta)\right],\\
 \liminf_{\lambda\to0}\frac{p(\lambda)}{\lambda^2 b}
    &\ge \frac v2\left[\frac{a_\delta}{1+\eta}-
                  \frac9\eta(1-a_\delta)\right].
 \end{aligned}
$$
依次令 $\delta,\eta\downarrow0$ 即得 (1)。这里缝的代价是其面积比例乘固定倍数，未将不同片的原格记录当作独立。

## 必须保留方向

如将 $D$ 换成 $J=P_1-P_2$，由[面分布稿末节](normal.md)有 $V_R^J\asymp\log R$。发散情形的全部证明照用，故 $p_J(\lambda)\asymp \lambda^2\log(1/|\lambda|)$。因此即使只考虑同一零场模型中一侧的实压强，任何能同时作用于这两个方向的二次上盖仍会出错。

[mix]: ../20261211-tangent-uniqueness/box/posterior.md
