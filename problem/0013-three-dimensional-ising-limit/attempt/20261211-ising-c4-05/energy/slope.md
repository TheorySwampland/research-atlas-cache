# 板厚的两种无量纲斜率及平方差

**ising-05 第二批，2026-12-12 UTC，条件证明。** 用本端[面积稿 (1)](../information/area.md)、[平板核 (1)](../information/strip.md)、[混合三点 (1)–(3)](../information/third.md)、[旋转与二阶矩 (1)–(4)](../information/virial.md)及[信息压力平衡 (1)–(4)](pressure.md)。本页的 $m$ 是允许总质量无穷的同一份非定常测度。$J_X(t)=\int K_X(t,z)\,d^2z$。

## 板厚导数的上盖

每一条实际切线有
$$
       J_X\in C^{0,1}_{\rm loc}(0,\infty),\qquad
                 |J'_X(t)|\le C t^{-5}\quad\text{几乎处处}.        \tag{1}
$$
这使 $S_X''=2J_X$ 成为处处的经典二阶导数。先取 $1\le t\le2$，沿用旋转稿 (3) 的有限宽度 $i$：
$$
      z_a\partial_t K_i-(t-i)\partial_{z_a}K_i=F_{i,a},\qquad
      F_{i,a}=4\int y_a n_t^{i,0;i}(y,z)\,d^2y .
$$
按该稿 (3) 后的奇部计算及混合三点稿 (1)，$|F_i|\le C e^{-c|z|}$。具体在 $|y|\le c_0$ 用 $C |y|(|y|\vee i)^{-3+\epsilon}$，其余用指数尾。方程各行乘 $z_a/(|z|^2+\delta^2)$ 后求和，再对 $z$ 积分，
$$
 \partial_t\int\frac{|z|^2 K_i(t,z)}{|z|^2+\delta^2}\,d^2z
       =-(t-i)\int\frac{2\delta^2 K_i(t,z)}
                             {(|z|^2+\delta^2)^2}\,d^2z
                 +\int\frac{z\cdot F_i(t,z)}{|z|^2+\delta^2}\,d^2z .
                                                                    \tag{2}
$$
第一项的核行和为 $2\pi$，$K_i\le C e^{-c|z|}$；第二项只需积 $C|z|^{-1}e^{-c|z|}$。无穷远截断由同一上盖去掉。左侧原函数在每个固定 $i$ 时连续，可由平板转动稿的固定内测量极限，或先把两张面裁到大盒、由分离平移连续性及平板指数屏蔽传回。先送 $\delta\downarrow0$，后送 $i\downarrow0$，各原函数逐点收敛，故 $J_X$ 有同一 Lipschitz 界。再作尺度换元即 (1)。

## 斜率与回归

下文在 $t=1$ 书写，$S=S_X(1),D=D_X(1),J=J_X(1)$。令
$$
    R=\frac{D}{S},\qquad Y=\frac{2J}{D},\qquad
    V=2S-D,\qquad U=\log(R/2).
$$
$R,Y$ 分别是 $S_X(t),D_X(t)$ 对板厚的负对数导数。对任意固定 $t$，把 $S,D,J$ 换为 $t^2 S_X(t),t^3D_X(t),t^4J_X(t)$ 即为同样的断言。各量有一致界，$S,D,R$ 有正下盖。点号为 $\sigma_u$ 方向导数。由 (1) 及面积稿，
$$
 \begin{aligned}
      \dot S&=V, &\quad \dot D&=3D-2J,\\
      \dot V&=4S-5D+2J, &\quad \dot U&=1+R-Y .                   \tag{3}
 \end{aligned}
$$
$\dot U$ 沿轨道一致 Lipschitz。$V,U,R-2$ 都在 $L^1(m)\cap L^2(m)$，由压力平衡稿。所用的 $D,J$ 关于 $X$ 可测，因为它们可由连续的 $S$ 及沿轨道的差商极限算出。

有两个有号的恒等式，
$$
       \boxed{\qquad
          \int V D\,dm=-\int V^2\,dm,\qquad
          \int V J\,dm=-\frac52\int V^2\,dm .
       \qquad}                                                     \tag{4}
$$
确实 $\int VS\,dm=0$ 由压力平衡稿 (2) 取平方函数。又 $\int V\dot V\,dm=0$，因 $V^2$ 可积、其轨道导数可积，对有限时间段用不变性和 Fubini 即可。代入 (3) 解出两式。更一般地，对任意 $C^1$ 函数 $f$，
$$
      \int f(S)VJ\,dm
          =-\frac52\int f(S)V^2\,dm-\frac14\int f'(S)V^3\,dm .
$$
这是对 $f(S)V^2$ 用同一步骤。

第二种写法只比较两个无量纲量，
$$
  \boxed{\quad
       \int (Y-3)^2\,dm
          =\int (R-2)^2\,dm+\int |\dot U|^2\,dm<\infty .
  \quad}                                                          \tag{5}
$$
先证明 $\dot U\in L^2(m)$。由不变性，
$$
   \int\frac{|U\circ\sigma_u-U|^2}{u^2}\,dm
       =-\int U\frac{U\circ\sigma_u+U\circ\sigma_{-u}-2U}{u^2}\,dm
       \le C\int |U|\,dm .
$$
末式用 $\dot U$ 一致 Lipschitz。Fatou 给二次可积。对任一连续 $\psi$ 于 $R$ 的正紧值域，取原函数 $P$ 满足 $P(2)=0$ 及 $P'(r)=(r-2)\psi(r)/r$。$P(R)$ 及其导数均可积，故
$$
        \int(R-2)\psi(R)(Y-1-R)\,dm=0 .                            \tag{6}
$$
取 $\psi=1$，用 (3) 即得 (5)。更具体地，在 $|R-2|\ge\epsilon$ 的任一正质量部分按 $R$ 的值截取时，条件均值满足 $E_m[Y\mid R]=1+R$。这里是对受限的有限测度求条件均值，依据 (6) 的有号推前测度为零。$R=2$ 的层上 $\dot R=0$ 几乎处处，由沿每条轨道的水平集上导数消失及不变性。

若 (5) 中两份偏差的平方积分相等，则 $R=2$ 几乎处处。因为 $\dot U=0$ 几乎处处，所以几乎每条轨道有常值 $R$，由 Fubini 与轨道连续性即可。此时沿轨道 $\dot S=(2-R)S$，而 $S$ 有统一的上下正界，故 $R=2$。反过来 $R=2$ 时 $Y=3$。因此只要 $R$ 在某个正质量集上不是二，(5) 的平方差严格正。

## 还需核对的方向

由[信息应力积分 (1)](tension.md)，$V$ 是整条高度的应力迹配对，(4) 给它与相向两端平方核总量的非正相关。由[二阶矩稿 (1)](../information/virial.md)，
$$
                R+1=\frac{1}{S}\int |z|^2(K-H)(1,z)\,d^2z,
$$
这里 $H$ 指同面两端平方核差。因此若可由真实双面或熵不等式反向比较 (5) 中两份偏差的二阶矩，就能使面积读数沿 $m$ 几乎每条轨道恒定。尚未得到这样的反向比较，也未证明一条切线的 $t^2S_X(t)$ 恒定就足以识别全场的尺度律。
