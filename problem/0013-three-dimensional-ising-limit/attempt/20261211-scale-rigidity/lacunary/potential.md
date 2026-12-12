# 二次位置权逆算子的四维正测度

采用[统一谱隙 (1)–(2)](trap.md)与[位置梯度排除 (1)–(2)](rotate.md)及其候选输入。$\mathcal V$ 为二次位置型域，$\mathcal E=L^2(\mathbb R^2,d^2y;\mathcal K)$ 为梯度空间，$\mathcal R=\overline{\operatorname{Ran}D}$。在 $\Omega^\perp$ 上置
$$
     N_{x,r}=2r T_{r,x},\qquad
     \langle v,N_{x,r}v\rangle=
        \int (r^2+|x-y|^2)\|Dv(y)\|^2\,d^2y \quad(r>0).
$$
令 $x,z\in\mathbb R^2$，$r=|z|$，$X_0=(x,z)\in\mathbb R^4$。$X_0$ 只表四维坐标，不表磁场。取 $w\in\Omega^\perp$ 且 $\|H^{-1/2}w\|<\infty$。记
$$
             G_w(x,z)=\langle w,N_{x,|z|}^{-1}w\rangle .
$$
$z$ 的两个坐标仅用于将长度变量径向化。

## 精确表示

存在非负有限测度 $\nu_w$，在 $z$ 的转动下不变，且
$$
 \boxed{\begin{aligned}
    G_w(X_0)&=\int_{\mathbb R^4}\frac{d\nu_w(Y)}{|X_0-Y|^2}
                             &&(z\ne0),\\
    \nu_w(\mathbb R^4)&=\|H^{-1/2}w\|^2,\qquad
               \nu_w\{(x,0):x\in\mathbb R^2\}=0 .
 \end{aligned}}                                                     \tag{1}
$$
在 $z\ne0$ 处给出显式非负密度。置
$$
       b(y)=(x-y,z),\qquad d(y)=|b(y)|^2,\qquad
       v=N_{x,r}^{-1}w,\qquad
       \Pi_d=\operatorname{proj}_{\sqrt d\,D\mathcal V}.
$$
闭性来自[谱隙稿](trap.md)，因为去常数后该带权梯度范数控制底空间。则
$$
 \boxed{\qquad
       \frac{d\nu_w}{d^4 X_0}=
        \frac{2}{\pi^2}\sum_{j=1}^4
             \left\|(I-\Pi_d)\frac{b_j}{\sqrt d}\,D v\right\|^2 .
      \qquad}                                                     \tag{2}
$$
特别是 (2) 的平方和在整个四维空间的积分恰为 $\pi^2\|H^{-1/2}w\|^2/2$。没有遗漏可能在 $r\downarrow0$ 集中的能量。比照 t13v [正损失 (3)](../../20261211-ising-kac-fold/generator/loss.md)，此处每个参数都另有一次带权梯度投影，最后对所有位置和长度积分。

## 变分与超调和

用 $C=D H^{-1/2}$ 表从 $\Omega^\perp$ 到 $\mathcal R$ 的等距同构，取 $a=C H^{-1/2}w$。对 $u\in\mathcal V$ 有 $\langle u,w\rangle=\langle D u,a\rangle$。因而
$$
 \begin{aligned}
   G_w(X_0)
       &=\sup_{u\in\mathcal V}
                  \left(2\Re\langle D u,a\rangle-\|\sqrt d\,D u\|^2\right)
         =\|\Pi_d(a/\sqrt d)\|^2,\\
   G_w(X_0)&\le \int_{\mathbb R^2}
                  \frac{\|a(y)+\ell(y)\|^2}{|x-y|^2+|z|^2}\,d^2y
                \quad(\ell\perp\mathcal R).
 \end{aligned}                                                     \tag{3}
$$
上盖在四维局部可积，远离平面时有限。

先用 $d_\epsilon=d+\epsilon^2$，记 $G_\epsilon(x,z)=G_w(x,\sqrt{|z|^2+\epsilon^2}\,e_1)$，并在 $v,\Pi$ 上加同样下标。固定 $\epsilon>0$，带权型对所有参数局部一致等价，按多项式变化，故逆在 $\mathcal V$ 与对偶间光滑。对 $j$ 微分 $N v=w$ 的弱式，给
$$
       \sqrt{d_\epsilon}\,D\partial_j v_\epsilon
                =-2\Pi_{d_\epsilon}
                          \frac{b_j}{\sqrt{d_\epsilon}}D v_\epsilon .
$$
一阶导数为 $\partial_j G_\epsilon=-2\int b_j\|D v_\epsilon\|^2$。二次求和，用 $\sum b_j^2=d$ 得
$$
     -\Delta_4 G_\epsilon
      =8\sum_{j=1}^4
             \left\|(I-\Pi_{d_\epsilon})
                           \frac{b_j}{\sqrt{d_\epsilon}}D v_\epsilon\right\|^2
        +8\epsilon^2\left\|\frac{D v_\epsilon}{\sqrt{d_\epsilon}}\right\|^2 .
                                                                    \tag{4}
$$
于是 $-\Delta_4 G_\epsilon\ge0$。由 (3)，$G_\epsilon\uparrow G_w$ 于 $z\ne0$ 且在局部一次空间收敛，故 $\nu=-\Delta_4G_w/(4\pi^2)$ 为正测度。远离平面可直接在 (4) 取 $\epsilon=0$，得到 (2)。

## 没有无穷远的调和项

记 $\nu_\epsilon=-\Delta_4 G_\epsilon/(4\pi^2)$。对光滑函数用球平均并由散度定理积分径向导数，得
$$
 G_\epsilon(X_0)-\operatorname{Avg}_{\partial B(X_0,R)}G_\epsilon
       =\int_{|Y-X_0|<R}
          \left(\frac1{|Y-X_0|^2}-\frac1{R^2}\right)d\nu_\epsilon(Y).
$$
四维单位球面面积为 $2\pi^2$。$|X-Y|^{-2}$ 在以 $X_0$ 为心的半径 $R$ 球面上的平均为 $\max(R,|X_0-Y|)^{-2}$，可由内外分别调和、转动不变和远处主项得到。于是 (3) 取 $\ell=0$ 使左侧球平均至多为 $\|a\|^2/R^2$。先送 $R\to\infty$ 得 $G_\epsilon$ 为 $\nu_\epsilon$ 的全空间势，再对势取球平均并乘 $R^2$，由单调收敛得 $\nu_\epsilon(\mathbb R^4)\le\|a\|^2$。

故 $\nu_\epsilon$ 对紧支测试趋于 $\nu$，后者总质量同样至多为 $\|a\|^2$。在 $z\ne0$ 的固定 $X_0$，近端有 (4) 的局部一致光滑界，远端用统一总质量控制，中间去掉小球后用紧支测试。这样得到 (1) 的势表示。

反向由 (3) 的变分式，对任意单位四向量 $\omega$ 且其后两坐标不全为零，以 $R^{-2}u$ 作候选，
$$
    \liminf_{R\to\infty} R^2G_w(R\omega)
             \ge 2\Re\langle D u,a\rangle-\|D u\|^2 .
$$
因为 $u\in\mathcal V$，二次权各项可直接取极限。$D\mathcal V$ 在 $\mathcal R$ 稠密，取上确界得到 $\|a\|^2$。球平均与 Fatou 即给 $\nu(\mathbb R^4)\ge\|a\|^2$。

## 平面部分必须为零

这里才需要[位置梯度排除](rotate.md)。先对任何有限正测度 $\mu$ 及其四维势 $U$ 说明，非负连续紧支 $\varphi$ 满足
$$
  \lim_{\delta\downarrow0}
     \frac1{2\pi\log(1/\delta)}
       \int_{\mathbb R^2}\varphi(x)
            \left(\frac1{\pi\delta^2}\int_{|z|<\delta}U(x,z)\,d^2z\right)d^2x
                 =\int_{\mathbb R^2}\varphi(y)\,\mu(dy,\{0\}).
                                                                    \tag{5}
$$
只需验证位于 $(y,z')$ 的单位质量，并给出可对 $\mu$ 积分的一致界。$z'\ne0$ 时直接趋零。$z'=0$ 时，$|x-y|<1$ 的水平核积分等于 $\pi\log(1+|z|^{-2})$，在小 $z$ 盘平均后为 $2\pi\log(1/\delta)+O(1)$。用 $\varphi$ 在 $y$ 处连续性即可取系数。对任意 $z'$，内圈水平积分的盘平均不超过 $z'=0$ 的对应值，由非负径向递减函数的层集为圆盘；外圈用 $\|\varphi\|_1$。故可用支配收敛。

对 (3) 中每个 $\ell\perp\mathcal R$ 用 (5)，得
$$
        \nu(dy,\{0\})\ \le\ \|a(y)+\ell(y)\|^2\,d^2y .               \tag{6}
$$
同一结论适用于按 $y$ 的任意有限可测分割分别选择不同的 $\ell$，只需在每个分片取 (6)。故可在 (6) 的总质量上界中用任意有限和 $\sum_i b_i(y)\ell_i(y)$ 代替 $\ell$，$b_i$ 为有界标量函数。先令各系数为简单函数，取共同分割，再作有界一致逼近即可。由[位置梯度排除 (2)](rotate.md)，这类和能在 $\mathcal E$ 逼近 $-a$。于是平面总质量为零，完成 (1)。

## 磁点上的数值

取[正高度检验](pole.md)的 $w=u_t^0$。由正时间谱及两面预测，
$$
           \nu_w(\mathbb R^4)=
             \int_0^\infty K_X(2t+s)\,ds<\infty .
$$
收敛由 $\alpha>1/2$。取 $t=1$，则该稿的静态响应 $B_X$ 等于 $2 G_w(0,e_1)$。因而其饱和问题也可视为对 (2) 密度的一份带核积分上盖。总质量和无平面部分并没有给出这一上盖。
