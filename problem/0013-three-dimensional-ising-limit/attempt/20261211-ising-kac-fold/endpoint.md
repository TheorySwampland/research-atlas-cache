# 非负全场下截断二点的两端分解

固定三维最近邻临界自由格，令 $h_i\in[0,+\infty]$ 任意，允许硬钉和无限支撑。采用[环带稿](series.md)与[硬钉稿](wall.md)的输入及记号。特别 $b_x(h)$ 是对场的有限截断先读出站点 $x$ 的远端响应，再对全部截断取下确界。下面 $\Gamma_h$ 则始终先给整个场。固定 $x$，有
$$
 \boxed{\qquad
        \frac{\Gamma_h(x,z)}{G(x,z)}
                   =b_x(h)b_z(h)+o(1),\qquad |z|\to\infty .
 \qquad}                                                             \tag{1}
$$
余项为绝对误差，允许 $z$ 任意逼近强场或落在钉点上。没有声称两个端点同时移动而距原点远大于彼此间距时一致。若远站避开支撑如[环带稿 (2)](series.md)，左侧必趋于 $b_x(h)$。本页是候选证明，不以 C 为输入。

## 可重叠的分割

平移 $x$ 为零。若 $b_0(h)=0$，GHS 对每个固定有限截断给上盖即可。余下由[硬钉判据 (1)](wall.md)有
$$
    \sum_{j\ge0} t_j^2<\infty,\qquad
                t_j=g_{2^j} a(h_{0,j}).
$$
对非负场 $u,v,w$，先取有限支撑，定义
$$
      I(u,w)=P(u+w)-P(u)-P(w),\qquad P(u)=\log E e^{u\cdot\sigma}.
$$
记 $L(h)$ 为 $1-\Gamma_h(0,z)/G(0,z)$ 或 $1-b_y(h)$，$y$ 可任取。则
$$
       0\le L(u+v+w)-L(u+v)
                   \le L(v+w)+2I(u,w).                            \tag{2}
$$
左边用 GHS。右边为[环带稿 (5)](series.md)的同一三组压强差，双流根 $K$ 上
$A_K(u+v+w)\le A_K(u+v)+A_K(v+w)+I(u,w)$。对 $1-e^{-2A_K}$ 用乘积缺额上界即可。先用有限强度，分开的 $u,w$ 有 $I=\log E[W_uW_w]$，连续延到硬钉。后面无限的 $w$ 只用对所有有限截断一致的上界。

设 $R=|z|_\infty$。对任意固定 $A>0$，
$$
         g_R a(h|_{B_{AR}(0)})=o_A(1).                              \tag{3}
$$
由次可加，原点项至多 $g_R$，其余至多 $\sum_{2^j\le AR} (g_R/g_{2^j})t_j$。因 $t_j\to0$ 和严格滑动幂给出的几何衰减，和趋零。这里可包含在原点附近任意强的场。

## 在两个端点附近截断

固定充分小的 $\epsilon>0$。令 $T$ 是 $\{0,z\}$ 或 $\{z\}$，$D_s=\bigcup_{y\in T}B_{sR}(y)$。取 $u,v,w$ 分别为 $h$ 在 $D_{\epsilon/2}$、$D_\epsilon\setminus D_{\epsilon/2}$、$D_\epsilon^c$ 上的限制。有
$$
             I(u,w)=o_\epsilon(1),\qquad
      \sup_{y\in T} m_{v+w}(y)=o_\epsilon(g_R).                     \tag{4}
$$
下标表示固定 $\epsilon$ 再令 $R\to\infty$。在 $B_{8R}(0)$ 内，$u,w$ 隔开至少 $\epsilon R/2$，分成固定多个远距小盒后，用[环带稿 (3)–(4)](series.md)和 (3) 得
$$
      I(u,w|_{B_{8R}})\le C_\epsilon q_R a(u)a(h|_{B_{8R}}),
      \qquad m_{(v+w)|_{B_{8R}}}(y)
                            \le C_\epsilon q_R a(h|_{B_{8R}}).
$$
其余按原点环带分组，跨组压强差与磁化都可由 GHS 分别相加。远环带在第二式中的总费用至多
$C\sum_{2^j\ge 4R}g_{2^j}t_j=o(g_R)$，在第一式再乘 $a(u)$，由 (3) 得 (4)。

对 $T=\{0,z\}$，GKS 给 $\Gamma_{v+w}(0,z)\ge G(0,z)-m_{v+w}(0)m_{v+w}(z)$。于是 (2)、(4) 给出
$$
       \frac{\Gamma_h(0,z)}{G(0,z)}
          =\frac{\Gamma_{U+B}(0,z)}{G(0,z)}+o_\epsilon(1),\qquad
    U=h|_{B_{\epsilon R}(0)},\quad B=h|_{B_{\epsilon R}(z)} .        \tag{5}
$$
对 $T=\{z\}$，环带稿 (6)–(7) 给
$$
    1-b_z(v+w)
       \le C\sum_{2^j\ge\epsilon R/4}q_{2^j}
                                      a((v+w)_{z,j})^2
       =o_\epsilon(1).
$$
确实至 $2^j\le 4R$ 用 (3) 和固定多个尺度，其余每个以 $z$ 为心的环带只碰有界个相当尺度的原点环带，用 $\sum t_j^2$ 的尾和。由 (2)、(4) 得
$$
       b_z(B)=b_z(h)+o_\epsilon(1),\qquad
       b_0(U)=b_0(h)+o_\epsilon(1),                                \tag{6}
$$
第二式直接由定义。若 $z$ 满足避让条件，选足够小的固定 $\epsilon$ 就有 $B=0$，故 $b_z(h)\to1$。

## 两个小盒配对

把 $W_U$ 及 $F_U=(\sigma_0-m_U(0))W_U$ 投到半径 $\lfloor R/5\rfloor$ 的原点界面，$W_B,F_B$ 在 $z$ 处同样处理，以下用原字母记投影。由[环带稿 (9)](series.md)前两行，某个固定 $\gamma>0$ 下
$$
     W_U=1+O_\infty(\epsilon^\gamma),\quad
     F_U=b_0(U)M_0+O_\infty(g_R\epsilon^\gamma),\qquad
     M_0=E[\sigma_0\mid\text{原点界面}].
$$
另一端相同。这里 $EF_U=EF_B=0$，$\|M_0\|_\infty+\|M_z\|_\infty\le Cg_R$，$EM_0M_z=G(0,z)$。写 $p=E W_UW_B=1+O(\epsilon^\gamma)$。最近邻隔断性使以下计算用投影完全精确，
$$
  \Gamma_{U+B}(0,z)
     =\frac{E F_U F_B}{p}
              -\frac{(E F_U W_B)(E W_U F_B)}{p^2}
     =b_0(U)b_z(B)G(0,z)+O(q_R\epsilon^\gamma).
$$
代入 (5)–(6)，先令 $R\to\infty$ 再令 $\epsilon\downarrow0$ 即得 (1)。特别地，终点所在处的局部屏蔽与根处的屏蔽可在全场中分开。该结论只比较同一格上的正场，不提供正负磁荷抵消的跨倍率比较。
