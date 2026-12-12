# 二次权法向预测在单点能量空间中的全部高度

本页沿用[前稿](moment.md)的模型与候选前提。还用 c4-05 的[法向正性 (1)][normal]、[平方标定 (1)、(8)][square]、[单高度近面窗 (1)][profile]、[真空三点 (1)][triple]，t13t 的[平面法向消失 (2)][plane]及[质量谱 (5)–(6)][mass]。以下空间只用面预测的单点能量，不需要 c4-07 的[相对梯度入域][domain]。

## 高度向量

在固定切线 $X$ 与真平面点 $z$，把正高度紧支有界读数按局部能量 $e_z$ 商掉零空间再完备化为实 Hilbert 空间 $\mathcal H_z$，向量写成 $[F]_z$。应力在正高度用分离壳代表。相同预测给出同一个向量，因为能量密度在 $z$ 连续，积分是 $A$ 的型。以 $q(x)=|x|^2/2$ 定义
$$
 \begin{split}
       P_z(t)&=\int_{\mathbb R^2}[\Theta(x,t)]_z\,d^2x,\\
       Q_z(t)&=\lim_{R\to\infty}
                  \int_{\mathbb R^2}q(x)\chi(x/R)[T_{33}(x,t)]_z\,d^2x ,
                              \qquad t>0 ,
 \end{split}
$$
$\chi$ 为原点邻域恒一的光滑紧支径向截断。两个向量均存在。第一式绝对积分，第二式按环带求和，$q$ 换成 $|x-z|^2/2$ 得到同一向量。记
$$
              k_X(t)=2\pi\int_t^\infty r b_X(r)\,dr
                   =\int_{(0,\infty)} e^{-tm}\,d\eta_X(m)
$$
其中 $\eta_X$ 用[质量谱稿][mass]的 $\eta_0$。有逐切线恒等式
$$
 \boxed{\begin{aligned}
      Q_z(t)&=\int_t^\infty (u-t)P_z(u)\,du ,\\
      \langle Q_z(t),Q_z(s)\rangle
        &=\int_{(0,\infty)} e^{-(t+s)m}m^{-3}\,d\eta_X(m).
 \end{aligned}}                                                   \tag{1}
$$
若 C 失败，取[同一测度](weight.md)后恰有
$$
 \boxed{\displaystyle
       \int\langle Q_z(t),Q_z(s)\rangle\,d\mu(X)
                      =\frac{\pi}{12(t+s)}.}                         \tag{2}
$$
例如，对任意 $R>0$，
$$
     \int\left\|\int_0^R Q_z(t)\,dt\right\|^2 d\mu(X)
                      =\frac{\pi\log 2}{6}R.                        \tag{3}
$$
因此在全高度积分中直接取能量范数会损失无穷远控制，即使先将三维切线作轨道平均仍然如此。

## 逐个高度的能量局部化

由[平方标定 (7)–(8)][square]先取 $t=1$，把应力点用固定小球的有界壳代表替换。全体位置上有
$$
        \|[T_{ij}(x,t)]_z\|\le C t^{-9/2}(1+|x-z|/t)^{-3}.         \tag{4}
$$
量纲由 $T$ 的三次与 $e_z$ 在相似换元下的三次得到，参见[单梯度稿 (3)][rank]。任意固定阶位置导数多付 $t^{-1}$ 的相应幂，因正高度远离平面时可以用[点插入][point]，同一小壳中取导数代表。故有限坐标上的积分可在能量空间中强积分。对迹，(4) 右边另可乘 $D(\sigma_{\log t}X)$，由[单迹稿 (3)](weight.md)及 (7)–(8) 对固定支撑上确界一的统一性。于是
$$
             \|P_z(t)\|\le C t^{-5/2}D(\sigma_{\log t}X)           \tag{5}
$$
对本页平均所用的切线成立，对一般切线用 $D=1$。

先证明任意两枚应力分量 $I,J$ 的整面向量内积恒等式。记 $P_z^I(t)=\int[I(x,t)]_z\,d^2x$，则
$$
  \langle P_z^I(t),P_z^J(s)\rangle
    =-\partial_s\int_{\mathbb R^2}
             \langle (\theta I)(0,-t) J(x,s)\rangle_X\,d^2x .      \tag{6}
$$
右边 $\theta I$ 含张量镜像符号。确实，把左边写成 $x,y$ 积分，按水平平移把 $x$ 处第一枚插入移到零。第二枚位置变为 $y-x$，能量位置变为 $z-x$。先积能量位置，由 $\int e_w(F,G)\,d^2w=\langle u_F,A u_G\rangle$ 得右边。换序用 (4) 的两个可积核。在正高度上 $u_{J(x,s)}$ 随 $s$ 增加按平面半群作用，因而可取导数。反射及分离应力核的导数界允许对剩余水平积分微分。

由[平面法向消失][plane]及 (6)，$P_z^{T_{33}}(s)=0$。同式在两端取迹得
$$
                 \langle P_z(t),P_z(s)\rangle=-k_X'(t+s).           \tag{7}
$$
两式都对每个固定 $z$ 成立，无需将面积平均与轨道平均相混。

## 二次权的两次导数

先把 $q$ 的中心选在 $z$。半径 $R\ge C t$ 的二幂环带中，[近面窗 (1)][profile]结合平方标定给出
$$
 \left\|\int a(x)[T_{33}(x,t)]_z\,d^2x\right\|
       \le C R^{-5/2}\big(\|a\|_\infty+R\|\nabla a\|_\infty\big)     \tag{8}
$$
对支在该环带的光滑权成立。具体把[近面窗][profile]中的 $d$ 取成 $R$，内端磁窗宽为 $h$，乘 $d_X(h)^{1/2}\lesssim h^{-3/2}$ 后送 $h$ 至零。$a$ 内含 $q$ 时只需 $O(R^{-1/2})$，故按二幂环可和。$|x-z|\lesssim t$ 直接用 (4)，得 $\|Q_z(t)\|\lesssim t^{-1/2}$。任意固定的平滑截断形状及中心平移给同一极限，由末环的同样上盖。此论证也适用于一次权和常权。

守恒在正高度的每个紧区间给出能量空间值的分布式
$$
  \partial_t^2\int a(x)[T_{33}(x,t)]_z\,d^2x
         =\sum_{i,j=1}^2\int(\partial_{ij}a)(x)[T_{ij}(x,t)]_z\,d^2x .
$$
确实先对紧支高度光滑测试积分，所得正高度读数由分离守恒对全部面资料的预测为零，故在 $e_z$ 中为零。令 $a=q\chi(\cdot/R)$，左侧由 (8) 在紧高度区间一致收敛，右边因 Hessian 一致有界而用 (4) 通过。常权与一次权的对应极限二阶导数为零，且均在 $t\to\infty$ 时趋零，故它们的极限恒零。这也说明 $q$ 的中心无关。二次权给 $Q_z''(t)=P_z(t)$，因为两枚水平对角应力之和等于迹减去 $T_{33}$，后者整面向量已证为零。由 (5) 及 $\|Q_z(t)\|\lesssim t^{-1/2}$ 消去两份仿射解，得到 (1) 首式。

按 (7) 计算两份向量的配对，$-k_X'(t+s)$ 的谱权为 $m\,d\eta_X$，每次高度的两次积分付 $m^{-2}$。从而得到 (1) 次式。由 $\eta_X([0,r])\lesssim r^4$，谱权在零附近可积。按 $\int b_X(r)d\mu(X)=r^{-6}$，有 $\int k_X(u)d\mu(X)=\pi/(2u^4)$。在 (1) 次式用
$$
        \int_0^\infty \tfrac{a^2}{2} k_X(t+s+a)\,da
$$
替代右侧，全部非负，可交换积分，得 (2)。最后 $1/(t+s)$ 在正方形 $(0,R)^2$ 的积分为 $2R\log2$，得 (3)。

## 与真面形变合流

给离 $z$ 正距的紧支光滑 $g$，记
$$
      G_z(g)=\lim_{s\downarrow0}\int g(x)[T_{33}(x,s)]_z\,d^2x .
$$
[真空三点 (1)][triple]给两高度内积独立取极限，故有强极限，$\|G_z(g)\|^2=V_z(g,g)$。对支撑互隔的 $f,g$，由[双通量 (2)][pair]，对每个 $t>0$ 有
$$
           H_X(t;f,g)=-\int f(z)\langle G_z(g),Q_z(t)\rangle\,d^2z .
                                                                    \tag{9}
$$
先截断 $q$，把 $C_X(f,g)$ 写为 $-\lim_{s\downarrow0} L_f u_{T_{33}(g,s)}$。按法向能量配对后，$s\downarrow0$ 时 $G_z(g)$ 的近似在 $\operatorname{supp} f$ 上一致有界，撤 $q$ 截断时 (8) 也一致。这证明 (9)，并未在 $L^2(\pi)$ 中对 $u_{T_{33}(g,s)}$ 取边界值。

特别对几乎处处 $z$ 及每枚固定 $g$ 支撑外，(9) 与[前稿 (1)–(3)](moment.md)给
$$
       \boxed{\displaystyle
          \int d\mu(X)\int_0^\infty
             \langle G_z(g),Q_z(t)\rangle\,dt
              =\frac1{12}\int \frac{g(x)}{|x-z|^4}\,d^2x .}          \tag{10}
$$
确切说，(9) 对 $f$ 任意，故其被配密度由前稿的 $B_X$ 核表达，先在任意固定 $t$ 取密度，再以 (3) 及高度积分控制其 $L^1(d\mu\,dt)$，不以两因子范数乘积估计大高度。对固定 $g$，在 $z$ 远离其支撑的任一紧片上，此配对关于 $z$ 连续，因 (8) 的尾界和 $G_z(g)$ 的近似均在紧片上一致。前稿 (3) 对 $|x-z|$ 在固定正紧段时有不依赖 $z$ 的可积包络，故几乎处处的上盖也对每个 $z$ 有效。再以支配收敛就使 (10) 对每个 $z$ 成立。此处只在配对意义下比较不同的 $\mathcal H_z$。

[normal]: ../../../20261211-ising-c4-05/energy/normal.md
[square]: ../../../20261211-ising-c4-05/energy/square.md
[profile]: ../../../20261211-ising-c4-05/energy/profile.md
[triple]: ../../../20261211-ising-c4-05/energy/triple.md
[rank]: ../../../20261211-ising-c4-05/energy/rank.md
[plane]: ../../../20261211-conformal-locality/trace/plane.md
[mass]: ../../../20261211-conformal-locality/choice/comparison/mass.md
[point]: ../../../20261211-conformal-locality/local/point.md
[pair]: ../../../20261211-ising-c4-03-even-channel/plane/pair.md
[domain]: ../../../20261211-ising-c4-07-radial-comparison/shell/transfer.md
