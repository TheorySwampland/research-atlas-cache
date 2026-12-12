# 可变层距下两份非负代价与一条有号应力

ising-04，Lacia。采用 [单轴压强](axis.md) 的题定三维最近邻单位耦合精确临界零场自由态、切线 $X$ 与候选输入，沿 $t$ 轴记 $x\in\mathbb R^2$。另用 [直管实场比较 (4)–(6)](source.md) 的上游。以下为逐切线的有号窗比较，可连续变动长度尺度，不要求两条切线间有耦合。

## 非线性估计

记 $\Lambda(f)=\log E e^{X(f)}$。给定任意实 $f\in C_c^\infty(\mathbb R^3)$，写
$$
       m=\Lambda'(f),\qquad C=\Lambda''(f),\qquad
       S=\langle m,f\rangle-\Lambda(f).
$$
$m,C$ 为实场倾斜后的均值和协方差，$S$ 是倾斜的相对熵。允许光滑递增微分同胚 $\phi$，$r=\phi'$ 有正下界和有限上界，先要求 $r$ 在无穷远为一。把任意实光滑紧支窗 $g$ 保质量地推前，
$$
                 (T_\phi g)(x,\phi(t))=g(x,t)/r(t).
$$
存在**固定的**有限非负测度 $A,B$，只依 $X,f$ 及轴，满足
$$
 \boxed{\begin{aligned}
   &(A+B)(\mathbb R)\le S,\\
   &\Lambda(T_\phi g)\ \ge\
       \Lambda(f)+\langle m,g-f\rangle
              -\int (r-1)\,dA-\int (r^{-1}-1)\,dB .
 \end{aligned}}                                                     \tag{1}
$$
尤其平均剖面 $m(x,t)$ 搬到 $\phi(t)$ 后的凸共轭代价，从 $S$ 至多增加右边两份带符号积分的和。对每个 $g$ 可在支撑外截去时钟改动，按支配收敛，故无须 $r$ 最终为一。

有号差 $A-B$ 由压强的一阶资料完全确定，
$$
 \begin{aligned}
     &A-B=H(t)\,dt,\qquad H'=\int_{\mathbb R^2} f(x,t)\,\partial_t m(x,t)\,dx,\\
     &\int_{\mathbb R}|H(t)|\,dt\le S,\quad
                 H=0\ \text{于 }f\text{ 的时间包络外}.
 \end{aligned}                                                       \tag{2}
$$
导数按分布理解，不需要 $m$ 有经典导数。对任意实光滑 $V$，其导数有界且最终常数，记
$$
  \|w\|_{C^{-1}}^2
      =\sup_{h\in C_c^\infty(\mathbb R^3;\mathbb R)}
                      \{2\langle w,h\rangle-C(h,h)\}.
$$
则
$$
   \boxed{\quad
      \|V\partial_t m\|_{C^{-1}}^2
          \le \langle\partial_t m,V^2\partial_t f\rangle
                                     +2\int (V')^2\,dB .
         \quad}                                                     \tag{3}
$$
此处 $C$ 未必有处处定义的逆。由平移协变 $\partial_t m=C\partial_t f$。故 $V$ 为常数时是等号。

## 时钟变换

用 [有限链公式 (2)](axis.md) 的最优路径，先取 $f$ 为有界的时变势，$\alpha=1$。将时间区间取得足够大，包含所比较的全部势。在拉长后的时间 $\phi(t)$ 仍用原来时刻 $t$ 的同一个边缘 $\rho(t)$。应用带 $g$ 的下界试验，势项为 $\int\langle g,\rho\rangle\,dt$，端点项不变，单位旧时间的代价改作
$$
               r I(\rho)+r J(\rho,\dot\rho/r).
$$
令 $j(\alpha)=J(\rho,\alpha\dot\rho)$，$K=j'(1)-j(1)$。凸性及 $j(0)=0$ 给 $K\ge0$，[速度平方凹性 (3)](axis.md) 给 $K\le j(1)$。用 $\alpha^2=1$ 处切线上盖，
$$
 r I+r j(1/r)\le
   r\left(I+\frac{j(1)-K}{2}\right)
              +\frac{1}{r}\,\frac{j(1)+K}{2}.
$$
取两个括号内的非负密度为 $dA/dt,dB/dt$。它们之和积分恰是 $S$ 扣去非负端点代价，因为最优边缘路径给压强的一阶导数。后一点也由 (2) 式变分直接得出，在最优点对势作任意实方向的双侧微扰即可。于是得有限链的 (1)。

对有限多份 $(\phi,g)$ 同时使用 [半群逼近](axis.md#到一般平稳可逆过程)。把各原势写成实磁读数，先分片再截幅。管中的推前势用这一截幅势除以 $r(t)$，无须在推前后再次截幅。有限项的对数指数矩与其导数在极限中收敛，逐点收敛和凸性也足以传导数，因为目标有双侧导数。测度在单点紧化的实线上取弱子列，允许丢弃无穷处质量。故任意有限多个 (1) 可取同一对 $A,B$。所有总质量至多 $S$ 的非负测度对在单点紧化上弱紧，$r-1,r^{-1}-1$ 最初都紧支，因而有限交性质给同一份 (1)。最后丢弃无穷处质量。

## 导数

取 $\phi(t)=t+\epsilon V(t)$，$g=f+\epsilon h$，在体窗空间有
$$
   T_\phi g=f+\epsilon[h-\partial_t(Vf)]
                 +\tfrac12\epsilon^2[\partial_t^2(V^2 f)-2\partial_t(Vh)]
                 +O(\epsilon^3).
$$
可由与测试函数配对后将测试复合 $\phi$ 得到，光滑逆换元给每个固定半范数的余项。沿双侧比较 (1) 得
$$
                  \langle\partial_t m,V f\rangle=-\int V'\,d(A-B).
$$
所以 $(A-B)'$ 如 (2)。右边是光滑紧支系数乘分布导数。更具体地，$t\mapsto E[X_t(f(\cdot,t))e^{X(f)}]/E e^{X(f)}$ 与把 $f(\cdot,t)$ 换为 $\partial_t f(\cdot,t)$ 的量均连续，由锐迹均方连续。故 $A-B$ 有连续密度，与上述第一项相差第二项的原函数及常数，且在时间包络外为常数。可积性使外面两段常数都为零，得 (2)。

二阶比较中写 $h=k+\partial_t(V f)$，注意
$$
    \partial_t^2(V^2 f)-2\partial_t\big(V\partial_t(V f)\big)
                                        =-\partial_t(V^2\partial_t f).
$$
于是对任意 $k$ 有
$$
   C(k,k)+2\langle V\partial_t m,k\rangle
                +\langle\partial_t m,V^2\partial_t f\rangle
                +2\int(V')^2\,dB\ \ge0.
$$
取 $-k$ 的上确界得 (3)。特别取 $V=t$。由 (2) 得 $\int H=\langle m,\partial_t(tf)\rangle$，所以
$$
  \begin{aligned}
   \|t\partial_t m\|_{C^{-1}}^2
      &\le -\langle m,\partial_t(t^2\partial_t f)\rangle
                       +S-\int H\\
      &=-\Lambda(f)-\langle m,[(t\partial_t)^2+2t\partial_t]f\rangle .
  \end{aligned}                                                     \tag{4}
$$
也可把 [单轴联合凸性 (1)](axis.md) 的 Hessian 对源坐标优化得到 (4)。

## 静态下界

对实横窗 $u\in C_c^\infty(\mathbb R^2)$ 记
$$
       p(u)=\lim_{L\to\infty} L^{-1}
             \log E\exp\left(\int_0^L X_t(u)\,dt\right).
$$
存在性只需 [实管稿 (4)–(6)](source.md) 的分段交叉和证明，把各层改成同一实窗，无相位误差。由该稿对真实切线的同一证明，$p$ 在每个固定横支撑的上确界范数下局部 Lipschitz。则 (1) 中的 $A$ 自动满足
$$
 \boxed{\quad
       \int w(t)\big[\langle m_t,g_t\rangle-p(g_t)\big]dt
                                       \le\int w(t)\,dA(t).
         \quad}                                                     \tag{5}
$$
这里 $m_t$ 是上述真实面倾斜均值，$w\ge0$ 光滑紧支，$g$ 为任意光滑紧支体窗。

取 $r=1+Lw$，(1) 中用 $rg$ 代替 $g$，使推前后势在时刻 $\phi(t)$ 恰为 $g_t$。两侧除以 $L$。左侧的极限等于 $\int w(t)p(g_t)\,dt$。确实，先在旧时间分有限段，以常值横窗逼近 $g_t$。新时间总长为 $O(1+L)$，由 [实管 (4)](source.md) 中时间差的可积上盖，换窗每长度误差至多常数乘一致误差。每一对不同段的交叉配分误差除以 $L$ 趋零，因为其和至多常数乘
$$
         L^{-1}\int_0^{O(1+L)} t(1+t)^{-2a}dt=o(1),\qquad 2a>1 .
$$
每一旧段 $I$ 的新长为 $|I|+L\int_I w$，故分别用 $p$ 定义并去掉分片即可。右侧 $B$ 项有界而被 $L$ 除去，其余项给 (5)。

在横窗的可数稠密族中逐个用 (5)，得到 $dA/dt$ 的几乎处处下界 $\sup_u(\langle m_t,u\rangle-p(u))$，其中 $dA/dt$ 只取绝对连续部分。结合 $2A=A+B+H\,dt$ 得
$$
           2\int \sup_u(\langle m_t,u\rangle-p(u))\,dt
                                     \le S+\int H(t)\,dt.          \tag{6}
$$
这一方向对任意有号源成立。$A,B$ 依轴而变，(1) 尚未给出三轴的联合代价预算。
