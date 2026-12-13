# 截顶磁荷的任意删量损失，适用于恰根及整格

Lacia，ising-max-09。候选。接[宿主内对数差 (1)](terminal.md)、[删除 (1)–(6)](delete.md)（ab175b3d）、[平均 (3)](average.md)（fa576d9b）、04 [单调权](../../20261211-scale-information/contact/budget.md)（4daceb07）、[局部权 (1)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）和[局部增量 (1)](../../20261211-scale-information/contact/load.md)（f2c24132）。此处直接在实际端点的正规化导数上取可用的部分，不先比较未截顶的磁荷损失。

## 主式

题定实际切线及其正倍数。$0\le b\le v$ 为有界体窗，$v$ 支于一枚半宽 $R$ 的立方 $D$，$F(v)\le1$。记
$$
        p_R(w)=\frac{\arctan(g_R J(w))}{g_R},\qquad
         M_y(w)=D_y p_R(w)=\frac{h_y(w)}{1+g_R^2 J(w)^2}.
$$
这里 $M_y$ 表正规化导数，恰根用 04 局部权 (1) 的同一延拓。$p_R$ 也可换成 $\psi(g_R J)/g_R$，因两种导数可比且适用于每一份中间表。对任一 $0\le a\le b$ 及 $s=2^{-j}R,\ j\ge0$，记
$$
 \begin{gathered}
        \tau_s(x)=\min\{1,g_s J(v|_{Q_s(x)})\},\\
        V(v,a;R)=g_R D_a p_R(v)+
            \sup_{x\in D}\sum_{s\le R}^{\rm dyad}
                    \tau_s(x)\, g_s\int_{Q_s(x)} L_s(y;v)\,da(y).
 \end{gathered}
$$
则有
$$
 \boxed{\qquad p_R(v)-p_R(v-b)
       \asymp\sup_{\substack{0\le a\le b\\ V(v,a;R)\le1}}
                                      D_a p_R(v) .
        \qquad}                                                    \tag{1}
$$
最外项 $g_R D_a p_R(v)$ 可用将求和延长至 $4R$ 的形式代替，门槛允许改变固定倍。外档与最外项的比较见下节。下文主式始终保留最外项。$V$ 对 $a$ 正一次齐次，故其上盖取任意固定正常数均只改比较常数。可以要求 $a$ 与 $b$ 同一整格常值，只须 $b$ 格常值且 $v$ 是一份同格首根倒数不超过一的非负表的下表。

## 上盖可取读数

若 $V(v,a;R)\le1$，在 $w=v-t a,\ 0\le t\le1$ 上，取任一点 $x\in D$。由宿主内对数差 (1)，
$$
        \log\frac{M_x(v)}{M_x(w)}
                \lesssim 1+\sum_{s\le R}\tau_s(x)
                    [\arctan T_s(v)-\arctan T_s(w)] .
$$
这里 $M_x\asymp L_{4R}(x)$，最外只差有界个档。若左端负，用同一带加法常数的上盖理解。对每项沿 $a$ 积分，正规化导数在旧表处最大至固定倍。故该和至多 $C V(v,a;R)$，与路径稿 (2) 前的夹比相同。由此 $M_x(w)\gtrsim M_x(v)$，沿 $a$ 积分给
$$
                    D_a p_R(v)\lesssim p_R(v)-p_R(v-a)
                          \le p_R(v)-p_R(v-b) .
$$
论证实已不需要 $V$ 的最外项，因为 $R$ 以上固定几档的角损失各自有上盖。因此只要求和项有界，便有 $g_R D_a p_R(v)\lesssim1$，包括小荷。反向若加最外项，$R$ 以上有界个档按 $M_y(v)\asymp L_s(y;v)$（$s\asymp R,\ y\in D$）支付。得到上述可替换性。

## 按树分配一份试验

取边长 $4R$ 的同心顶胞 $P_0$。$P$ 表树上一枚边长 $s$ 的胞，$P^+=16P$。采用[删量路径 (2)](path.md)的
$$
 \begin{aligned}
    v_t&=v-tb,\qquad
    \tau_P=\min(1,g_s J(v|_{P^+})),\\
    U_P(t)&=\tau_P\,[\arctan(g_s J(v|_{P^+}))
                          -\arctan(g_s J(v_t|_{P^+}))] .
 \end{aligned}
$$
现在改用
$$
      \ell_P(t)=g_s\sup_{y\in P}M_y(v_t)^{-1},\qquad
      m_t(P)=\int_P M_y(v_t)\,db(y).
$$
当 $y\in P\subset P_0$，对任一 $w\le v$ 有
$$
               M_y(w)\, \sup_{P} M_\cdot(w)^{-1}
                             \asymp L_s(y;w).                     \tag{2}
$$
在严格根前，正规化的全局分母在左侧消去，用局部权的同盒比及一枚低局部权点即可。退步至恰根保持。任意 $P$ 的所有祖先共同满足
$$
 \boxed{\begin{aligned}
   & c_0\sum_{P\subsetneq B\subseteq P_0} U_B(t)
                   \le C_0+\log\frac{M_y(v)}{M_y(v_t)}
                                          &&(y\in P),\\
   & U_P(t)\lesssim\tau_P^2,\qquad
            U_P'(t)\gtrsim\tau_P\ell_P(t)m_t(P).
 \end{aligned}}                                                    \tag{3}
$$
首行按路径稿 (2) 的包含比较，取以 $y$ 为心的 $128R$ 为宿主。$M_y$ 与这个半宽的局部权可比，应用宿主内对数差。第二行在 $P^+$ 内只积 $b|_P$，用 (2) 及包含单调。固定行若一份限制表在起点恰根，使用光滑延拓；若该表未改动则导数零。最外的 $t$ 参数仍在 $[0,1]$。

按删除稿 (3)–(5)，取 $A_P=c_0\sum_{P\subsetneq B}U_B$ 与
$$
      \beta_P=\int_0^1 e^{A_P(t)}m_t(P)\,dt,\qquad \ell_P=\ell_P(0).
$$
与原证明相比，改动仅为
$$
    \beta_{P_0}=p_R(v)-p_R(v-b),\qquad
    \beta_P\le e^{C_0}\int_P M_y(v)\,db(y),\qquad
            \ell_P(t)\ge e^{-C_0} e^{A_P(t)}\ell_P .
$$
常数 $e^{C_0}$ 只用一次，八子权之和减母权仍至少为 $c\tau_P\ell_P\beta_P^2$，因为指数恰好相差同一份 $c_0U_P$。由此分到测度 $\lambda\le e^{C_0}M(v)b$，总量 $\beta_{P_0}$，满足每一条分支
$$
           \sum_{P\ni x}\tau_P\ell_P\lambda(P)\lesssim1.
                                                                    \tag{4}
$$

## 越过网面及整格

这里可直接对以每个 $x$ 为心的球求和。实际只需证明在 $\lambda$ 的固定比例部分上点态有界，再向其余点传递。在 $x\in D$ 考虑
$$
        V_*(x)=\sum_{s\le R}\tau_s(x)
            \left(g_s\sup_{Q_s(x)}M_\cdot(v)^{-1}\right)
                                   \lambda(Q_s(x)).
$$
则 $\int V_*\,d\lambda\lesssim|\lambda|$。确实按 $x$ 所在的同档 $P$ 和触球的各相邻胞 $B$ 求和。每对的系数分别由 $C\tau_P\ell_P$ 和 $C\tau_B\ell_B$ 上盖，两份 $\tau$ 都用十六倍盒，相邻 $\ell$ 用 (2) 或平均 (3)。乘上的 $\lambda(P)\lambda(B)$ 以两平方的一半之和上盖，即可用 (4) 的积分。舍掉 $V_*$ 大于固定常数的部分，保留至少一半质量得 $\lambda'$。对任一点 $x\in D$ 和任一有限层段，取该段上以 $x$ 为心含有正 $\lambda'$ 质量的最小球，在其中取一个保留点。向上各层球均在该点的两倍球内，$\tau_s$ 和上确界也可向上换档，故以 $\lambda'$ 计算的 $V_*$ 在 $x$ 有统一上盖。顶端只须 $g_R|\lambda'|\lesssim1$，因为 $V_*$ 的上确界因子在 $s\asymp R$ 处由 (2) 的低局部权点控制。若该段无有量球则无需估计。

用 (2) 的球版，取 $a=c\lambda'/M(v)$，$c$ 充分小，即有 $a\le b,\ V(v,a;R)\le1$，证明 (1) 另一向。整格限制按删除稿末节，在每格将 $a$ 按体积平均。式 (2) 保证同格 $M_y$ 可比，因格宽以下的小盒局部权有界。小档以格内密度支付，大档向上移固定倍，必要时再缩小统一常数。非空 $b$ 时格宽至多 $2R$。从而上述量级仍然可取。
