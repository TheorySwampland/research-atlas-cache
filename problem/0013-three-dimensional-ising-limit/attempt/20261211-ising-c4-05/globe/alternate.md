# 一个面源在一个原格站上的任意多次反号

Lacia，ising-05。候选条件证明。采用[同校准证人 (1)–(3)](height.md)及其全部前件、t13v [混合格差 (1)](../../20261211-ising-kac-fold/mirror/difference.md)、t13t [二点格差 (1)](../../20261211-conformal-locality/fold/difference.md)和[反号电流删除 (1)–(2)](../../20261211-conformal-locality/choice/magnetic/delete.md)。以下所有格上读数均用题定无限体积临界零场自由态。正源表示在该律上取有限窗指数矩。

## 固定原点的两份归一化

取格面 $\mathbb Z^2\times\{0\}$。对面上格站 $x$ 写
$$
       T_x=\tfrac12(\sigma_{x+e_3}-\sigma_{x-e_3}),\qquad
       G(x)=E\sigma_0\sigma_x .
$$
$h\ge0$ 为非零有限支撑面源，$0\notin\operatorname{supp}h$，$E_{t h}$ 为按 $\exp(t\sum h_x\sigma_x)$ 归一的期望。记
$$
 \begin{aligned}
   B(h)&=\sum_x |x|^2 h_x E T_0T_x,\qquad
   C(h)=\sum_x h_x G(x),\\
   b_h(t)&=B(h)^{-1}\sum_x |x|^2h_x E_{t h} T_0 T_x,\qquad
   c_h(t)=\frac{E_{t h}\sigma_0}{t C(h)} .
 \end{aligned}
$$
$|x|$ 是面内欧氏距离。两份分母正，$t=0$ 处 $b_h,c_h$ 均取一。二者在 $t^2>0$ 完全单调。$b_h$ 用单流删除，$c_h$ 用[同稿 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)中共同场协方差的双流删除，再沿 $s h$ 从 $s=0$ 到 $t$ 积分。可先在有限镜像自由盒，再作自由耗尽。有限支撑源下真图极限关于 $t$ 在实轴处处实解析，完全单调性也可用有限差分传递。下文只需二者有界非增。

若 Comparator C 失败，则存在 $\delta>0$，对任意整数 $N\ge1$、$\epsilon>0$ 和 $H>1$，可取**同一份** $h$ 及
$$
       0<t_N<\cdots<t_1<\epsilon,\qquad t_{j+1}<t_j/H ,
$$
使
$$
       \boxed{\qquad
          (-1)^{j-1}\big[b_h(t_j)-c_h(t_j)\big]
                                  \ \ge\ \frac{\delta}{N},
                       \qquad 1\le j\le N .
                 \qquad}                                           \tag{1}
$$
可同时要求 $C(h)=1$、$\max_x h_x<\epsilon$，且支撑在指定大圆盘外的 $N$ 个任意稀疏同心环带中，环带间的径比下界可预先给定。分辨尺度不同的证人始终共用同一个站和同一对上下各一格的反号腿。没有把不同切线的读数直接混成一个场律。

特别地，若能证明上述 $N$ 个交替读数的最大共同幅度沿某列 $N\to\infty$ 为 $o(1/N)$，即得完整 C。仅由单调性对两份分别作总变差估计，只得 $O(1/N)$。

## 在一格高度读出每一份证人

取[同校准证人 (3)](height.md)中的一枚 $X,f$，按 $K_X(1)=1$ 取逼近原格列，记单位为 $a_R=g_{\lfloor R\rfloor}$。以 $f_x^R$ 为 $f$ 在 $x/R$ 对应面格胞的积分。取
$$
      v_x^R=f_x^R/a_R,\qquad
      s_R=C(v^R),\qquad h^R=v^R/s_R .
$$
则
$$
 \begin{gathered}
      C(h^R)=1,\qquad s_R/a_R\longrightarrow C_1(f)>0,\qquad
      B(h^R)\longrightarrow\eta, \\
      b_{h^R}(s_R)\longrightarrow b_{X,f}(1),\qquad
      c_{h^R}(s_R)\longrightarrow c_{X,f}(1),\qquad
      \max_x h_x^R\longrightarrow0 .                              \tag{2}
 \end{gathered}
$$
最后一项因为 $R^{-2}/a_R^2\to0$。同理将 $s_R$ 乘任意固定 $t>0$，两响应分别趋 $b_{X,f}(t),c_{X,f}(t)$。普通磁点一项和[正配分稿 (4)](source.md)一致。反号一项须将该稿 (3) 的正高度二次极限换为一格。对几乎每个面坐标组，第一、第二水平坐标各自互异，包含极点在内亦然。选 $e_1,e_2,e_1+e_3$ 作格基，故[混合格差 (1)](../../20261211-ising-kac-fold/mirror/difference.md)给两端一格半差各乘 $R$ 后的法向导数极限。极点到根窗的面距离与 $R$ 可比，[二点格差](../../20261211-conformal-locality/fold/difference.md)给 $E T_0T_x\le C a_R^2/R^2$。按[逐边式 (3)](../../20261211-conformal-locality/choice/magnetic/planar.md)，其余面标只需完整图 Wick 上盖。因此逐项有与网格无关的可积包络，指数尾一致可求和，格站距离的平方正好支付两次 $R$。这证明 (2)。

## 在已有有限源外再加一圈

固定一枚已选的有限正源 $k$，允许为空，写
$$
     U_h(t)=\sum_x |x|^2h_x E_{t h} T_0T_x,\qquad
     V_h(t)=t^{-1}E_{t h}\sigma_0 .
$$
令 $h^R$ 是一份新证人。则对每个固定 $t>0$，
$$
 \begin{aligned}
   U_{k+h^R}(t)&\longrightarrow U_k(t),&
   V_{k+h^R}(t)&\longrightarrow V_k(t),\\
   U_{k+h^R}(s_R)&\longrightarrow B(k)+\eta b_{X,f}(1),&
   V_{k+h^R}(s_R)&\longrightarrow C(k)+c_{X,f}(1).
 \end{aligned}                                                      \tag{3}
$$
这里固定 $k$ 后才令新环半径 $R$ 趋无穷。

对所有只读固定内区的有界函数，加入任意强度的新环似然，只改变 $o(1)$ 的期望。确实先用[内外相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)与内外非负权的积分版本，再对内区已有倾斜归一。该结论也适用于 $t=s_R$。故得到首行的 $V$ 及两行的 $U$ 中旧源一项。固定 $t$ 时，新环的 $U$ 项由镜根删图的逐坐标非增性至多为
$$
      B(h^R)b_{h^R}(t)\le B(h^R)b_{h^R}(L s_R)
$$
对任意固定 $L$ 和充分大的 $R$ 成立。先用 (2)，再按[高度稿 (2)](height.md)送 $L\to\infty$，故该新环贡献趋零。

在 $t=s_R$，对新环上的 $E_{t h^R}T_0T_x$ 再乘旧源似然，只付相对 $o(1)$。对完整图及每一份镜根删图，$e^{s_R\sum k_x\sigma_x}$ 都夹在 $e^{\pm s_R\|k\|_1}$ 之间，单流删除的正和给出该结论。故第二行的 $U$ 也已证明。最后写 $J=\sum_x k_x\sigma_x$，将旧源在新环倾斜下作一次 Taylor 展开，
$$
  V_{k+h^R}(s_R)
        =V_{h^R}(s_R)+\operatorname{Cov}_{s_R h^R}(\sigma_0,J)
                                                        +O_k(s_R).
$$
协方差趋 $C(k)$，因 $J$ 固定且局部。由 (2) 得第二行 $V$。此处若仅用两区域总变差，除以 $s_R$ 后未必足够。

## 逐一放大

先固定 $N$，选 $N$ 枚环，奇数取正证人，偶数取负证人。由 (2)–(3)，依次把新环置于足够远处，可使最终总源 $k_N$ 满足
$$
 \begin{aligned}
 C(k_N)&=N,\qquad |B(k_N)-N\eta|<\tau,\\
 \big|U_{k_N}(s_j)-\eta(j-1+b_{X_j,f_j}(1))\big|&<\tau,\\
 \big|V_{k_N}(s_j)-(j-1+c_{X_j,f_j}(1))\big|&<\tau ,
                 \qquad 1\le j\le N .
 \end{aligned}
$$
这里 $s_j$ 为第 $j$ 环选定的 $s_R$。具体地每步保留所有旧 $s_i$ 的 $U,V$ 值至误差 $\tau/(4N)$，本步 $B$ 与两份新读数的误差也取此上界。各步只需有限多处控制，且可同时满足半径与 $s_j$ 倍率约束。

由 $0\le b,c\le1$，归一后两响应之差等于
$$
       \frac{b_{X_j,f_j}(1)-c_{X_j,f_j}(1)}{N}
                                +O_\eta(\tau/N).
$$
固定足够小的 $\tau$，取 $h=k_N/N$、$t_j=N s_j$。选环时可预先要求 $s_1<\epsilon/N$。整体重标不改变所选倾斜及归一化读数，故 (1) 成立。先选整列的小场上界与最小半径，也能使全部 $h_x$ 任意小。

**边界。** 未证明原格上限严格低于 $1/N$。两条完全单调曲线的差本身允许这种交替。
