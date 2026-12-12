# 内外磁响应的相对乘法

沿用[任意递增内读数 (1)](message.md)及 t13v [有序投影 (1)](../../20261211-ising-kac-fold/extremal/order.md)的候选输入。这里允许内盒非常强地屏蔽原点。乘法的误差与两侧传递系数的**乘积**成比例。t13v [内外两组 (4)](../../20261211-ising-kac-fold/extremal/screen.md#内外两组的乘法)的加性估计还允许未假定关联的任意内权。

## 任意有序外记录

取 $U,F,\beta$ 为[内读数稿](message.md#结论)的权、递增读数及其磁荷。$U,F$ 只读 $Q_R$。在 $Q_T^\circ$ 内仍为原临界格，$T\gg R$。允许在 $\partial Q_T$ 及外侧加任意共同有号实场 $v$、硬钉或其它铁磁键。在更外侧取两张有序的附加记录，或用两组有序的外场。只在加内权 $U$ 以前要求两种外部操作使 $\partial Q_T$ 记录律有序。以 $\Delta$ 表高侧减低侧，$E_v$ 不含内权，$E_{U,v}$ 含内权再归一。则
$$
       \boxed{\quad
        \Delta E_{U,v} F
             =\beta\,[1+O((R/T)^\eta)]\,\Delta E_v\sigma_0 .
        \quad}
 \tag{1}
$$
即使 $\Delta E_v\sigma_0$、$\beta$ 同时任意小，统一误差也不变。若其中之一为零，则左边为零。

写 $m=E[UF]$，$H=U(F-m)$，$EU=1$。先将 $H$ 投到 $\partial Q_{3R}$。由[相对外壳上盖](message.md)，投影的一次范数至多 $C g_R\beta$。磁荷仍为 $\beta$，在任意给定 $\partial Q_T$ 记录的期望下亦可精确替代。于是对外记录有序耦合中的每一对使用有序投影，得
$$
 \begin{aligned}
   \Delta E_v H
      &=\beta[1+O((R/T)^\delta)]\,\Delta E_v \sigma_0,\\
   |\Delta E_v U|&\le C g_R^{-1}\Delta E_v\sigma_0 .
 \end{aligned}
$$
第二项用 $EU=1$ 和磁荷局部上盖。另有两端各自的
$$
               |E_vH|\le C g_T\beta,\qquad
                  E_vU=1+O(g_T/g_R),
$$
由[有号投影](../../20261211-tangent-uniqueness/higher/signed.md)先给定外记录得到。因为 $E_{U,v} F=m+E_vH/E_vU$，求商作差并用 $g_T/g_R\lesssim (R/T)^a$，即得 (1)。

## 截断二点与重复放置

$J$ 为只读 $\partial Q_T$ 及外部的递增函数，假设未加 $U$ 时整体律正关联。例如 $v$ 为任意有号实场。则
$$
       \operatorname{Cov}_{U,v}(F,J)
        =\beta [1+O((R/T)^\eta)]\operatorname{Cov}_v(\sigma_0,J).
 \tag{2}
$$
的确有序投影可先在每张 $\partial Q_T$ 的记录下作，与 $J$ 用一次 FKG 给出 $\operatorname{Cov}_v(H,J)$ 的相对主项和 $|\operatorname{Cov}_v(U,J)|$ 的上界。将
$$
       \operatorname{Cov}_{U,v}(F,J)
          =\frac{\operatorname{Cov}_v(H,J)}{E_vU}
              -\frac{E_vH\operatorname{Cov}_v(U,J)}{(E_v U)^2}
$$
代入即得。这里 $J$ 可以有任意符号，先取有限读数即可。

对原格取任意有号实场 $u,v$ 分别支在 $Q_R$ 内与 $Q_T^\circ$ 外，均为有限支撑，可含硬钉。置
$$
                  b(u)=\lim_{|y|\to\infty}
                              \frac{\Gamma_u(0,y)}{G(0,y)} .
$$
取 $F=\sigma_0,\ J=\sigma_y$，内权为 $u$ 的归一权。由 (2) 得
$$
         \boxed{\quad b(u+v)=b(u)b(v)[1+O((R/T)^\eta)] .\quad}
 \tag{3}
$$
常数不受两份场的强度、形状、符号数和 $b$ 的大小影响。取 $b=0$ 时按零解释。若有任意有限份有号场 $u_i$ 按从内到外放置，支撑在 $Q_{R_i}\setminus Q_{T_i}^\circ$，$T_{i+1}\gg R_i$，且每份 $b(u_i)>0$，则
$$
      \left|\log b\!\left(\sum_{i=1}^m u_i\right)
                        -\sum_{i=1}^m \log b(u_i)\right|
              \le C\sum_{i<m}(R_i/T_{i+1})^\eta .
 \tag{4}
$$
允许最内一份占据整个 $Q_{R_1}$。只须各相对误差统一不超过一半。使得总误差可和时不需逐级估计之前得到的乘积有多小。

## 远隔两盒各作任意内权

取两盒中心 $x,y$，距离 $d\gg R$，半径均不超过 $R$。每盒各有非负归一权 $U_i$，两份单独内边际各正关联。各取一枚递增函数 $F_i$，定义 $m_i=E U_i F_i$、$H_i=U_i(F_i-m_i)$、$\beta_i=\ell(H_i)$。两盒同时加权后有
$$
     \boxed{\quad
         \operatorname{Cov}_{U_1 U_2}(F_1,F_2)
            =\beta_1\beta_2 G(x,y)[1+O((R/d)^\eta)] .
           \quad}
 \tag{5}
$$
这里甚至不必要求两盒同时加权后的整体正关联。

将 $H_i$ 各先投到自己的 $3R$ 外壳。再在各自半宽 $\lfloor d/5\rfloor$ 的缓冲面上投影，写 $\widehat H_i$ 为结果，$P_i$ 为相应中心自旋的第二次预测。由第一份投影的 (1) 上盖和有号首项，
$$
        \widehat H_i=\beta_i P_i
              +O_\infty\big(\beta_i g_d(R/d)^\delta\big),
                     \qquad \|P_i\|_\infty\le C g_d .
$$
同时 $\widehat U_i=1+O_\infty(g_d/g_R)$。给定两面，内部相互独立，故投影保持跨盒配对。用 $E P_1P_2=G(x,y)$，
$$
 \begin{aligned}
     E H_1H_2&=\beta_1\beta_2
                      [G(x,y)+O(g_d^2(R/d)^\delta)],\\
     |E H_i U_{3-i}|&\le C\beta_i g_d^2/g_R,\qquad
     E U_1 U_2=1+O((g_d/g_R)^2).
 \end{aligned}
$$
代入同时重权后的协方差公式得 (5)。这个比较是对各自单独重权时的磁响应取乘积。未将两层自旋本身取为不同格距下的独立副本，也不表示已知不同格距的两个 $\beta_i$ 相同。
