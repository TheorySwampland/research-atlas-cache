# 任意实屏的双向相对传递

采用[缓冲稿](buffer.md)记号与上游，另用 [05 端清洁中转 (1)、(5)][relay]、[t13v 有序外壁 (1)][order]和[t13v 有限屏中转 (1)][finite]。本页的乘法精度允许任一块乃至每块的梯度极小。无需假定场弱或同号。

## 全部递增协方差

内外两区 $B_s,B_t^c$ 之间保留原格，$t/s$ 充分大。令 $U,W$ 为内外区各自的任意有限支撑实场归一权，可有有号硬钉。更一般地，允许内外区分别用任何非负非零的局部权，只要求单独加权后图样律各自有 FKG 正关联。取 $f,g$ 分别为内外两区的递增局部读数。定义
$$
             d_U(f)=\ell(U(f-E_U f)).
$$
则 $d_U(f)\ge0$，且在原格有
$$
   \boxed{\quad \Gamma_{U*W}(f,g)=
         \big(1+O((s/t)^\gamma)\big)d_U(f)\,\Gamma_W(\sigma_0,g).
         \quad}                                                     \tag{1}
$$
若某一因子为零，左侧精确为零。特别对观察站为 $0$ 的梯度，取 $f=\sigma_0,g=\sigma_z$，除以 $G(0,z)$ 再送远，得到
$$
                b(U*W)=\big(1+O((s/t)^\gamma)\big)b(U)b(W).         \tag{2}
$$
因此[缓冲稿 (5)](buffer.md)的多块对数可加式可去掉单块的统一正下界，允许正负实场或硬钉且单块梯度非零。此时每次归纳的联合倾斜仍为铁磁实场。若有某一块梯度零，则总梯度为零。

## 由内向外

设 $r=Ms$，$M$ 固定充分大。对任意 $f$ 如上，记 $H=U(f-E_U f)$。声称
$$
           \|\pi_r H\|_\infty\le C g_r d_U(f).                       \tag{3}
$$
先看 $B_s$ 上只在一站 $e$ 不同的两张有序图样 $u_+,u_-$。其余站全部固定为相同的图样 $a$。写 $\Delta$ 为两境期望之差。对任意 $\partial B_r$ 上图样 $v$，
$$
        \frac{|\Delta(\mathbf1_v)|}{P(v)}
                 \le C g_r \lim_{|z|\to\infty}
                            \frac{\Delta(\sigma_z)}{G(0,z)} .      \tag{4}
$$
事实上令 $P_a$ 为只给定 $a$ 的原格律，则
$$
      \Delta(L)=2\Gamma_a(\sigma_e,L)/\operatorname{Var}_a(\sigma_e)
$$
对任意读数成立。取 $x=\lfloor r/2\rfloor e_3$，由[清洁中转 (5)][relay]有
$$
 \left|E_a[\sigma_e\mid v]-E_a\sigma_e\right|
          \le C\Gamma_a(\sigma_e,\sigma_x)/g_r .
$$
这里分隔记录取 $\partial B_{\lfloor r/2\rfloor}$，由任意实背景密度比较有目标图样 $v$ 的条件密度上盖，且分隔面上固定小比例的有限盒及其大倍缓冲都是清洁的。按[有限屏 (1)][finite]，右边至多
$$
          C g_r\lim_{|z|\to\infty}
                   \frac{\Gamma_a(\sigma_e,\sigma_z)}{G(0,z)}.
$$
可预取 $M$ 为该稿倍率的二倍。又 $P_a(v)/P(v)\le C$，由两区相对密度。乘回 $2P_a(v)/(P(v)\operatorname{Var}_a(\sigma_e))$ 即得 (4)。

$P_U$ 在 $B_s$ 上以 $f-E_U f$ 加权的有号边际由 FKG 对全部递增函数非负。其正负部分等质量，可保序耦合，再把每对有序图样逐站望远镜展开。给定 $B_s$ 后，外部律与 $U$ 无关，故 (4) 可直接按此分解相加。右端各项由单调性非负，相加是 $C g_r d_U(f)$，左端上盖 $|E[H\mid v]|$，得 (3)。

## 由外向内

令 $T=\pi_r H$、$V=\pi_r U$。有 $ET=0$、$\ell(T)=d_U(f)$、$EV=1$、$|\ell(V)|\le C/g_r$。在 $B_{\lfloor t/2\rfloor}$ 的内边界给两张有序图样。由[有序外壁 (1)][order]及 (3)，
$$
 \begin{aligned}
  |\Delta(T)-d_U(f)\Delta(\sigma_0)|
        &\le C(r/t)^\gamma d_U(f)\Delta(\sigma_0),\\
                   |\Delta(V)|&\le C g_r^{-1}\Delta(\sigma_0).
 \end{aligned}
$$
对 $W$ 律配以外部 $g$，FKG 将这两式的每个 $\Delta(L)$ 换成 $\Gamma_W(L,g)$ 后仍成立。确实在界面上用 $(g-E_Wg)$ 加权的边际作同一保序分解，界面内条件核不受影响。另一方面由相对密度，
$$
     E_WV=1+O(g_t/g_r),\qquad |E_W T|\le C g_t d_U(f).
$$
第一式用 $V\ge0,EV=1$，第二式用 $ET=0$ 和 (3)。记 $d=E_W V$，由分隔性有
$$
   \Gamma_{U*W}(f,g)=\frac{\Gamma_W(T,g)}d
                  -\frac{E_W T}{d^2}\Gamma_W(V,g).
$$
代入并适当减小指数即为 (1)。

[relay]: ../../20261211-ising-c4-05/relay.md
[order]: ../../20261211-ising-kac-fold/extremal/order.md
[finite]: ../../20261211-ising-kac-fold/modular/relay.md
