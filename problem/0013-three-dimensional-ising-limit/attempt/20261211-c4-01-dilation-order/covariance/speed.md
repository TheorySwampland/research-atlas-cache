# 同一对远近场的全部剂量速度

Lacia，`ising-01`。候选。沿用[整数中心 (1)–(6)](grid.md)的 $h,\rho,I,d,\mathcal K$ 与首根前代换。下面把固定阵列的上盖传到同一枚负端极限上的整段 $J$ 读数，不先假设场列回返。只需阵列的函数值收敛。先固定一行再在极限函数上求导，不用移动阵列的导数收敛。

## 记号与结论

取任意 $n_i\to\infty,\ t_i\downarrow0$。令
$$
          L=\liminf_i W_{n_i}(t_i)/t_i .
$$
$W$ 如[整数中心稿](grid.md)定义。若改为[该稿 (3)](grid.md)的速度上确界取下极限，以下结论也成立。对任意非负非零光滑紧支体窗 $v$ 及 $r\in I$，写
$$
 \begin{aligned}
    a_X(v)&=\left.\partial_t\log F_{\widehat X_t}(v)\right|_{t=0},\\
    q_Z(r)&=1/J_Z(h/(r F_Z(h))),\\
    b_Z(r)&=\left.\partial_t\log q_{\widehat Z_t}(r)\right|_{t=0},
              & e_Z(r)&=\partial_{\log r}\log q_Z(r),\\
    H(r)&=\tanh(\log(r/\rho))
                         =\frac{r^2-\rho^2}{r^2+\rho^2}.
 \end{aligned}
$$
各速度与场单位无关。$e_Z(r)>0$，在 $I$ 上有一致正下盖及有限上盖。$a_Z(h),b_Z(r),e_Z(r)$ 随场和参数连续，且 $b_Z$ 的 $\log r$ 导数一致有界。确实 $h$ 固定，$1/r$ 在首根以前有统一距离。磁荷的分子用[局部磁泛函 (3)][charge]，$S_t$ 的作用可转到 $P_{e^t}h$，一阶导窗仍在固定光滑紧族。Wick 上盖及 Cauchy 估计传递 $t$ 的一阶导数与 $r$ 的固定阶导数，涉及的首根连续可微见[严格 Rayleigh][simple]。写 $s=1/(rF_Z(h))$，由[正极点][pole]有 $e_Z(r)=s\,\partial_s\log J_Z(s h)\ge1$。

有
$$
              L\ge \max_{Z\in\mathcal K}a_Z(h)\ge0.                \tag{1}
$$
更重要的是，对**每个** $X\in\mathcal K$，存在**同一枚**负端极限 $Z\in\alpha^-(X)$，使每个 $\tau\in\mathbb R$、每个 $v$ 和每个 $r\in I$ 同时有
$$
 \boxed{\quad
     L\ge a_{\sigma_\tau Z}(h)
        +\frac{H(r)}{e_{\sigma_\tau Z}(r)}
               \big[a_{\sigma_\tau X}(v)-b_{\sigma_\tau Z}(r)\big].
 \quad}                                                            \tag{2}
$$
不需要误差关于 $v$ 一致。令
$$
         V(X)=\sup_{v,w}|a_X(v)-a_X(w)| ,
$$
允许无穷。则有常数 $c_*>0$ 只依赖模板、区间、$\rho$ 和模型，使
$$
          \boxed{\quad
     L\ge \sup_{\tau\in\mathbb R} a_{\sigma_\tau Z}(h)
                          +c_*\min\{V(X)^2,V(X)\}.
          \quad}                                                   \tag{3}
$$
若 $L=0$ 且 $Z$ 某一时刻有 $a_{\sigma_\tau Z}(h)=0$，则 $X$ 必为整个流的不动点，指数为 $d$。结论不止是这一时刻的首根比导数为零。

## 固定正时间的比较

以下只需 $L<+\infty$，若 $L=-\infty$ 则先用任意实常数作上盖，最后由 (1) 排除。沿给出下极限的序列推导。取宏观 $X_i$，胞尺度 $l_i\to0$，按[整数中心稿](grid.md#整数中心和恰好-n-枚胞)的规范令
$$
       c_i=A(S_{\log l_i}X_i),\qquad Z_i=S_{\log l_i}X_i/c_i .
$$
假设 $X_i\to X,\ Z_i\to Z,\ n_i/c_i\to m\in(0,\infty)$。任取固定光滑紧支概率窗 $v$，只要求
$$
                         m F_X(v)=q_Z(r),\qquad r\in I .
$$
在 (5) 的极限里，首根比 $r(t)$ 由
$$
               q_{\widehat Z_t}(r(t))=m F_{\widehat X_t}(v),
                      \qquad r(0)=r                               \tag{4}
$$
决定。取充分小的固定 $s>0$，在 $[0,s]$ 上 $r(t)$ 仍紧含于 $I$。由[整数中心 (4)–(5)](grid.md)，沿该列存在相应表 $f_i$ 使
$$
       \log U_{\widehat{(Z_i)}_t}(f_i)
          \longrightarrow B(t)=\log F_{\widehat Z_t}(h)
                          +\log(r(t)+\rho^2/r(t))
$$
在此段一致，且各行的 $R$ 也最终在 $I$ 内。每一行从零起沿 $t_i$ 累加 $\lfloor s/t_i\rfloor$ 次，利用 $U$ 的齐次性，每段对数增量至多 $W_{n_i}(t_i)$。取极限得 $B(s)-B(0)\le L s$。速度版本沿整段直接积分。再令 $s\downarrow0$，(4) 和普通隐式微分给
$$
          L\ge a_Z(h)+\frac{H(r)}{e_Z(r)}[a_X(v)-b_Z(r)] .           \tag{5}
$$
本步对给定列和**每一**满足门槛的概率窗成立，没有因改变 $v$ 再改变两场。取 $r=\rho$，用[两种定剂量办法](grid.md#在指定比值处定剂量)中的第二种，任意固定微观 $Z$、固定概率窗就能满足 (4) 的起点条件，必要时只对宏观场与 $n_i/c_i$ 取子列。得到 (1) 第一项。第二项由[最优平均 (4)][avg]对固定 $h$ 的对数比在零端求导，导数在规范紧族上有一致上盖。

## 同一个负端极限

固定 $X$。对每个固定正整数 $m$，先取 $X_i=X$，选 $l_{i,m}$ 使 $A(S_{\log l_{i,m}}X)=n_i/m$，取到充分大的 $i$ 即可。由尺度连续性和发散性可选，且 $l_{i,m}\to0$。取子列使 $Z_i\to Z_m\in\alpha^-(X)$。暂时固定 $\tau$，把宏观场沿轨道移动为 $\sigma_\tau X$，仍用同一 $l_{i,m}$。新微观极限必为 $\sigma_\tau Z_m$，$n_i/c_i$ 的新极限为
$$
                   m_\tau=m\,\frac{A(S_\tau X)}{A(S_\tau Z_m)} .
$$
对每个固定 $\tau$，$m_\tau\asymp_\tau m$，只用规范紧族上的正上下界。此处没有固定 $\tau$ 后重选 $Z_m$。

取任意宏观概率窗 $v$ 和 $r\in I$。对每个充分大的 $m$，
$$
            0<\theta_m=
              \frac{q_{\sigma_\tau Z_m}(r)}
                         {m_\tau F_{\sigma_\tau X}(v)}<1 .
$$
用[等首根的补质量方法](grid.md#两枚概率窗的同一首根与不同速度)，先固定 $m$，把 $\theta_m v$ 补成概率窗 $v_R=\theta_m v+(1-\theta_m)P_R p$，其中 $p$ 固定。$F_{\sigma_\tau X}(v_R)$ 与对数速度分别趋于 $\theta_m F_{\sigma_\tau X}(v)$ 和 $a_{\sigma_\tau X}(v)$。对每个固定 $R$，(5) 中用实际 $r_R=q_{\sigma_\tau Z_m}^{-1}(m_\tau F_{\sigma_\tau X}(v_R))$，它趋于 $r$，故充分大的 $R$ 均在 $I$ 以内。送 $R\to\infty$ 得 (2) 在 $Z_m$ 上成立。非单位质量窗再用 $a_X$ 不依窗的总正倍数即可。

最后仅由紧性对 $m\to\infty$ 取 $Z_m\to Z$。$m$ 的门槛可以依赖 $\tau,v,r$，但收敛子列完全不必依赖它们。逐项传递给出所称的 (2)。

## 两侧导数与全轨道

对任意固定 $\tau$ 先略去时间下标。令 $D=a_X(v)-b_Z(\rho)$。在 (2) 取 $\log(r/\rho)$ 与 $D$ 同号，绝对值为 $c\min(1,|D|)$。常数 $c>0$ 取到使 $r\in I$ 且 $|b_Z(r)-b_Z(\rho)|\le |D|/2$，由起始的统一导数上盖可行。由 $e_Z$ 的上盖及 $\tanh$ 在小量处的线性下盖，得
$$
       L-a_Z(h)\ge c'\min\{|D|^2,|D|\}.
$$
所有 $v$ 中 $|D|$ 的上确界至少为 $V(X)/2$。又 $a_{\sigma_\tau X}(v)=a_X(P_{e^\tau}v)$，故 $V$ 沿轨道恒定。这就给 (3)。

若 $L=a_{\sigma_\tau Z}(h)$，则 (2) 中分别从 $\rho$ 两边趋近，强迫
$$
                   a_{\sigma_\tau X}(v)=b_{\sigma_\tau Z}(\rho)
                                       \quad(\text{所有 }v).
$$
所以 $V(X)=0$。对任意两窗，所有轨道时刻的对数首根速度相同，因此两窗首根比在整个轨道恒定。由[首根恢复][recover]，$X$ 全流固定，$Z=X$。若还知道 $L=0$，则 $a_Z(h)=0$ 给其指数为 $d$。

特别在 $L=0$ 时，(1) 使所有 $a_Z(h)\le0$。由[最优平均 (4)][avg]，其支撑上恒为零。对支撑点 $X$，所取 $Z$ 仍在支撑中，(2) 使 $X$ 固定。由此最优支撑中有指数 $d$ 的不动点 $P$。若 C 失败，按[出口 (1)][exit]选一枚非定常 $X$ 负端趋于 $P$，只能取 $Z=P$，又与 (3) 矛盾。这是[整数中心判据 (2)](grid.md)的另一证明。

## 无量纲的线性判据

以下完全去掉 $d$。令 $G(r)=r+\rho^2/r$，
$$
        W^\circ_n(t)=\sup_{X,f:\ R_X(f)\in I}
                   \log\frac{G(R_{S_t X}(f))}{G(R_X(f))},
                     \qquad X\in\mathcal K,\quad f\in\mathcal G_n .
$$
设 $\mathcal V=\sup_{X\in\mathcal K}V(X)$。其中 $V$ 是同一场的两枚首根对数速度之差的上确界，定标速度 $d$ 在差中正好消去。对任意 $n_i\to\infty,\ t_i\downarrow0$，
$$
   \boxed{\qquad
       c_0 \mathcal V
          \le \liminf_i\frac{W^\circ_{n_i}(t_i)}{t_i}
          \le \limsup_i\frac{W^\circ_{n_i}(t_i)}{t_i}
          \le\mathcal V .
   \qquad}                                                         \tag{6}
$$
$c_0>0$ 只依赖模型、模板、$\rho,I$，允许 $\mathcal V=\infty$。同样的界适用于先在每张固定表求零时导数，再取上确界及 $n_i$ 极限。特别地所测的量是同一场的两枚**首根**间的比较，不用二点指数、绝对场单位或额外排名。

上盖因 $\log G(r)$ 对 $\log r$ 的导数 $H(r)$ 绝对值不超过一，而
$$
    \partial_t\log R_{S_tX}(f)=a_{\sigma_tX}(f)-a_{\sigma_tX}(h)
$$
在全部轨道时刻的绝对值都不超过 $\mathcal V$。下盖令 $L^\circ$ 为中间的下极限，若正无穷则已证。对每个 $X$ 沿上文 (4)–(5) 的证明，只把 $B(t)$ 换成 $\log G(r(t))$，因此仍能选一枚 $Z\in\alpha^-(X)$，对所有 $\tau,r,v$ 同时有
$$
      e_{\sigma_\tau Z}(r)L^\circ
         \ \ge\ H(r)\big[a_{\sigma_\tau X}(v)
                                  -b_{\sigma_\tau Z}(r)\big].       \tag{7}
$$
先取 $r=\rho$，得 $L^\circ\ge0$。取任意两点 $r_-<\rho<r_+$ 在 $I$ 中，令
$$
          C_\pm=\max_{Z\in\mathcal K} e_Z(r_\pm)/|H(r_\pm)| .
$$
用 $P_{e^{-\tau}}v$ 替换 (7) 里的 $v$，得每个 $v$ 都有
$$
      b_{\sigma_\tau Z}(r_-)-C_- L^\circ
               \le a_X(v)\le b_{\sigma_\tau Z}(r_+)+C_+ L^\circ .
$$
两端的 $b$ 之差在 $[0,T]$ 的平均趋零，因为
$$
  \int_0^T [b_{\sigma_\tau Z}(r_+)-b_{\sigma_\tau Z}(r_-)]\,d\tau
       =\log\frac{q_{\sigma_T Z}(r_+)}{q_{\sigma_T Z}(r_-)}
            -\log\frac{q_Z(r_+)}{q_Z(r_-)}=O_{h,I}(1).
$$
只用 $q$ 的齐次性和紧性，不用轨道平均收敛。用右端上盖一个窗，左端下盖另一个窗，相减取平均，得到 (6) 及 $c_0=1/(C_++C_-)$。这也说明为什么需要 (2) 中对两种剂量和所有同步时刻都保留同一枚 $Z$。

式 (6) 中不需要优化概率、任何不动点出口或 07 端输入。$\mathcal V=0$ 当且仅当所有实际规范切线都是全流不动点，由上节直接得出。若调用 [07 端有限阶共轭与消漂][drift]，则任意一列使左侧下极限为零即推出**完整 C**，且 C 成立时所有检验值确为零。反向无需知道 $d$。不过还没有使这个下极限归零的原格上盖。

## 一整段可选的短距场

这里仍用[整数中心稿](grid.md)同一模板和同一 $\mathcal G_n$，不加其它形状。可令 (2)、(7) 直接适用于某一整段中的任意负端极限。先固定给出相应下极限的子列。取
$$
           \frac1{1-\beta/3}<u_1<u_2<\frac1\beta ,
           \qquad l_i\in[n_i^{-u_2},n_i^{-u_1}].
$$
这样的常数存在，因为 $\beta<3/4$。固定 $X$，按任意这些 $l_i$ 选出 $\sigma_{\log l_i}X\to Z$ 的子列，则对这个 $Z$ 也有相应的 (2) 或 (7)。

确实写 $c_i=A(S_{\log l_i}X)$。有 $c_i\lesssim l_i^{-\beta}=o(n_i)$、$l_i^{-1}=o(n_i^2)$，且 $n_i l_i c_i^{1/3}\to0$。给定宏观概率窗 $v$ 和任意 $m>0$，用恰好 $\lfloor m c_i\rfloor$ 枚中心按[整数中心稿](grid.md#整数中心和恰好-n-枚胞)的布置实现宏观源 $m v$。胞单位下这些中心距原点为 $O_v(l_i^{-1})$，彼此距离至少 $c_v l_i^{-1} c_i^{-1/3}$，故满足最小间距和直径条件，并有 (5) 的原输入极限。在 $\tau$ 固定时同理，只需改用 $\sigma_\tau X$、相应的新 $c_i$，各尺度变化量有正上下界。这样 $m$ 可任取，不再需要稀薄补质量。

余下中心在胞单位下放在距原点约 $n_i^2/2$、边长 $n_i^2/10$ 的一枚立方中，以间距至少 $c n_i^{5/3}$ 的整数网格均铺。合计直径至多 $n_i^2$，最后这些中心和前一组之间的距离为 $n_i^2$ 量级。把前一组合为一个块，新增中心各为一块，所有不同块间交叉二点之和至多
$$
                      C n_i^2\,g_{\sigma_{\log l_i}X}(n_i^2)^2
                                 \le C' n_i^{2-4\alpha}=o(1).
$$
与前一组的交叉直接计数。对新增中心之间，以 $R=n_i^2$，每一站距其 $s$ 以内的其它站数至多 $C n_i(s/R)^3$，按二幂层用 $g(s)^2\le C (R/s)^{2\beta}g(R)^2$ 即得。时间在固定紧段上同样成立。按[合窗平方误差 (1)](../rank/block.md)，总窗首根倒数与各块首根倒数的最大值相差 $o(1)$。由 (4) 的 $r(t)>1$ 有固定余量，最大者只来自前一组。若要完全避开任何排名的矩阵表示，也可用[两窗累加 (4)](../audit/split.md)的纯首根证明。于是仍可用本稿 (4)–(5) 的分段证明，完成主张。

### 若宏观场有负端平均指数

若
$$
      \Delta_X=\lim_{T\to\infty}T^{-1}
                   \log[g_X(e^{-T})/g_X(1)]
$$
存在，则对带 $d$ 的原 $L$ 还有
$$
      \boxed{\quad L\ge d-\Delta_X
                  +c_1\sup_v |a_X(v)-(d-\Delta_X)| .\quad}         \tag{8}
$$
在上述带 $[-u_2\log n_i,-u_1\log n_i]$ 上按时间均匀平均 $\sigma_t X$，抽出概率弱极限。其支撑上每个 $Z$ 都能由带内一列时刻逼近，故 (2) 对每个这样的 $Z$ 成立。定义 $\bar a=d-\Delta_X$。因 $F_Y(h)$ 和 $q_Y(r_\pm)$ 都是连续一次齐次读数，沿这段时间的对数总增量除以长度趋于 $\bar a$，故 $a_Z(h)$ 及各 $b_Z(r_\pm)$ 对该概率的积分都为 $\bar a$。把 (2) 乘以 $e_Z(r_\pm)$，用 $L\ge a_Z(h)$，两式分别积分得
$$
                H(r_\pm)(a_X(v)-\bar a)
              \le (\max_Z e_Z(r_\pm))(L-\bar a).
$$
取 $c_1=1/\max(C_+,C_-)$ 即证。尤其 $\Delta_X=d$ 时得到包括绝对磁单位在内的全窗速度上盖。

[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[simple]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[pole]: ../../20261211-scale-rigidity/zero/orthogonal.md
[avg]: ../motion/envelope.md#速率与最优平均
[recover]: ../../20261211-tangent-uniqueness/field/first-zero.md
[exit]: ../terminal/exit.md

[drift]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
