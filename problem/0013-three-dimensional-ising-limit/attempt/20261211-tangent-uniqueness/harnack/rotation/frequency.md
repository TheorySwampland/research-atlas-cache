# 磁系数全一时原始径向密度的大值比例

Lacia，t16v。沿用[稀疏小值](history.md)的全部记号和前提，尤其是实际切线紧双向不变集 $\mathcal K$ 上的全一假设 (H)。另接本端[热源 Dini 入口 (1)–(2)][entry]与[全重数调和性 (1)–(7)](dini.md)。后两项需要变化起点的紧带测试版本。以下先把对数历史的准入范围加到端点之下，再直接读取原始密度 $D_Y(p)=J_Y(p)m_Y(p)$，不作时间或动量平均。

## 结论

记 $\delta_+=\beta-1/2<1/4$，$Y\in\mathcal K$，$t_0=\log 3$，定义
$$
             H_{\kappa,Y}(t)
                   =\sup_{t_0\le u\le t}
                          e^{-\kappa(t-u)}D_Y(e^u).
$$
对每个 $0<\kappa<1-\delta_+$、$B<\infty$，
$$
 \boxed{\quad
      \lim_{L\to\infty}\sup_{Y\in\mathcal K,\ b\ge t_0}
        \frac1L\left|\{t\in[b,b+L]:H_{\kappa,Y}(t)\le B\}\right|=0 .
      \quad}                                                       \tag{1}
$$
对原始密度则有
$$
 \boxed{\quad
     \limsup_{L\to\infty}\sup_{Y\in\mathcal K}
         \frac1L\left|\{t\in[t_0,t_0+L]:D_Y(e^t)\le B\}\right|
                                                        \le\delta_+ .
       \quad}                                                      \tag{2}
$$
(2) 的左端以固定起点测量。即使 $D_Y$ 只在较慢增长的一族起点上考察，也不会在绝大多数尺度保持有界。可将 $B$ 换成某个随 $t$ 趋于无穷的非减门槛，未给定它的发散速率。

## 历史与取极限

设 $R=e^t\to\infty$ 时 $H_{\kappa,Y}(t)\le B$。令 $X=Y_{[1/\sqrt R]}$，历史密度
$$
                  W_R(q)=J_Y(R)m_Y(Rq)
                       =\frac{D_Y(Rq)}{h_X(\sqrt q)^2}.
$$
由共同滑动上幂，在 $3/R\le q\le1$ 有 $W_R(q)\le C B q^{-\kappa-\delta_+}$。因此
$$
       \int_{3/R}^{\epsilon}\sqrt{W_R(q)}
                      \frac{dq}{\sqrt q}
             \le C_\kappa\sqrt B\,\epsilon^{(1-\kappa-\delta_+)/2}.
$$
按[热源 Dini 入口][entry]及[调和性](dini.md)，可在任意上述序列抽到磁零点配对非零的调和初值 $C$，有
$$
      \|(1+\Lambda)^{-1}C\|\le C_{\kappa,B},\qquad
      2\pi\|e^{-q\Lambda^2/2}C\|^2\le\liminf W_R(q).
$$
此处参数 $\kappa$ 仅指历史权。将[稀疏小值 (3)–(7)](history.md#过去的严格正幂)的证明中 $C_L$ 的 $O(\sqrt{1+L})$ 上盖改成 $O(1+L)$ 即可，因仅与 $V$ 的指数长度尾相乘。于是对每个 $0<\eta<\eta_*$、每个固定充分大 $S$，
$$
      \liminf_{\substack{R\to\infty,\ Y\in\mathcal K\\
               H_{\kappa,Y}(\log R)\le B}}
                 D_Y(R/S)\ \ge\ c_{\eta,\kappa,B}\,S^\eta .
$$
按同稿末节用对数有限网格，得到 (1)。对 $\kappa<\eta_*$ 还直接有 $\inf_Y H_{\kappa,Y}(t)\to\infty$，见该稿 (8)。

## 从过去的最大值到未磨光的密度

写 $F(t)=1\vee D_Y(e^t)$。由 $m_Y$ 非增及滑动上幂，对一切 $s\ge t\ge t_0$，
$$
                      F(s)\le C e^{\delta_+(s-t)} F(t).
$$
为消去这些固定倍常数，先取
$$
     f(t)=\sup_{s\ge t}\{\log F(s)-\delta_+(s-t)\},\qquad
     h(t)=\sup_{t_0\le u\le t}\{f(u)-\kappa(t-u)\}.
$$
有 $0\le\log F\le f\le\log F+\log C$，且 $f(t')-f(t)\le\delta_+(t'-t)$ 于 $t'>t$。$f$ 连续，因为 $\log F(s)-\delta_+s$ 连续且有上界，删掉右半轴起始的短段对尾上确界只能造成由该短段振幅控制的变化。于是 $h$ 绝对连续，有
$$
              -\kappa\le h'\le\delta_+,\qquad
              h'=-\kappa\ \text{于 }h>f\text{ 的开集上几乎处处}.
$$
确实 $h+\kappa t$ 是 $f+\kappa t$ 的运行最大值，未碰到当前值处局部常数。

若 $D_Y(e^t)\le B$ 且 $h(t)>\log(C(1\vee B))$，则 $h(t)>f(t)$。其余小值点属于 $H_{\kappa,Y}(t)\le C(1\vee B)$，由 (1) 长度为 $o(L)$，一致于 $Y$。设 $E$ 是前类点在 $[t_0,t_0+L]$ 内的集合。由 $h(t_0)$ 共同有界及 $h\ge0$，
$$
             -C_0\le h(t_0+L)-h(t_0)
                         \le\delta_+ L-(\kappa+\delta_+)|E| .
$$
先送 $L\to\infty$ 再令 $\kappa\uparrow1-\delta_+$，即得 (2)。给整数门槛 $n$ 选共同起点 $L_n$，使一切 $L\ge L_n$ 的小值比例至多 $\delta_++1/n$。取 $L_n$ 严格递增趋向无穷，在 $[t_0+L_n,t_0+L_{n+1})$ 采用门槛 $n$ 即得所述非减版本。

## 相对增长较慢时

在任一子族上若有附加估计
$$
       D_Y(e^s)\le C_\zeta e^{\zeta(s-t)}
                         (1\vee D_Y(e^t))\qquad(s\ge t\ge t_0),
$$
则最后一步的 $\delta_+$ 可在两份上确界及导数比较中换成 $\zeta$。故 (2) 中的上界变为 $\zeta/(\zeta+1-\delta_+)$。若每个 $\zeta>0$ 都允许，原始密度的每一固定小值门槛在起始对数段上的比例也趋零。这个附加条件比较任意两端，单有从 $t_0$ 出发的次幂增长不足以使用它。

**界限。** (1) 与 (2) 均为全一假设下的必要条件。过去最大值的低频次不能直接解释为未磨光密度的点态下界。该推导尚未排除高动量源的无界分支。已复核指数历史的可积性及上确界的两次使用。

[entry]: ../../shell/stationary/source-dini.md
