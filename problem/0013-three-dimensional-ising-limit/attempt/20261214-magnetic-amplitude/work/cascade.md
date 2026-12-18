# 二次慢流逐层给出磁振幅中的对数幂

只看[三点归一 (7)–(8)](layer.md)中的 $\ell=3$ 慢支，沿用[磁增益 (1)](step.md)、[方向 (1)](tangent.md)及其候选前件。此支等价于 $n^4(\log n)^4 S_D(n)$ 有正有限极限。本页对[第二个对数](angle.md)给出任意重数的递推。一个充分条件是逐次选中的球面临界方向都没有负 Hessian 方向。不要求临界点孤立或 Morse–Bott。另有[一个零方向](saddle.md)和[三维全分类](triplet.md)处理部分鞍点。

## 只需同一个三次型

令 $\tau=\log B$，$E_1=E$，取三次齐次多项式和线性泛函
$$
       P(x)=-\tfrac{2\pi\tau}3 C(x,x,x),\qquad
                    l(x)=4\pi\tau c(x).
$$
在第 $i$ 层，写 $P_i=P|_{E_i}$。取实际方向 $u_i\in E_i$，满足
$$
      |u_i|=1,\quad P_i(u_i)>0,\quad
      \nabla P_i(u_i)=3P_i(u_i)u_i,\qquad
            v_i=\frac{u_i}{3P_i(u_i)} .
$$
梯度和 Hessian 始终只在当前子空间内取。下一层只留
$$
 \boxed{\displaystyle
     E_{i+1}=\ker H_i,\qquad H_i=D^2 P_i(v_i)-I,\qquad
     \beta_i=l(v_i)=-\frac{2c(u_i)}{C(u_i,u_i,u_i)} .}             \tag{1}
$$
$H_i v_i=v_i$，故各方向正交，维数严格下降。下文说明实际方向怎样产生。在每个到达的层，若 $H_i$ 可逆就结束。若不可逆而 $H_i\ge0$，则或者结束，或者下一层仍有上述方向。**若在结束前每一步都满足这两种条件之一**，则对 $L_j$ 表示连续取 $j$ 次自然对数，存在 $1\le k\le\dim E$ 及 $0<A<\infty$，
$$
  \boxed{\displaystyle
        Z_R=A R^{-\Delta}
                   \prod_{i=1}^k (L_i R)^{\beta_i}(1+o(1)).}        \tag{2}
$$
所以纯幂恰好要求 $c$ 消去这串方向。首比值为零时仍可检查下一项。只在 $E_i$ 上约束第二导数，先前剔除的方向不再参加。$H_i\ge0$ 等价于 $P_i$ 在单位球面上于 $u_i$ 的 Hessian 非负，因在切平面上两者只差正倍数。**尚不知实际三点型或所走方向满足这些要求。** 若对每个可能的 $E_i,u_i$ 都有 $c(u_i)=0$ 且退化处都满足条件，就不必知道实际方向。

## 从原格得到第一层

取 $R_j=R_0 B^j$，$A_R=R^\Delta Z_R$。由[有限阶归约 (2)、(10)](jet.md)和 $\ell=3$ 的方向与速度，
$$
 \begin{aligned}
     x_j&=j^{-1}(v_1+o(1)),&
     x_{j+1}-x_j&=-\nabla P(x_j)+O(j^{-3}),\\
     \log A_{R_n}&=c_*+\sum_{j<n} l(x_j)+o(1).
 \end{aligned}
$$
在大整数间用一次插值 $x(t)$，令 $s=\log t$，$z(s)=t x(t)$。差商和两端的负梯度相差 $O(j^{-3})$，一次积分与求和只差一项有极限的误差。因此几乎处处有
$$
    z\to v_1,\qquad z'=z-\nabla P_1(z)+O(e^{-s}),\qquad
    \log A_{R_n}=c'_*
                  +\int^{\log n} l(z(s))\,ds+o(1).                 \tag{3}
$$
不定下限均取充分大的固定数，其变动吸收到常数。

## 一层中的指数项与零方向

写 $P_i$ 为 $Q$、$v_i$ 为 $v$、$H_i$ 为 $H$。设局部绝对连续的 $z(s)\to v$ 满足 (3) 中的方程，误差允许 $O(e^{-a s})$，$a>0$。在 $v$ 附近令 $z=v+x+w$，$x\in W=\ker H$，$w\in V=W^\perp$。势 $\Phi=Q-|z|^2/2$ 的增量正好是
$$
        \tfrac12 w^\top H w+Q(x+w).
$$
即使 $H$ 有负方向，亦有以下二择。
* $|x|+|w|$ 指数小。这时积分减 $l(v)s$ 后有极限。
* $r=|x|>0$ 最终成立，$|\dot x|=O(r^2)$，$e^{-a s}=o(r^N)$ 对每个 $N$ 成立，且
$$
                 w=-H_V^{-1}\Pi_V\nabla Q(x)+O(r^3).              \tag{4}
$$
其中 $H_V=H|_V$。特别 $H$ 可逆时只有第一种。

证明二择。设 $H_V$ 的绝对谱下界为 $b>0$，取 $0<4\delta<\min(b,a)$。从充分大的 $s_0$ 开始，$d=|x|+|w|\le\eta$。正谱向前、负谱向后作常数变易，得
$$
   |w(s)|\le C e^{-2\delta(s-s_0)}
          +C\int_{s_0}^\infty e^{-b|s-u|}d(u)^2du,\qquad
        |x'(s)|\le C(d(s)^2+e^{-a s}) .
$$
令 $M(s)=\sup_{u\ge s_0}e^{-\delta|s-u|}d(u)$。对第一式取加权上确界，第二式从 $s$ 积至 $u$ 再取上确界，右边之和至多
$|x(s)|+C e^{-\delta(s-s_0)}+C_\delta\eta M(s)$。吸收末项，回到第一式用 $2\delta<b$ 即得 $|w|+|x'|\le C(r^2+e^{-\delta s})$，常数允许依赖 $s_0$。若晚时总在 $r\le e^{-\delta s/3}$ 内就指数小，否则越出后不能再回去，因为界面收缩速度大于邻近的 $|r'|$。在外 $|x'|=O(r^2)$，故 $r\gtrsim1/s$ 且 $(\log r)'\to0$。在 $w$ 的方程中扣掉 (4) 的二次项，其导数 $O(r^3)$，剩余驱动也是 $O(r^3)$。用同一指数核卷积及 $r(u)/r(s)\le C_\epsilon e^{\epsilon|u-s|}$ 得 (4)。

## 非负 Hessian 排除更慢的角衰减

现在 $W\ne0$，$H_V>0$，走第二支。以 $\xi=x/r$、$h=Q|_{\mathbb S(W)}$，对势的增量代入 (4)，得到
$$
 \Phi(z)-\Phi(v)
   =r^3h(\xi)-\tfrac{r^4}2
          \langle\Pi_V\nabla Q(\xi),H_V^{-1}\Pi_V\nabla Q(\xi)\rangle
                                            +O(r^5).               \tag{5}
$$
四次系数有**统一严格负上界**。因为 $v\in V$ 且
$2\langle v,\nabla Q(\xi)\rangle=D^2Q(v)[\xi,\xi]=1$。
沿实际解 $\Phi'\le-\tfrac12|\nabla\Phi|^2+C e^{-2as}$，从 $s$ 积到无穷，(5) 给 $h(\xi)\ge c r$。

以 $d\theta=r\,ds$ 换时间，因 $r\gtrsim1/s$，$\theta\to\infty$。由 (4)，
$$
      \frac{d\xi}{d\theta}=-\nabla_S h(\xi)+O(r),\qquad
      \frac{d\log r}{d\theta}=-3h(\xi)+O(r).                      \tag{6}
$$
若 $W$ 是一维，$h$ 取有限个值且晚时严格正。一般地，在充分小正值域 $|\nabla_S h|\ge c h^\alpha$，$1/2\le\alpha<1$，由实解析梯度不等式及球面紧性。由于 $r\le C h$，此域有 $dh/d\theta\le-c'h^{2\alpha}$。一旦进入便不能再越出，且 $\int h\,d\theta<\infty$。连同 $\int r\,d\theta<\infty$，与 (6) 第二式中 $\log r\to-\infty$ 矛盾。

故 $h$ 晚时有正常下界，(6) 使 $r$ 关于 $\theta$ 指数小。于是 $\xi$ 收敛到球面临界点 $u_{i+1}$。具体地，$h$ 加一项充分大的衰减指数后递减，极限为 $h_*$，令差为 $E$。可取
$-E'\ge c(|\nabla_S h|^2+e^{-b'\theta})$ 且
$E^\alpha\le C(|\nabla_S h|+e^{-b'\theta/2})$，后一式对聚点集用同一梯度不等式。这里聚点均临界，因为梯度平方可积且梯度沿有界速度曲线一致连续。对 $E^{1-\alpha}$ 求导便得方向的总变差有限。由 $d(1/r)/ds=3h+O(r)$，
$$
             s x(s)\to v_{i+1}=u_{i+1}/(3h_*).
$$
特别 $w=O(s^{-2})$ 可积。取 $z_{\rm new}(\log s)=s x(s)$，由 $x'=-\nabla P_{i+1}(x)+O(r^3)$ 得
$$
  \frac{d z_{\rm new}}{d\log s}
        =z_{\rm new}-\nabla P_{i+1}(z_{\rm new})+O(1/s),\qquad
  \int^s l(z)\,du=l(v)s+\int^{\log s}l(z_{\rm new})\,dv'+c_0+o(1).
$$
最后的积分变量 $v'$ 指新时间。如此逐层应用，(3) 的上端依次为 $\log n,\log\log n,\ldots$。换回 $R_n$ 时第一项只多一个常数及 $o(1)$，其余只多 $o(1)$。正紧倍率一致性恢复全部 $R$，即 (2)。
