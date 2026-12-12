# 实圆盘逐角频的夹角和两端的方向

本端 ising-c2-08，Lacia。取[两侧角频 (1)–(3)](circle.md)中的三维临界 Ising 模型与候选上游。另用 12 [固定光向动量的内函数 (1)–(3)][fiber]、t16w [单磁支撑及图界 (1)–(3)][mass]、02 [真实长度强预解连续性 (1)][resolvent]及磁切线的紧性、距离流连续性。以下取同一枚圆盘的真实内外磁点。不要求角频相邻时有相同的最佳比例，也不在夹角的测试中乘指数增益。证明只用盘内侧的逐阶上盖及盘内侧角带极限，未要求外侧有逐阶极限。

## 按整数计数的测试

给定 $0<q<1$，任意固定 $0<a_0<b_0$。圆盘半径 $R$，取距圆心 $R\sqrt q$ 和 $R/\sqrt q$ 的同向两点。$b_R^+(q)$ 表盘内点的模四分之一次幂波，$b_R^-(q)$ 表盘外点的模负四分之一次幂波，$\Pi_m$ 为绕圆心自旋 $m$ 的投影。定义
$$
 \begin{aligned}
     d_{m,R}(q)
       &=1-\frac{|\langle\Pi_m b_R^+(q),\Pi_m b_R^-(q)\rangle|^2}
                   {\|\Pi_m b_R^+(q)\|^2\|\Pi_m b_R^-(q)\|^2},\\
     \mathcal A_q(X)&:\qquad
       \liminf_{R\to\infty}\frac1{R^2}
              \sum_{a_0R^2\le m\le b_0R^2}d_{m,R}(q)=0 .
 \end{aligned}                                                       \tag{1}
$$
$d_{m,R}$ 在 $[0,1]$，分母非零由[普通配对 (4)–(5)](circle.md#普通二点中的一份随机游走核)。$\mathcal A_q$ 中允许固定任意一个正长度内角带。下文的条件推导还未在真实模型上证明这样的趋零。

* 若有一枚实际切线 $X$ 满足一个 $\mathcal A_q$，则其正向和反向的**全部**极限点都是伸缩固定点。故已能选到至少一枚实际固定点。若 $X$ 本身非固定，则其两端的磁维数 $d_-,d_+$ 各自唯一，且 $d_->d_+$。不要求两端的场律各只取一个值。
* 若同一 $X$ 满足两个不同的 $\mathcal A_q$，则 $X$ 本身固定。可以取不同角带和不同半径子列。[单倍率稿](shape-gap.md)还将这个充分条件减到一个预先选得充分靠近一的 $q$。
* 在 02 [端点平衡 (6)–(7)][return]及 07 [固定点族选择][choose]的额外候选输入下，若每条切线都满足同一个 $\mathcal A_q$，即得完整 Comparator C。这个推论对任意预定的 $q$ 成立。

## 一侧有界就能读出所有交叉项

沿用[角频稿](circle.md)的 $A_{m,R}(q),B_{m,R}(q)$ 及 $A_u(p,q),C_u(p,q)$。两槽同时放大不改夹角，而且两个角频符号给出相同读数。取 (1) 所用趋零子列。为简便暂去 $m,R$ 下标，写
$$
                C(p,q)=\langle A(p),B(q)\rangle .
$$
这为严格正实数。把 $A(q)$ 投到 $B(q)$ 一维直线上，记系数为 $\lambda$，即
$$
     \lambda=\frac{C(q,q)}{\|B(q)\|^2},\qquad
       \|A(q)-\lambda B(q)\|=\|A(q)\|\sqrt{d_{m,R}(q)} .
$$
由 (2) 的盘内逐阶上盖，$\|A(p)\|,\|A(q)\|\le C$，且 $\lambda\le\|A(q)\|^2/C(q,q)\le C$。因此对任意固定 $0<p<1$，
$$
 \left|\langle A(p),A(q)\rangle
            -\|A(q)\|^2\frac{C(p,q)}{C(q,q)}\right|
                                \le C_p\sqrt{d_{m,R}(q)} .
$$
事实上第一项与 $\lambda C(p,q)$ 的差直接由投影误差给出，且 $\lambda C(q,q)=\|A(q)\|^2(1-d_{m,R}(q))$。这里不把 $\|B(q)\|$ 当成有共同上盖的量。

在右边按 (1) 和 Cauchy 取平均，左边可乘任意关于 $u=m/R^2$ 的连续测试。按角频稿 (2)–(3) 得
$$
           A_u(p,q)= A_u(q,q)\frac{C_u(p,q)}{C_u(q,q)}
                         \qquad(a_0<u<b_0,\ 0<p<1).
                                                                    \tag{2}
$$
由极限核连续性，将测试等式恢复到每个 $u$。对每个固定 $p$ 都可用原来的同一子列。

置 $\gamma=1/q,\ t=(1-q)/(4u),\ s=(1-p)/(4u)$。注意
$\sqrt{1-pq}/\sqrt{1/q-p}=\sqrt q$，不依赖 $p$。移一次长度指数后，(2) 变成
$$
     \langle v_s,e^{(1-q)h/(4t)}v_t\rangle
                              =\alpha(t)n(s+\gamma t).
$$
$0<(1-q)/(4t)<1/(4t)$，故这一正指数是普通向量的严格内点。先对 $s$ 用实解析性扩大到全部正轴。令 $s\downarrow0$，把指数移到 $v_s$ 后可去掉它，代价趋零。具体在 $\sqrt s$ 单位取[余弦片](critical.md#热波的域)，对固定 $u$ 有
$\|(e^{u h}-1)v_s\|\le C_u(s^{1-\delta_- /2}+s^{1-\delta_+/2})$。因而 $\alpha(t)=n(t)/n(\gamma t)$。再对 $t$ 作同一实解析延拓，得
$$
 \boxed{\qquad
     \langle v_s,e^{(1-q)h/(4t)}v_t\rangle
           =\frac{n(t)}{n(\gamma t)}\,n(s+\gamma t)
                            \qquad(s,t>0).
 \qquad}                                                            \tag{3}
$$
这是单磁**压缩**式。若只用 (3)，尚不能把它当成全向量的[可变比例等式](proportion.md#一段共线)。按[长度单位换元](uniform.md#换元和定量差)两侧有相同的缩放。因指数域有严格余量，用 02 [强预解连续性][resolvent]和稍大指数的一致上盖，(3) 在 $X$ 的全轨道闭包上仍成立。

## 对数损失是有界量的沿流导数

写
$$
  a=\log\gamma,\qquad b=\log(1+e^{-a}),\qquad
  \eta=\tanh(a/2),\qquad N_X(y)=\log n_X(e^y).
$$
令 $Y$ 是标准 Cauchy 变量，密度 $1/(\pi(1+Y^2))$，下式中只对 $Y$ 取期望，
$$
       Z_a=\log\frac{2(1+\eta)}{1+\eta^2Y^2},\qquad
       \mathbb E Z_a=b .
$$
均值用 $\mathbb E\log(1+\eta^2Y^2)=2\log(1+\eta)$。取
$$
     \mathcal D_X(y,a)=
       \mathbb E N_X(y+Z_a)
         -\log \langle v_t,e^{(1-q)h/(4t)}v_t\rangle,\qquad t=e^y .
$$
这正是 12 [纤维内函数 (2)][fiber]在 $s_*=1/(4t(1+\eta))$、参数 $-i\eta$ 的负对数模平方。确实 $u_{s_*(1+\eta)}=v_t$，$2s_*\eta=(1-q)/(4t)$，外函数的实边平方为 $n(1/(2s_*(1+x^2)))$，从 $-i\eta$ 的 Poisson 权对应 $x=\eta Y$。于是 $\mathcal D_X\ge0$。若任何一处取零，内函数在一个内点取单位范数，恒为常向量，故 12 纤维稿 (1) 的余项为零，整场固定。反向固定时处处等号。

在 (3) 取 $s=t$ 给
$$
      \mathcal D_X(y,a)=\mathbb E N_X(y+Z_a)-N_X(y)
                             -N_X(y+a+b)+N_X(y+a).
                                                                    \tag{4}
$$
由于 $\mathbb E Z_a=b$，写
$$
 \begin{aligned}
     G_a(X)=\frac12\left[
        \mathbb E\int_0^{Z_a} (N_X(v)-N_X(0))\,dv
          -\int_a^{a+b}(N_X(v)-N_X(0))\,dv\right] .
 \end{aligned}
$$
$N_X'$ 有共同上盖，$\mathbb E Z_a^2<\infty$，故 $G_a$ 在紧切线集有界连续，沿流连续可微。按质量单位换元，
$$
      N_{\sigma_s X}(v)-N_{\sigma_s X}(0)=
                          N_X(v+2s)-N_X(2s).
$$
因此在满足 (3) 的闭轨道上
$$
              \dot G_a(X)=\mathcal D_X(0,a),\qquad
      \frac{d}{dy}G_a(\sigma_{y/2}X)=\tfrac12\mathcal D_X(y,a).
                                                                    \tag{5}
$$
这里 $G_a$ 对所有切线都有定义，等式却只用于满足 (3) 的切线。

沿指定轨道 $G_a$ 非减且有界。任一端点集上其值恒定，而端点集在全流下不变。因此 (5) 使每个端点固定。特别不需先假设固定点存在或轨道本身回归。

## 两端的磁维数

令
$$
         S(a)=\sum_{j\ge1}\frac{(1-e^{-aj})^2}{j^2}
                         =2\int_0^a\log(1+e^{-x})\,dx .
$$
第二式由逐项求导再用 $S(0)=0$。有 $\operatorname{Var}(Z_a)=2S(a)$。确实取 $Y=\tan\theta$，$\theta$ 均匀于 $(-\pi/2,\pi/2)$。去掉均值后
$$
           Z_a-b=2\log|1+e^{2i\theta}|
                         -2\log|1+e^{-a}e^{2i\theta}|.
$$
由二次 Fourier 等距得结论，第一项可先从单位圆内逼近。于是维数 $d$ 的固定点上
$$
      G_a=-\tfrac12(d-1/2)\,[S(a)-ab].
$$
括号严格正，因为 $S(a)>2ab$。两端各自的维数唯一，记 $d_-,d_+$，此处指反向和正向的极限点。由 (5) 积分即得
$$
 \boxed{\qquad
    \int_{\mathbb R}\mathcal D_X(y,a)\,dy
                   =[S(a)-ab](d_--d_+).
 \qquad}                                                            \tag{6}
$$
非固定时严格正。所以在[非固定轨道稿](../screen/excursion.md#二分)的第二种见证上，即便只知 (3)，也会与该见证的端点方向矛盾。

若全部实际切线满足同一 $\mathcal A_q$，则 $\dot G_a$ 全域非负。若有非固定切线，按 02 [回归平衡 (6)–(7)][return]取非固定集上的不变测度，负部为零即够该稿的适用条件，故导数平均必须为零，与非固定集上的严格正性矛盾。于是按 07 [固定点族的选择][choose]得完整 C。这个推论没有把任意不变测度都赋予端点平衡性质。

## 两枚不同的倍率

假设 (3) 对两个不同的 $q_1,q_2$ 均成立，记 $a_i=-\log q_i,\ r_i=1-q_i,\ R_i=r_i/q_i,\ s_{ij}=1/q_i-q_j$。在同一指数 $e^{u h}$ 下用
$t_i=r_i/(4u)$，取 (3) 的另一个参数 $s=t_j$。长度算子自伴且磁配对为实，故交换 $i,j$ 得，写 $y=-\log(4u)$，
$$
 \begin{aligned}
   &N_X(y+\log r_1)+N_X(y+\log s_{12})-N_X(y+\log R_1)\\
     &\qquad =
      N_X(y+\log r_2)+N_X(y+\log s_{21})-N_X(y+\log R_2) .
 \end{aligned}                                                       \tag{7}
$$
令 $\mu$ 为上式左右移项后的六个平移量所带的有号原子测度，左边三项依次系数 $1,1,-1$，右边取反。则 $\mu$ 的零、一次矩均为零，而
$$
 \begin{aligned}
     \tfrac12\int z^2\,d\mu(z)
         &= a_1\log\frac{1-q_1 q_2}{1-q_1}
               - a_2\log\frac{1-q_1 q_2}{1-q_2}\\
         &=a_1a_2\int_0^1
             \left(\frac1{e^{a_1+a_2 t}-1}
                            -\frac1{e^{a_2+a_1 t}-1}\right)dt\ne0 .
 \end{aligned}
$$
因此 $\int d\mu(z)\int_0^z (N_X(y+t)-N_X(y))\,dt$ 不依赖 $y$，由 (7) 对 $y$ 求该原函数的导数即可。沿两端取极限，在每个端点这个常数是
$-\frac12(d_\pm-1/2)\int z^2\,d\mu(z)$。故 $d_-=d_+$，由 (6) 得整场固定。这里两次 (1) 不要求同一条半径子列。

[fiber]: ../../20261212-ising-12-scale-flow/cone/fiber.md
[mass]: ../../20261211-conformal-locality/light/scalar.md
[resolvent]: ../../20261211-ising-c4-02-entropy/infinite/cone.md
[return]: ../../20261211-ising-c4-02-entropy/balance/return.md
[choose]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
