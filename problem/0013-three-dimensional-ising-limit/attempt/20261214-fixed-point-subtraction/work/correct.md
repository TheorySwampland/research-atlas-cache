# 修正盘余项的有限区间下盖

采用[首矩 (1)–(7)](pivot.md)及[形状 Hessian (1)–(4)](shape.md)。见下一篇[变动长度](vary.md)如何选取这些区间。以下 $f(r,l)$ 为半径 $r$、直长 $l$ 的圆头条熵，$b(r)=s(r)-ar$，$s(r)$ 为盘熵，$c=1/\pi$，$C_*=2\pi/[c^2(2-\pi/2)]$。定义
$$
              \mathcal H(r,l)=b(r)+2\pi M(r,l),\qquad
              M(r,l)=\int_0^{l/2} v g_{r,l}(v)\,dv ,
$$
$g_{r,l}$ 是顶边上离右切点 $v$ 处的平均根条件熵增。以前两篇的同一位置扰动在先，得
$$
 \boxed{\begin{aligned}
     \partial_r\mathcal H
       &\ge \pi(f_l-a/\pi)
              +C_* l(f_{ll}-2c f_{rl}+2c^2 f_{rr}),\\
     \partial_l M &\ge \tfrac18 l f_{rl}.
 \end{aligned}}                                                     \tag{1}
$$
两式是独立偏导数。第一行就是前两篇的合并，剩下的跨侧量已经全部换成圆头条上的普通二阶导数。这里保留 $f_{rr}$ 的符号。

第二行给出改长度时所需的方向。令 $G=\int_0^{l/2}g(v)dv$，$H$ 为两只帽的根熵增对弧长的总积分。则 $f_r=4G+H$，在各自的圆心固定下加长，另一端的条件只增，故 $H_l\le0$。同样 $P(v)=-\partial_l g(v)\ge0$。于是
$$
 \begin{aligned}
       \partial_l M
          &=\frac l4 g(l/2)-\int_0^{l/2} v P(v)\,dv\\
          &=\frac l8(f_{rl}-H_l)
                           +\int_0^{l/2}(l/2-v)P(v)\,dv .
 \end{aligned}                                                       \tag{2}
$$
特别 (1) 没有把中点值单独上盖。

## 1　对数半径和宽度比

写 $r=e^t$、$u=l/r$，取函数
$$
 \begin{aligned}
  m(t,u)&=f(r,ru)-a(r+ru/\pi)=B(t)+J(t,u),\quad B(t)=b(e^t),\\
  J(t,u)&=F_r(ru)-u x(t),\quad v(t,u)=\partial_u J(t,u),\\
  x(t)&=r i_{\rm lat}(2r),\qquad y(t)=r L(r).
 \end{aligned}
$$
$F_r(s)=d_r(s,\infty)$，见[直扫 (1)–(4)](sweep.md)。以下用原格未扰动的量陈述估计，
$$
 \begin{aligned}
     B'&=\pi(y-x),\qquad 0\le x\le C,\quad y\ge0,\\
     -x&\le v\le y-x,\qquad |J|\le u(x+y),\qquad v_u\le0 .
 \end{aligned}                                                       \tag{3}
$$
本页从小半径起直接取原定义，负时间时 $x,y$ 也有界。小盘的根熵增不超过 $\log 2$，条带率非负有界。允许 $L$ 以有根方式赋值。变量换元给
$$
 \begin{aligned}
  r(f_l-a/\pi)&=v,\qquad r^2 f_{ll}=v_u,\\
  r^2 f_{rl}&=v_t-v-u v_u,\\
  r^2 f_{rr}&=m_{tt}-m_t-2u(v_t-v)+u^2v_u .
 \end{aligned}
$$
沿 $u=u(t)>0$，用点记沿路径导数。要求
$$
    u\le1,\qquad u+\dot u\ge0,\qquad
    |\dot u|+|\ddot u|\le C_0 u .
$$
沿路径 $m_{tt}-m_t=\ddot m-\dot m-2\dot u\dot v+\dot u^2 v_u+(\dot u-\ddot u)v$。因此
$$
 \begin{split}
     \tfrac{d}{dt}\mathcal H(r,ru)
      \ \ge\ &\pi v+C_*u v_u
       -C_*u(2c+4c^2 u)[\dot v-v-\dot u v_u]\\
       &+2C_*c^2 u[\ddot m-\dot m-2\dot u\dot v+
                           (\dot u^2+u^2)v_u+(\dot u-\ddot u)v]\\
       &+2C_*c u^2 v_u
        +\tfrac\pi4 u(u+\dot u)[\dot v-v-(u+\dot u)v_u].
 \end{split}                                                        \tag{4}
$$
保留等号右边这些系数，以免在小 $u$ 乘上大的导数时错配量纲。

## 2　沿轨道积分

令 $\psi\ge0$ 为紧支光滑函数。由 (3)–(4)，有常数 $A,C$ 只依赖 $C_0$ 和绝对常数，使
$$
 \begin{aligned}
    -\int \psi'(t)\mathcal H(r,ru)\,dt
          &\ge \int\psi(\pi v+A u v_u)\,dt\\
          &\quad-C\int (\psi+|\psi'|+|\psi''|)\,u(1+y)\,dt .
 \end{aligned}                                                       \tag{5}
$$
含 $\dot v$ 的项分部一次，系数和它的导数都为 $O(u)$。$\ddot m-\dot m$ 中 $J$ 分部两次，$B$ 分部一次再用 (3)。$v_u$ 前的总系数至多 $A u$，与 $v_u\le0$ 合用。可在 $|\dot u|\le u$ 下固定 $A$，此时 $A$ 不依赖二阶导数界。

严格地说，未扰动时 $v_u$ 只按负测度在 $u$ 方向理解。(5) 先对一张带连续参数的路径表取平均，使该项能在 $u$ 上直接分部。做法是先在受扰版本中完成 (4)、(5) 的分部运算，涉及 $v_u$ 只保留最不利系数 $A u$。其它量在紧参数区间的未扰动极限由[首矩第 1 节](pivot.md)的单根传递得到，$v$ 只需用 $r(f_l-a/\pi)$，不涉受扰条带率。$m,B$ 由有限区域熵收敛。这以后才用 (3) 对分部后的量上盖。路径表下、上端出现的 $v$ 若落在格量的跳点，取有根导数版本或先在参数上作任意小的额外平滑。固定正半径和正长的圆头条正常进入根的公式有连续的一阶导数，因对每个方向和各个格矢的并列只需删去零测的扇区参数。直接按有限格胞中的格矢数分段，也足以用几乎处处的端点。

**后续。** 不可在 (5) 中先让 $u$ 为常数再按全时间求和。$u\int y$ 可能积累，且 $v_u$ 项可能把局部盈余全部吃掉。下一篇同时处理两项。
