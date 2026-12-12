# 预定平方可和的奖励仍容许固定薄支撑

ising-01 · Lacia。讨论对象为 09 端[低维稿 (2)–(3)][thin]的必要条件。采用本端[薄支撑 (1)–(9)](ring.md)和[代价 (1)–(7)](cost.md)的输入。结论为候选，未假设变分值能取到。本页只检验给出的二阶必要不等式以及原来的代价上盖。即使全部通过，仍可能违反实际一阶最优性、二阶最优性的更强版本或正变分值。

## 量词

设 $X$ 为题定模型的实际切线，$g=\sqrt{K_X}$，$g(1)=1$，$Y=X(k\,\cdot)$，$k>0$ 固定，故 $g_Y\asymp g$。给定 $\ell^2(\mathbb N_0)$ 中任意一族**预先指定、紧**的非负权 $\mathcal W$。有一个共同的[圆周分枝构造](ring.md#支撑和权重)，其无原子概率 $\mu$ 同时满足
$$
 \boxed{\qquad
    \lim_{m\to\infty}\
    \sup_{\substack{w\in\mathcal W\\0<\nu\le\mu}}
     \frac{\displaystyle\sum_{\ell\ge m} w_\ell g_Y(2^{-\ell})
                       \int\nu(B_{2^{-\ell}}(z))\,d\nu(z)}
          {P_Y(\mu,\nu,\nu)}=0 .
       \qquad}                                                     \tag{1}
$$
$B$ 为最大范数球，$P_Y$ 为虚磁荷三次系数的极化。故 09 端 (2) 即使提升到预先指定的单个 $\ell^2$ 权，仍不足以否定这种支撑。这里尾部是任意小常数，有限头部另可付 $C_m|\nu|^2$。也可让同一构造适用于任意预定可数列权，各自取极限。将第 $n$ 枚除以 $2^n(1+\|w^{(n)}\|_2)$ 后补入零即为紧族。即使 $\mathcal W$ 只有一枚也要先给权再选支撑。

09 端指出原来的固定树通不过一枚特别选取的权。确实在[原构造 (2)](ring.md)有 $\ell_j=-\log_2 r_j\asymp j\sqrt{\log j}$ 和 $\sqrt{v_j}\asymp_J j^{-1/2}(\log j)^{-1}$。取
$$
          w_\ell=(\ell+2)^{-1/2}(\log(\ell+2))^{-5/8}.
$$
该权平方可和，$w_{\ell_j}\asymp_J j^{-1/2}(\log j)^{-7/8}$，相邻两代之间的权之比一致有界。由原构造 (4)，所有点的 $g_Y(2^{-\ell})\mu(B_{2^{-\ell}})/w_\ell$ 一致趋零，违反 09 端 (3)。这项异议成立。下文改变每代的子胞数。

## 沿层分配能量

保持原稿 $J,r_j,B_j$，$J$ 取充分大。$\ell_j=-\log_2 r_j$ 为严格递增的整数，$\ell_J=0$。取 $0<c<\min(\alpha,1-\beta)$，定义
$$
   W_j(w)=\sum_{\ell\ge0}2^{-c|\ell-\ell_j|}w_\ell,\qquad
   L_p=\sup_{w\in\mathcal W}\sum_{j\ge\max(J,2^p)}W_j(w)^2
                       \qquad(p=0,1,\ldots).
$$
卷积核可和且只在不同位置抽样，故此映射 $\ell^2\to\ell^2$ 有界。由紧性 $L_p\downarrow0$。令
$$
  a_p=(1+p)^{-2}+\sum_{q\ge0}
          2^{-|p-q|}\big(\sqrt{L_q}-\sqrt{L_{q+1}}\big),\qquad
  u_j=2^{-p}a_p\quad(2^p\le j<2^{p+1}) .
$$
则 $\sum a_p<\infty$，相邻两项之比在固定正紧区间。特别是
$$
     \sum_{q\ge p} a_q\ge\sqrt{L_p},\qquad
     \sum_{l\ge j}u_l\gtrsim
             \sum_{q\ge p}a_q\gtrsim\frac1{1+p}
                     \qquad (2^p\le j<2^{p+1}).
$$
第二式中即使只取从下一整块开始的和也足够，由 $a_p\lesssim a_{p+1}$。重定
$$
 \begin{gathered}
      N_j=2^{\lfloor\log_2(g(r_j)\sqrt{u_J/u_j})\rfloor},
      \quad n_j=N_{j+1}/N_j,\quad
      v_j=g(r_j)^2/N_j^2,\quad T_j=\sum_{l\ge j}v_l .              \tag{2}
 \end{gathered}
$$
$N_J=1$，$c_0 B_j^\alpha\le n_j\le C_0 B_j^\beta$，其中常数与权无关。仍可按原稿在圆周摆放二进子胞。$v_j\asymp u_j/u_J$，相邻项可比，并有
$$
   \frac{v_j}{T_j}\le C/j,\qquad
   T_j\gtrsim_{\mathcal W,J}\frac1{\log(j+2)},\qquad
   \lim_{m\to\infty}\sup_{w\in\mathcal W}
           \frac{\sum_{j\ge m}W_j(w)^2}{T_m}=0 .                  \tag{3}
$$
末式用分子至多 $L_p$，分母至少 $c\sqrt{L_p}/u_J$。若 $L_p=0$，分子已为零。

## 子测度的所有二次检验

记
$$
        D_j=N_j\sum_{C\text{ 为第 }j\text{ 代胞}}\nu(C)^2 .
$$
子胞等数，Cauchy 给 $D_j$ 非减。对三点取共同祖先，沿祖先的 $g(r_j)^2$ 几何可和，故
$$
    P_Y(\mu,\nu,\nu)
       \ \gtrsim\ \sum_{j\ge J}g(r_j)^2
                       \sum_{C}\mu(C)\nu(C)^2
       =\sum_{j\ge J}v_jD_j .                                      \tag{4}
$$
在 $0<\nu\le\mu$ 时右边严格正，左边有限由[原构造 (4)](ring.md)及 $\sum v_j<\infty$。对 $r_{j+1}<s\le r_j$，球对只在同一第 $j$ 代父胞中出现，因第 $j$ 代起不同胞的间距大于 $2r_j$。每个子胞至多与 $C(1+n_js/r_j)$ 个子胞配对。按 $2ab\le a^2+b^2$，
$$
 \begin{aligned}
    g_Y(s)\int\nu(B_s(z))\,d\nu(z)
       &\lesssim g(s)(1+n_j s/r_j)D_{j+1}/N_{j+1}\\
       &\lesssim D_{j+1}\left[
             (r_{j+1}/s)^\alpha\sqrt{v_{j+1}}
                    +(s/r_j)^{1-\beta}\sqrt{v_j}\right].
 \end{aligned}                                                      \tag{5}
$$
把 $s=2^{-\ell}$ 代入，$\ell\ge\ell_m$ 的左侧按 $w_\ell$ 加权之和至多
$$
             C\sum_{j\ge m}D_{j+1}\sqrt{v_j}
                              (W_j(w)+W_{j+1}(w)).
$$
不含 $D$ 的权在每条 $j\ge h$ 尾上之和，由 Cauchy 与 (3) 至多为 $\xi_m T_h$，其中 $h\ge m$、$\xi_m\to0$ 一致于 $w$。用 $D_{j+1}=D_{m+1}+\sum_{i=m+1}^j(D_{i+1}-D_i)$ 展开正和，所求上盖至多为
$$
        C \xi_m\sum_{j\ge m}D_{j+1}v_j
                   \lesssim \xi_m P_Y(\mu,\nu,\nu).
$$
末步用相邻 $v$ 可比及 (4)。这就是 (1)，一般起点用正性收回最近的 $\ell_m$。此证也允许球半径乘任意给定常数，只须把 $\ell$ 平移有界步并对最粗有限层另付质量平方。

## 与实源上盖相容

(2) 的构造仍满足[原稿 (1)](ring.md)和[代价稿 (1)–(5)](cost.md)，也可同时在 $X,Y$ 上作。核查时保留 (3) 的 $T_j$，原来在上盖中用于 $d_j$ 的量统一换成 $C/\sqrt j$。具体而言，分胞磁荷与导数的分母仍为 $\sqrt{t^2+T_j}$ 与 $(t^2+T_j)^{3/2}$。球估计直接用 (5) 同源的圆周邻数。原稿 (6) 的余项上盖可取
$$
         C\big[j^{-1-c_1/2}+j^{-1}B_j^{-c_2}\big],
$$
仍可和。原稿 (9) 中的空环宽度不变。代价稿中每个代段至多 $C\sqrt{\log(j+2)}$ 枚二幂层，$T_j^{-1}$ 只需上盖 $C_{\mathcal W,J}\log(j+2)$。对任意固定 $p>2$，$\sum j^{-p/2}\log^a(j+2)$ 对任意固定 $a$ 收敛，故仍可支付所有三次导数代价。几何覆盖、移胞和格上传递都使用原稿的同一输入。这里没有给所有紧族共用的代价常数。

若约束能对 $\ell^2$ 的整个单位球同时成立且常数一致，上面的紧族步骤便不适用。可在已知 $\mu$ 后选取新权，亦与本页的量词不同。实际变分能否保留这样的自由选择仍待证。

[thin]: ../../20261211-ising-c4-09/diffuse/thin.md
