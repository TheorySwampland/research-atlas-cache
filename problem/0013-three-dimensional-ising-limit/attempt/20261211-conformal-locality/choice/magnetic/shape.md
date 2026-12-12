# 连接磁四点对四面体每条边严格递减

取任一方差归一的实际磁切线 $X$，记分离磁核 $S_2,S_4$。对四枚非共面点 $x,y,u,v$ 写

$$
 \begin{aligned}
   C(x,y;u,v)&=S_4(x,y,u,v)-S_2(x,y)S_2(u,v),\\
   U(x,y,u,v)&=-\kappa_4(X(x),X(y),X(u),X(v))\\
              &=S_2(x,u)S_2(y,v)+S_2(x,v)S_2(y,u)-C(x,y;u,v).
 \end{aligned}
$$

此处 $U$ 没有另除以二。六条边长在非退化四面体处给出开坐标。由实际切线的欧氏不变性，核都是这些边长的实解析函数。若只变 $r=|x-y|$，固定其余五边，则

$$
      \boxed{\qquad
        0<\partial_r C(x,y;u,v)
            =-\partial_r U(x,y,u,v)
            \le - S_2'(r)S_2(u,v).
             \qquad}                                               \tag{1}
$$

因端点可任意置换，$U$ 对每一条边都有严格负偏导。在任一非共面紧构形族上，第一项有与切线选择无关的正下界。结论不要求尺度协变。使用[有号镜面扰动](strict.md)的全部输入及[分离核的解析性](../../stress/kernel.md)。

## 镜上的两个站与一对镜像站

先取一张过格站的坐标镜，连续坐标记为 $x_1=0$，正法向 $e$，反射为 $\theta$。$u,v$ 在镜上，$y$ 在正半空间，三者两两分离。用 $G_0=X(u)X(v)$、$B_y=X(y)X(\theta y)$ 表相应的分离插入。先证明

$$
                        \operatorname{Cov}(B_y,G_0)>0 .             \tag{2}
$$

以下所有分离插入的乘积先在原格按给定切线的单位计算，即每个 $\sigma$ 乘 $u_R\asymp g_R^{-1}$，点取整并保持反射和站镜，再送 $R\to\infty$。也可先按 $g_R^{-1}$ 计算，最后按该切线上的固定正常数倍恢复。下文的 $B_z$ 表同一规则的镜磁对。

在原格，$B_y$ 是正倍数乘 $1-2\mathbf1_{\{y\in D\}}$，$D$ 为反号域。$G_0$ 在给定 $D$ 时的均值也随 $D$ 减少，故在[任意有号域场 (2)](strict.md)下两者的协方差均非负。取 $b$ 为非负光滑概率窗，支于 $\epsilon<|z-y|<2\epsilon$，$\epsilon$ 小于全部固定分离距离的充分小倍数。扰动方向为 $B=\int b(z) B_z\,dz$，格上按 $R^{-3}$ 取和。若 (2) 左边为零，则

$$
       \int b(z)\left[\operatorname{Cov}(B_y B_z,G_0)
                       - E B_y\,\operatorname{Cov}(B_z,G_0)
                \right]dz=0 .                                     \tag{3}
$$

为证，对原格 $\operatorname{Cov}_{tB}(B_y,G_0)$ 在 $t=0$ 展开，常数项趋零，正负两侧均非负，二阶导数在 $t$ 的一个固定小邻域一致有界。此界可依赖 $b$。具体地，给 $y,\theta y,u,v$ 各留互不相交且避开 $B$ 的小盒，按格尺度半径为固定倍 $R$。先投到各自盒面，得到有界代表，[严格斜率稿 (8)](strict.md)的两球重叠估计给 $B$ 的小指数矩。因而一阶导数趋零。各导数项只涉及相异的磁点，传到极限并用反设即得 (3)。

但 (3) 的第一项在 $\epsilon\downarrow0$ 时一致发散。令 $K=S_2(y,z)=S_2(\theta y,\theta z)$。将 $B_yB_z$ 中的近端两个磁对分别减去 $K$，有

$$
    \operatorname{Cov}(B_y B_z,G_0)
       =2K\operatorname{Cov}(X(y)X(z),G_0)+O(\epsilon^{2\gamma}).     \tag{4}
$$

余项按[严格斜率稿 (10)](strict.md)的中心化偶投影，在 $y,\theta y$ 附近互不相交的固定比例盒上各得 $O(\epsilon^\gamma)$，再对 $G_0$ 的两腿用固定缓冲，得到 (4)。在原格上令 $l=1\vee|y_R-z_R|_\infty\asymp\epsilon R$。由[双臂分离 (1)](../../../20261211-tangent-uniqueness/thermal/separation.md)，近端与 $u,v$ 对应的两枚远站构成的协方差乘各腿单位后，至少为

$$
                    c\,\frac{q_l}{q_R}\, P(l,R).
$$

换用 $S_2$ 记号，$K\asymp q_l/q_R$，因此 (4) 首项由[热臂下幂](../../../20261211-tangent-uniqueness/thermal/wedge.md)及磁滑动幂有一致下盖

$$
       c (q_l/q_R)^2 P(l,R)
                 \ge c' \epsilon\, q_l/q_R
                 \ge c'' \epsilon^{1-2a}\longrightarrow\infty ,
                    \qquad a>1/2 .
$$

比较先在每个固定 $\epsilon$ 的充分大原格上成立，再取分离极限。反之 (3) 的第二项在 $z\to y$ 时一致有界，因为 $y,\theta y,u,v$ 互异。故 (2) 成立。

## 一枚反号腿靠近镜面

另取 $x$ 在镜上，异于 $u,v$。写 $\mathsf T_z=(X(z)-X(\theta z))/2$ 及

$$
                  F_h(z)=\mathsf T_{x+h e}\mathsf T_z/h .
$$

对小 $h>0$，由[有号镜面比较 (3)](strict.md)，$\operatorname{Cov}_{tB}(F_h(y),G_0)\le0$ 于全部实 $t$。同时 $E_0(F_h(y)G_0)\ge0$，因为给定域标后两项独立且各自均值非负。故在零场有

$$
     0\le E(F_h(y)G_0)\le E F_h(y)\, E G_0 .
$$

有 $E F_h(y)\to c_y>0$。由下式直接求差商，
$$
        E F_h(y)=
          \frac{S_2(x+h e,y)-S_2(x-h e,y)}{2h}.
$$
故常数为 $-S_2'(|x-y|)(y-x)\cdot e/|x-y|$。$S_2'(r)<0$ 来自径向性、轴向凸性及无穷远消失。

声称当 $h\downarrow0$ 时右边严格大于左边的极限。设反之。对 $\operatorname{Cov}_{t B}(F_h(y),G_0)$ 重复上节的有号微扰。各腿先投分开缓冲，特别用[严格斜率稿 (8)](strict.md)的镜像奇投影使 $\mathsf T_{x+h e}/h$ 在固定盒外的条件均值一致有界。故二阶导数界在 $b$ 固定时与 $h$ 无关。于是

$$
        \lim_{h\downarrow0}\int b(z)
                   \operatorname{Cov}(F_h(y) B_z,G_0)\,dz
             = c_y\int b(z)\operatorname{Cov}(B_z,G_0)\,dz .         \tag{5}
$$

右端因 (2) 在 $\epsilon\downarrow0$ 时趋于严格正数。

左端与[严格斜率稿 (10)](strict.md)同样，逐点以 $F_h(y)B_z$ 的近对融合得到

$$
        \operatorname{Cov}(F_h(y)B_z,G_0)=
            -K\operatorname{Cov}(F_h(z),G_0)+O(\epsilon^\gamma).
$$

在传到连续核后，$w(z)=-\lim_{h\downarrow0}\operatorname{Cov}(F_h(z),G_0)$ 对 $y$ 附近的 $z$ 为非负实解析函数。反设 $w(y)=0$，故该处一阶导数全零，$w(z)=O(|z-y|^2)$。又 $K\le C\epsilon^{-2d}$，$d<3/4$。按先 $h\downarrow0$ 再 $\epsilon\downarrow0$ 的次序，(5) 左边趋零，矛盾。

## 只移动一条边

将任意非共面构形旋转平移，使 $x,u,v$ 在站镜极限的平面，$y$ 在正侧。沿 $e$ 移动 $x$，一阶上只有 $|x-y|$ 改变，其速度为 $-(y-x)\cdot e/|x-y|<0$。由反射对称，

$$
     \operatorname{Cov}(F_h(y),G_0)=
           \frac{C(x+h e,y;u,v)-C(x-h e,y;u,v)}{2h}.
$$

前节给它的极限严格为负，且绝对值至多 $c_y E G_0$，即 (1)。紧集上的统一性由[分离磁核及其导数的连续性](../../trace/compact.md)与全体切线紧性得到。
