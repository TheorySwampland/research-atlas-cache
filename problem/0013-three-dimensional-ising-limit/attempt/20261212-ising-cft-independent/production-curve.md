# 交叉下盖在两段开区间上确定精确的角指数

采用[低侧主项 (1)–(3)](production-pole.md)、[四体产生 (1)](production.md)与 t13y 的[交叉角积分 (1)–(6)](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/angle-edge.md)（research-task@65b7b49a859f307ebefad317be343484e69e5e07）的条件。写
$$
       T(x)=4x/(x-1),\qquad U(w)=w/(w-4)=T^{-1}(w).
$$
存在 $2$ 的一个开邻域 $\mathcal L$，其像 $\mathcal H=T(\mathcal L)$ 是 $8$ 的开邻域，满足
$$
  \boxed{\begin{aligned}
         a(x)&=T(x) &&(x\in\mathcal L),\\
         a(w)&=U(w) &&(w\in\mathcal H),\\
         \Lambda_{P_4}(w)=\Lambda_I(w)
                &=\operatorname{arcosh}\left(1+\frac{2w}{(w-1)(w-4)}\right)
                                       &&(w\in\mathcal H).
  \end{aligned}}
 \tag{1}
$$
$a(v)=(v-1)\sinh^2(\Lambda_I(v)/2)$。取的是按任意小开邻域积分的上确界，不要求单能量的例外集为空。特别在整个 $\mathcal H$ 中的任意开段内，都有无穷多个正偶 $j$ 的四枚最低粒子产生概率有正积分。

## 把低侧接触点连续扫过一段

取 $\varepsilon=10^{-8}$ 及 $q$ 在 $10$ 旁，记对称函数
$$
              F_q(v,t)=v t+\varepsilon(v+t-q)^2.
$$
对 $x$ 在[低侧恒等式 (3)](production-pole.md)的区间内，
$$
           R_\ell(x,q)=F_q(x,T(x)),\qquad
                     xT(x)=16+4(x-2)^2/(x-1).
$$
在 $(x,q)=(2,10)$ 有 $\partial_x R_\ell=0,\ \partial_x^2 R_\ell=8+18\varepsilon>0$ 及
$\partial_q\partial_x R_\ell=-2\varepsilon(1+T'(2))=6\varepsilon$。故在二旁固定足够小的闭区间，$q$ 在十旁足够小时有唯一内极小 $x=x(q)$，实解析且导数非零。$w(q)=T(x(q))$ 同样实解析且导数非零。

由所引[交叉稿的首触点 (6)](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/angle-edge.md#the-crossed-pair)，相应低侧极小点必与另一根的高侧点相接，故
$$
                    a(w(q))=x(q),\qquad
                    R(q)=F_q(x(q),w(q)).
 \tag{2}
$$
这里该稿低段选在低侧恒等式内即可。也可沿用更大的低段，因为 $a(v)\ge16/v$，在 $q\to10,\ R\le16+\varepsilon(10-q)^2$ 的条件下，低接触只能趋向二。极小点唯一使 (2) 决定了整份低高接触点。于是 (1) 前两行成立。高段再缩小，使其上角指数严格低于[非四体总差的指数 (1)](production.md)，得到末行。

## 两侧的曲率与角速度

下面记录积分渐近所需的等式。对任一根侧 $i=\ell,h$，分别记
$$
    T_\ell=T,\quad T_h=U,\qquad
    v_\ell=x(q),\quad v_h=w(q),\qquad
    R_i(v,q)=F_q(v,T_i(v)).
$$
在相应的两小闭段上 $R_i$ 都有唯一的非退化内极小 $v_i$，两最小值相同。令 $\tau(v,z,q)$ 为 $F_q(v,\tau)=z$ 的小支实根，$X=v+\tau$。定义
$$
  \begin{aligned}
        \beta(v,z,q)&=\operatorname{arcosh}\left(1+\frac{2\tau(v,z,q)}{v-1}\right),
         & b_i(v)&=\operatorname{arcosh}\left(1+\frac{2T_i(v)}{v-1}\right),\\
        B_i&=\partial_z\beta(v_i,R(q),q),&
         K_i&=\tfrac12\partial_v^2 R_i(v_i,q),\\
        D_i&=v_i+2\varepsilon(x+w-q),&
         r&=-T'(x)=4/(x-1)^2 .
  \end{aligned}
$$
于是
$$
 \boxed{\begin{gathered}
      D_h/D_\ell=r,\qquad K_h=K_\ell/r^2,\qquad
      B_i=\frac1{D_i\sqrt{T_i(v_i)(x+w-1)}} ,
      \qquad B_\ell/B_h=r\sqrt{x/w},\\
      X_v(v_i,R(q),q)=\frac{v_i-T_i(v_i)}{D_i},
      \qquad -X_v(v_\ell,R(q),q)/X_v(v_h,R(q),q)=r .
       \end{gathered}}
 \tag{3}
$$
第一等式由 $0=\partial_x R_\ell=D_h+D_\ell T'(x)$，第二个由 $R_\ell(x,q)=R_h(T(x),q)$ 在极小点两次求导。余下由隐函数求导。特别 $b_\ell(v)=2\alpha(v)$，$b_h(v)$ 为 (1) 末行。取 $h>0$ 充分小、$q$ 在较小紧段，在每一侧的固定小区间有
$$
 \begin{aligned}
       b_i(v)-\beta(v,R(q)-h,q)
        &=B_i\big(h+K_i(v-v_i)^2\big)\\
        &\quad+O\big(h^2+h|v-v_i|+|v-v_i|^3\big)
                         \asymp h+(v-v_i)^2 .
 \end{aligned}
 \tag{4}
$$
其中 $B_i,K_i$ 是依赖 $q$ 的正量。式 (4) 用 $b_i(v)=\beta(v,R_i(v,q),q)$，保留真实的非线性余项。
