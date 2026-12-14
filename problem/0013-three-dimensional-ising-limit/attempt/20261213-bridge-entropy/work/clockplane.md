# 原格上微观阶梯面的有效位移及严格粗糙度效应

## 1　结论

固定临界最近邻三维无限自由格。$\xi=P_{-1},\eta=P_0$ 是相邻两张整面，$\mu$ 是共同边际，$T$ 是一步条件期望。对任意确定集合 $S\subset\mathbb Z^2$，把分隔面从 $\xi$ 出发，在 $S$ 处提高一个格距。阶梯面资料为
$$
                   \mathcal P_S=\sigma(\xi_{S^c},\eta_S).
$$
最近邻几何保证上下分隔。在竖直台阶处无需增设其它站。取共同面方片，半宽 $Bm$，$B\ge1$ 固定，$m\ge3$。$F=f(P_m),G=g(P_m)$ 是只读方片的实读数，绝对值不超过一。置
$$
 \begin{aligned}
 J_S(F,G)&=E[E[F\mid\mathcal P_S] E[G\mid\mathcal P_S]],\\
 R_i(F,G)&=E[\operatorname{Cov}(\eta_i,F\mid\xi)
                              \operatorname{Cov}(\eta_i,G\mid\xi)] .
 \end{aligned}
$$
使用[条件方差与 Bessel 稿](cap.md)含第 7 节及其输入，并采用结果库候选 $\texttt{annealed-covariance-product-rank-one}$、$\texttt{quenched-relative-covariance-factorization}$，即[真面平均秩一][rank]及对应各条所列前提。以下为纸面候选。

**定理。** 存在 $0<c<C$、$\epsilon>0$ 和函数 $a$，定义在不含原点的底面站集上，$c\le a\le C$。若 $A,A'$ 在半宽 $L$ 的方片内一致，则 $|a(A)-a(A')|\le C L^{-\epsilon}$。给 $S$ 中各点任取一份确定的全序，$A_i$ 表 $i$ 之前已经提高的点。则
$$
 \boxed{\quad
 J_S(F,G)-J_\varnothing(F,G)
        =\sum_{i\in S}a(A_i-i)R_i(F,G)
                  +O_B\big(m^{-1}(\log m)^{-\epsilon}\big).
       \quad}                                                       \tag{1}
$$
误差对全部 $S$、全序和读数一致，三者都允许随 $m$ 改变。$a$ 仅由原格决定。和绝对收敛。$R_i$ 只须在平直面测量。移面时已读半层的条件场并非自由半空间，不能直接使用整面秩一。本稿先将任意已读历史局部化，再用旧秩一。

特别，对任意固定周期图样 $S$，存在 $0\le h(S)\le1$ 使
$$
 J_S-J_\varnothing
       =h(S)(J_{\mathbb Z^2}-J_\varnothing)
                   +O_{B,S}(m^{-1}(\log m)^{-\epsilon}),
 \quad J_{\mathbb Z^2}-J_\varnothing
       =\langle T^m f,(1-T^2)T^m g\rangle_\mu .
$$
取定水平字典序即可在一个周期胞里计算 $a$ 的平均，见第 6 节。$h$ 一般与提高站的密度不同。对一切足够大的固定整数 $l$，
$$
          \boxed{\qquad h(l\mathbb Z^2)+h((l\mathbb Z^2)^c)
                                    \ge1+c/l^2 .\qquad}
$$
这是真实微观几何引入的法向补偿。对固定周期是一次位移公式，没有由此把连续多次提高认成无误差的伸缩生成元。

## 2　改写一站和改写两站

用 $\Delta_i$ 表将第 $i$ 站分别取 $+$ 和 $-$ 后的函数值之差。令 $F=f(P_m)$，$v(\eta)=T^m f(\eta)$，$\|f\|_\infty\le1$。平面方片中心取零。写
$$
       w_i=(m+|i|_\infty)^{-3/2}.
$$
有
$$
 \|\Delta_i v\|_2\le C_B w_i,\qquad
 \sum_{|j-i|_\infty>k}\|\Delta_j\Delta_i v\|_2^2
                  \le C_B m^{-3} k^{-\gamma}\qquad(1\le k\le m)   \tag{2}
$$
其中 $\gamma>0$ 可统一缩小。第一式在 $i$ 周围取半径 $c_B(m+|i|_\infty)$ 的正侧半盒，远端支撑在盒外，由[条件方差稿 (13)](cap.md)即得。余下只需证明第二式。

在 $i,j$ 各取一张互离的半壁 $S_i,S_j$，都与 $F$ 分离，各自的单站对该壁的对数交叉比上盖记作 $d_i,d_j$。改变中面上这两站后，两壁联合律相对于原律只须分别乘一份 $S_i$ 因子和一份 $S_j$ 因子再归一化。给定两壁后 $F$ 的条件均值 $H$ 不变。若 $d_i,d_j\le C$，则
$$
                    |\Delta_i\Delta_j v|
                         \le C d_i d_j\,\operatorname{osc}H .       \tag{3}
$$
确实把两因子分别写成 $\exp(t_i A_i)$、$\exp(t_j A_j)$，$\operatorname{osc}A_i\le d_i,\operatorname{osc}A_j\le d_j$，参数在零一间取值。归一平均的混合偏导就是三份居中变量之积的平均，积分即可。

若 $s=|i-j|_\infty\ll m$，选两壁半径 $\lfloor s/10\rfloor$。另在半径 $2s$ 的半壁上分隔。以下以 $b_{s,m}$ 专指小半壁任意图样对大半壁的对数交叉比上盖，有
$$
                            E b_{s,m}^2\le C (s/m)^3 .              \tag{4}
$$
给出本处所需的证明。它只读半径 $2s$ 与 $\lfloor m/2\rfloor$ 之间的底面环。用[真面平均秩一][rank]的上游逐底面相对分解 $\texttt{quenched-relative-covariance-factorization}$。将 $2s$ 正侧整张小半壁及 $\lfloor m/2\rfloor$ 正侧大半壁上正负极端事件作为两端，各除以自身给定底面后的概率。先给定半径 $4s$ 和 $\lfloor m/4\rfloor$ 的中介半壁，以条件期望代替两端。由分隔，归一协方差不变。两端以各自固定参考中介壁图样对应的概率为分母，得到绝对值有上盖及正下盖的两份读数，固定比赔率即给。分别只读小端内侧及大端外侧，在给定底面下再各除以自身均值恢复归一。正负极端交叉比给任意图样上盖。其对数可用上述四份归一协方差的绝对值之和上盖，故由逐面相对分解及 $E_\mu\Gamma_\eta(X_{4s},X_{\lfloor m/(8M)\rfloor})^2\lesssim(s/m)^3$ 得 (4)。此处 $M$ 是秩一输入中的固定放大倍数，$X_n$ 是高 $n$ 磁点除以轴向二点平方根，$\Gamma_\eta$ 是给定整张底面后的正侧条件协方差。可将 $s\ll m$ 中常数取到足够小。共同底面在小半壁内的记录只给小端单端因子，故 $b_{s,m}$ 的支撑仍是上述环。下文 (3) 用 $\operatorname{osc}H\le C b_{s,m}$。

按[固定比相对混合][mix]，两小半壁下的底面片和它们外侧的底面环，其联合律相对边际积有共同上盖。由 (3)、(4) 和各自的三次方上盖，
$$
              \|\Delta_i\Delta_j v\|_2^2
                   \le C s^{-6}(s/m)^3=C s^{-3}m^{-3}.
$$
有界 $s$ 可以直接用一阶界及有限能。若 $s\ge c m$，取两壁半径分别为
$c_B'\min(s,m+|i|_\infty)$ 和 $c_B'\min(s,m+|j|_\infty)$，取整且 $c_B'$ 充分小。用 $\operatorname{osc}H\le2$，两块相对混合及三次方上盖给
$$
                \|\Delta_i\Delta_j v\|_2^2
                  \le C_B m^{-3}s^{-3},
$$
因为两半径之一至少是 $c_B''s$，另一至少是 $c_B''m$。对 $j$ 之和即为 (2)，可取 $\gamma=1$。


## 3　任意已读集合后的增量

给定 $\xi$，再读 $\eta$ 的任意确定子集 $A$，记资料为 $\mathcal F_A$。下述计算也允许 $v$ 显含 $\xi$。写
$$
 p_i^A=E[\eta_i\mid\mathcal F_A],\quad
 c_i^A(v)=\operatorname{Cov}(v,\eta_i\mid\mathcal F_A),\quad
 d_i^A(v)=c_i^A(v)/(1-(p_i^A)^2)^{1/2}\qquad(i\notin A).
$$
各分母有共同正下盖，因有限能。记 $D_i(v)=\sup_{A\not\ni i}\|d_i^A(v)\|_2$，先取范数再取上确界。则
$$
               D_i(v)\le C\sum_j (1+|i-j|)^{-2-2\kappa}
                                          \|\Delta_j v\|_2 .        \tag{5}
$$
正数 $\kappa$ 见[条件方差稿 (4)](cap.md)。所给 $\xi$ 恰好在 $\eta$ 下一层，因此那个估计适用于任意已读集合。先在 $\mathcal F_A$ 上逐站追加 $|i-j|>K$ 的其余站。每次全协方差分解的新增乘积为
$$
                       d_j^{A'}(\eta_i)\,d_j^{A'}(v)
$$
再给定原资料求平均，$A'$ 为此前已读站。第一因子由上述两端贴壁上盖逐图样至多 $C(1+|i-j|)^{-2-2\kappa}$。揭晓全部远站后只剩固定 $K$ 盒内，条件方差由有限能和逐站路径以 $C_K\sum_{|i-j|\le K}\|\Delta_j v\|_2^2$ 控制其期望。无限追加用鞅收敛。取范数和上确界即有
$$
 D_i(v)\le C_K\sum_{|j-i|\le K}\|\Delta_j v\|_2+
              \sum_{|j-i|>K} C(1+|i-j|)^{-2-2\kappa}D_j(v).
$$
取固定 $K$ 使后项卷积核 $b$ 的一次范数小于 $1/2$，可迭代，因为 $D_i(v)\le\|v\|_2$。第 $n$ 次卷积中某一步至少达到 $|i-j|/n$，故
$b^{*n}(i-j)\le Cn^{3+2\kappa}\|b\|_1^{n-1}(1+|i-j|)^{-2-2\kappa}$。证得 (5)。代入 (2) 得
$$
                     D_i(T^m f)\le C_B w_i .                        \tag{6}
$$
卷积估计可分 $|i-j|\le |i|/2$、$|j|\le |i|/2$ 和其余三段，用 $3/2<2$。

## 4　历史的局部化

记 $A_L=A\cap D_L(i)$。存在统一 $\tau>0$，对 $v=T^m f$，
$$
       \sup_{A\not\ni i}
       \|d_i^A(v)-d_i^{A_L}(v)\|_2
                \le C_B L^{-\tau}m^{-3/2}\qquad(2\le L\le m).       \tag{7}
$$
先取 $1\ll k\ll L$，令 $U=D_k(i)$，$v_*=E[v\mid \xi,\eta_U]$。对任意 $j\in U$，
$$
          \Delta_j v_*=2 c_j^{U\setminus j}(v)/(1-(p_j^{U\setminus j})^2).
$$
所以 $\|\Delta_j v_*\|_2\le C_B m^{-3/2}$，其余站梯度为零。对距 $i$ 不超过 $k/2$ 的 $j$，可进一步证明
$$
                  \|\Delta_j(v-v_*)\|_2
                             \le C_B k^{-\tau_0}m^{-3/2}.          \tag{8}
$$
给定 $\mathcal F_{U\setminus j}$ 后再揭晓 $U^c$，全协方差展开同 (5) 的证明，此次余和的二次范数按 (6) 至多 $C_B k^{-2\kappa}m^{-3/2}$。于是对 $p=p_j^{U\setminus j}$、$p'=p_j^{\mathbb Z^2\setminus j}$，
$$
         (1-p^2)\Delta_j v_*=
           E[(1-(p')^2)\Delta_j v\mid\mathcal F_{U\setminus j}]
                               +O_{L^2}(C_B k^{-2\kappa}m^{-3/2}).
$$
改变 $U^c$ 时 $p'$ 逐图样至多变 $C k^{-2\kappa}$，逐站用条件两端贴壁上盖求和，因此可将括号换成 $1-p^2$。另一方面，给定 $\xi$ 与任意已读集合后，未读部分仍满足常数统一的单站 Poincaré 上盖。直接重复[条件方差稿第 3 节](cap.md)中 $h=1$ 的递推，已读站作常数，终端固定大小方块用有限能。给定 $\mathcal F_{U\setminus j}$ 时用于 $\Delta_j v$，自身站 $j$ 的差为零，余下差由 (2) 给
$$
             E\operatorname{Var}(\Delta_j v\mid\mathcal F_{U\setminus j})
                               \le C_B k^{-\gamma}m^{-3}.
$$
这证明 (8)。于是用 (5)，在 $|j-i|\le k/2$ 部分用 (8)，余部用一阶上盖和核尾，
$$
                         D_i(v-v_*)\le C_B k^{-\tau_1}m^{-3/2}.
$$

对 $v_*$ 只须比较两种历史下 $U$ 的条件表。给定 $\mathcal F_{A_L}$，再给任意 $A\setminus A_L$，$U$ 表的对数密度变化至多 $C k^2 L^{-2\kappa}$。逐个给 $U$ 内尚未读过的站，将每次与远处历史的对数交叉比按两站上盖求和，取极限即可。取 $k$ 为充分小正幂的 $L$，使此量小于一。先从 $v_*$ 减去 $E[v\mid\xi]$，不改 $d$。所余的二次范数至多 $C_B k m^{-3/2}$，可按逐站揭晓 $U$ 时的 (6) 与鞅正交性求和。由条件表密度比和正规化分母的有限能下盖，
$$
 \|d_i^A(v_*)-d_i^{A_L}(v_*)\|_2\le C_B k^3 L^{-2\kappa}m^{-3/2}.
$$
具体可用新旧密度差乘 $E[|v_*-E[v\mid\xi]|\mid\mathcal F_{A_L}]$ 逐项比较。选 $k=\lfloor L^a\rfloor$，$0<a<\min(1,2\kappa/3)$，合并上段得到 (7)。


## 5　只在给定平直底面时使用秩一

在 $i$ 为原点的坐标中写
$$
   Q_A(F,G)=E[d_i^A(v)d_i^A(T^m g)], \qquad R=R_i .
$$
先证明对任意已读集 $A$ 有
$$
   Q_A(F,G)=a(A-i)R(F,G)+O_B(m^{-3}(\log m)^{-\epsilon}).         \tag{9}
$$
以下只对题定半宽使用 (9)，常数允许依赖 $B$。

先取 $A$ 已限在半径 $L$ 内。写 $p_\alpha=\Pr(\eta_A=\alpha\mid\xi)$，
$m_\alpha=E[\eta_i\mid\xi,\eta_A=\alpha]$，$\Gamma=\operatorname{Cov}(\cdot,\cdot\mid\xi)$。则
$$
 Q_A(F,G)=
     \sum_\alpha E\frac{\Gamma(Y_\alpha,F)\Gamma(Y_\alpha,G)}
                                {p_\alpha(1-m_\alpha^2)},\qquad
 Y_\alpha=(\eta_i-m_\alpha)1_{\eta_A=\alpha}.
$$
$\Gamma$ 给定的是完整平底，前式由分子先按 $\eta_A$ 求平均直接得到。$p_\alpha\ge e^{-C L^2}$，$1-m_\alpha^2\ge c$。把 $p_\alpha,m_\alpha$ 都换为只给半径 $D\gg L$ 内 $\xi$ 的相应值。改动时 $p_\alpha$ 的对数及 $m_\alpha$ 各改变至多 $C L^2 D^{-\zeta}$，$\zeta>0$。逐站展开概率，用远处底面变化对一枚目标站的去实场临界单臂即可，已给定站视为删点与共同场。

取 $D=m^b$，$b>0$ 稍后固定，$L\le(\log m)^{1/4}$。上述更换给 $Q_A$ 的误差至多 $C m^{-3} e^{C L^2}D^{-\zeta}$。确实每个 $\Gamma(Y_\alpha,F)$ 及 $\Gamma(1_{\eta_A=\alpha},F)$ 的二次范数都至多 $C(L/m)^{3/2}$，由给定 $\xi$ 时的分隔和第 2 节 (4)，取半径为 $2L$ 及 $m/2$ 的两个半壁。正整数小半径用固定缓冲。对 $G$ 同样。余下式子是只读半径 $2D$ 内的两份近端与 $F,G$ 的 $\Gamma$ 乘积再作真实平均，系数和范数费用至多 $e^{C L^2}$，因分母是 $\xi$ 可测量可吸进近端。

以 $H_m$ 为 $i$ 正上方的高 $m$ 磁点除以 $g_m$ 后给定同心半宽 $\lfloor m/4\rfloor$ 立方壁的预测，再除以统一常数，取成绝对值至多一。这里高度相对 $\eta$。此读数递增，保留目标磁点在立方外的全部配对。由[真面平均秩一][rank]的平方量级和磁滑动，
$$
                       R(H_m,H_m)\asymp m^{-3}.                   \tag{10}
$$
确实底面为 $\xi$，近端 $\eta_i$ 是高一格的参考点，远端高度 $m+1$。同样对底面 $\eta$ 和其正侧第一层的近端有该下盖。对于 $H_m$ 的预测以上引理不变，只需把 $m$ 的几何缓冲减小固定倍数。

对更换后的 $Q_A$ 和 $R$ 均用真面平均秩一，近参考尺度为 $\lceil 2D\rceil$，远参考尺度 $\lfloor m/(8M)\rfloor$。在远端分别代入 $(F,G)$、$(H_m,H_m)$、$(H_{2m},H_{2m})$，得到三列。每列是固定的同一近端列向量乘远端系数，误差至多
$$
             C e^{C L^2} (D/m)^{3+\zeta'}
                        +C m^{-3}e^{C L^2} D^{-\zeta},
                        \qquad\zeta'>0 .
$$
取 $0<b<\zeta'/(3+\zeta')$，该式为 $O(m^{-3-\zeta''})$，$\zeta''>0$。由 (6) 与 (10)，原表每项 $O(m^{-3})$，参照元有正下盖倍 $m^{-3}$。取两行两列行列式，得
$$
 \begin{gathered}
 c_m(A)=Q_A(H_m,H_m)/R(H_m,H_m),\qquad
   |Q_A(F,G)-c_m(A)R(F,G)|\lesssim m^{-3-\zeta''},\\
                         |c_m(A)-c_{2m}(A)|\lesssim m^{-\zeta''}.
 \end{gathered}
$$
第二式中 $2m$ 也可换成 $[m,2m]$ 的任一整数。沿二倍步求和及填充中间整数，得到极限 $a(A-i)$，余量同一正幂。

对有限集先传 $m\to\infty$，由 (7)、(6)、(10) 得 $|a(A-i)-a(A_L-i)|\le C L^{-\tau}$。故可延拓到所有确定集合，且有第 1 节的连续模。对随 $m$ 改变的任意集合先用 (7) 取 $L=\lfloor(\log m)^{1/4}\rfloor$，再用上述一致误差，证明 (9)。

**统一正下盖。** 取 $H_m$，令 $v=E[H_m\mid\eta]$。由单键翻转公式，$\Delta_i v$ 与 $\operatorname{Cov}(H_m,\sigma_{(i,1)}\mid\eta)$ 双向可比，因为翻转的权是 $\exp(-2\beta_c\eta_i\sigma_{(i,1)})$，且 $v$ 递增。故 $E(\Delta_i v)^2\ge c m^{-3}$。给定 $\xi,\eta_{D_k(i)}$，用第 4 节的条件 Poincaré 及 (2)，付 $C k^{-\gamma}m^{-3}$ 就能把 $\Delta_i v$ 在二次均方下换成其条件均值。选大而固定的 $k$。因 $\Delta_i v\ge0$，给定 $\xi$ 后每份近端图样的概率至少 $c_k$，故
$$
                E[E(\Delta_i v\mid\xi)^2]\ge c' m^{-3}.
$$
这里用非负有限表 $\sum p_j u_j$ 的平方至少为 $(\min p_j)\sum p_j u_j^2$。在给定 $\xi,\eta_A$ 后再给其余 $\eta_{\ne i}$，全协方差分解第二项非负，因给定其余站时 $\eta_i$ 及 $H_m$ 的预测均递增，条件边际仍有 FKG。第一项为 $\Delta_i v$ 乘以有限能给出的正系数再平均。故 $Q_A(H_m,H_m)\ge c' m^{-3}$，对一切 $A$ 一致。由 (10)、(6) 得 $c\le a\le C$。


## 6　从任意过去到阶梯面

给定 $\eta_S,\xi$ 后，$F$ 的预测只需 $\mathcal P_S$。确实 $\eta_S$ 与 $\xi_{S^c}$ 已将高半空间和 $\xi_S$ 隔开。对有限 $S$，从 $\xi$ 起按给定次序揭晓各个 $\eta_i$。新增的条件均值是
$$
                     d_i^{A_i}(v)(\eta_i-p_i^{A_i})
                                   /\sqrt{1-(p_i^{A_i})^2}.
$$
按鞅正交得 $J_S-J_\varnothing=\sum_{i\in S}Q_{A_i}$。任意全序下的无限 $S$ 先限在有限盒，令盒子递增。对每个 $i$，历史沿递增集合恢复，条件均值在二次范数收敛。(6) 给可求和上盖，故等式仍成立。以 $w_i^2$ 控制 $Q_A,R_i$。对 $|i|\le m(\log m)^{\epsilon/4}$ 用 (9) 求和，对其余求尾，即得 (1)，缩小 $\epsilon$ 即可。

这里及下节同样可取 $F,G$ 只读 $[m/2,2m]$ 高度带中横向半宽 $Bm$ 的所有资料。前文从第 2 节起把 $v$ 换为 $E[F\mid\eta]$，改写只动底面，几何分离中的 $m$ 缩小固定倍数即可。特别 $H_m$ 允许作为远端。对全平面增益，仍有
$$
                    J_{\mathbb Z^2}-J_\varnothing
                     =\langle E[F\mid\eta],(1-T^2)E[G\mid\eta]\rangle .
$$

周期情形用如下固定整数横移 $z$ 的光滑性，
$$
             |R_{i+z}(F,G)-R_i(F,G)|\le C_z m^{-3-\eta_0}
                                                                    \tag{11}
$$
对某个 $\eta_0>0$ 成立。为证，取 $r=\lfloor m^b\rfloor$，$b>0$ 足够小，用真面平均秩一于近半径 $r$ 和远半径 $\lfloor m/(8M)\rfloor$，分别以 $i,i+z$ 作中心。近端同为高一格的自旋，所给主项是
$$
                   c_{r,m} E[\Gamma(X_r,F)\Gamma(X_r,G)] ,
$$
系数由平移不变性完全相同，且 $c_{r,m}\lesssim r^{-3}$，因为分子即两端分别高一格和高 $\lfloor m/(8M)\rfloor$ 的平方量级，分母则为 $(r/m)^3$ 量级。余项 $O((r/m)^{3+\zeta'})$ 已足够。把两中心的 $X_r$ 先给定同一处高 $r$、半宽 $\lfloor r/4\rfloor$ 的立方壁，预测一致有界，预测差按[格磁差分][diff]至多 $C_z/r$。它们距底面正距，代替后条件协方差不变。用两半壁赔率 (4)，该差与任一远端的条件协方差二次范数至多 $C_z r^{-1}(r/m)^{3/2}$，故两主项之差至多 $C_z m^{-3}/r$。这证明 (11)。

令 $P$ 是严格先于原点的水平字典序半面，$U$ 是 $S$ 的一个周期胞。由 (1)、(11)，
$$
 h(S)=\frac1{|U|a(P)}
                \sum_{i\in U\cap S} a\big(P\cap(S-i)\big).         \tag{12}
$$
确实按周期胞平均权重，有限平移只付 (11) 的代价，远尾同前。再与完整提升的同一公式比较。可取 $\epsilon$ 与 $S$ 无关，误差常数允许依赖周期。对任一 $F$，$J_S(F,F)$ 随 $S$ 增大单调，因为可以一直保留整张 $\xi$。对原点上方的 $H_m$，全平面增益至少 $c/m$。一方面 (10) 对 $|i|\le m$ 仍有同阶下盖，使用结果库 $\texttt{wall-to-height-covariance-bounds}$ 和 $\texttt{wall-root-amplitude-second-moment}$ 在水平位移不超过高度时的一致比较。另一方面 (1) 与正系数下盖可用。故 $0\le h\le1$，而且 (12) 不依赖计算时采用哪种平移不变的全序。

## 7　互补粗糙面的有效高度之和严格超过一

取 $S=l\mathbb Z^2$，$l$ 大而固定。令 $F=H_m$ 为上节原点远端读数，$\theta$ 为关于高度 $-1/2$ 的反射，$F^-=\theta F$，$v=E[F\mid\eta]$。分隔与反射给出
$$
 \begin{aligned}
 \|E[F-F^-\mid\mathcal P_S]\|_2^2
     &=J_S(F,F)+J_{S^c}(F,F)-2\langle v,Tv\rangle\\
     &=\big(h(S)+h(S^c)-1\big)\langle v,(1-T^2)v\rangle
                       +\|(1-T)v\|_2^2+o_l(1/m).
 \end{aligned}                                                      \tag{13}
$$
$v$ 保留至少 $m/2$ 步非负谱平滑，故 $\|(1-T)v\|_2\le C/m$，且 $\langle v,(1-T^2)v\rangle\le C/m$。将 $F^-$ 先投至 $\xi$ 再投至阶梯面，同样由分隔合法。于是左侧的平方根与
$$
                 \|E[F-E(F\mid\xi)\mid\mathcal P_S]\|_2
$$
之差至多 $C/m$。

置 $\mathcal C=\sigma(\xi_{S^c})$。给定 $\mathcal C$ 后 $\eta_i$、$i\in S$ 的协方差矩阵算子范数有共同上盖。详细证明如下。先给 $\xi$ 全部记录，按[条件方差稿 (4)](cap.md)，$\eta_i$ 的协方差绝对行和有界。留下的均值函数 $m_i(\xi)=E[\eta_i\mid\xi]$ 满足 $\|\Delta_j m_i\|_\infty\le C(1+|i-j|)^{-2-2\kappa}$，由单键翻转和同一贴壁界。最后还需要空洞站 $\xi_S$ 给定 $\mathcal C$ 后的单站 Poincaré 上盖。

对这些空洞站，单站条件概率在只改另一空洞站 $j$ 时的变化至多 $C(1+|i-j|)^{-2-2\kappa}$，因底面图样间的两站对数赔率是两侧半空间赔率相加，远站没有直接键。各行各列在 $S$ 上去对角求和至多 $C l^{-2-2\kappa}<1/2$。这给出均匀单站方差上盖，简证如下。先在有限个空洞上固定其余图样。每站速率一热浴，同站同钟且同一均匀数作阈值更新，期望 Hamming 距离以至少 $1/2$ 的指数率下降。因为每处不一致自身被更新时原代价消失，其余站被此处导致的新不一致速率之和至多 $1/2$。故热浴半群使 Lipschitz 半范数按同一速率收缩，作用到任何非常数本征函数即得谱隙至少 $1/2$。谱分解给方差上盖。无限空洞尾平凡由给定 $\mathcal C$ 后远壁改动的去实场单臂上盖，可按[条件方差稿第 3 节](cap.md)耗尽。应用于有限和 $\sum_i b_i m_i$，由梯度矩阵绝对行列和有界，得其方差至多 $C\sum_i b_i^2$。这证明了所需协方差上盖。

由此在给定 $\mathcal C$ 的二次空间对中心化 $\eta_i$ 用 Bessel，得
$$
 \|E[F-E(F\mid\xi)\mid\mathcal P_S]\|_2^2
       \ge c\sum_{i\in S,\ |i|\le m}
            E\big[E[\Gamma(\eta_i,F)\mid\mathcal C]^2\big].         \tag{14}
$$
$\Gamma$ 仍是给定整面 $\xi$ 的协方差。由单键翻转与单调性，$\Gamma(\eta_i,F)\ge c\,\Delta_i E[F\mid\xi]\ge0$。对 $b(\xi)=E[F\mid\xi]$，$E(\Delta_i b)^2\ge c m^{-3}$ 于 $|i|\le m$，理由同 (10) 及第 6 节末。$\Delta_i b$ 不读 $\xi_i$，其他空洞离 $i$ 至少 $l$，故刚才的条件 Poincaré 和 (2) 给
$$
                  E\operatorname{Var}(\Delta_i b\mid\mathcal C)
                                  \le C l^{-\gamma}m^{-3}.
$$
这里 (2) 的底面平移至 $\xi$，$m\ge2l$ 即可。取 $l$ 足够大，(14) 每项至少 $c' m^{-3}$。于是 (13) 左边至少 $c''/(ml^2)$，先固定 $l$ 再令 $m\to\infty$，得到第 1 节的严格不等式。

## 8　精确闭合的形状增量与孤立两端

$a$ 满足一组不带余量的闭合等式。写 $a_i(A)=a(A-i)$，则任意 $i,j\notin A$，$i\ne j$，
$$
             a_i(A)+a_j(A\cup\{i\})
                      =a_j(A)+a_i(A\cup\{j\}).                     \tag{15}
$$
确实对 $J_{A\cup\{i,j\}}-J_A$ 从两条次序各作两次鞅分解，对每一项单独用 (9)。两点的远读数取同一份 $H_m$，由 (10)、(11)，$R_i,R_j$ 除以同一份 $R_i$ 后均趋于一。故 (15) 精确成立。特别在有限集合上，$a_i$ 是一份平移不变集合函数的增量，函数在空集取零，按任何次序加点求和定义。

写 $A_*=\mathbb Z^2\setminus\{0\}$。两个孤立端有不同的响应，
$$
 \begin{aligned}
 \lim_{l\to\infty} l^2 h(l\mathbb Z^2)
                          &=a(\varnothing)/a(P),\\
 \lim_{l\to\infty} l^2(1-h((l\mathbb Z^2)^c))
                          &=a(A_*)/a(P),\\
                           a(\varnothing)&>a(A_*)>0 .
 \end{aligned}                                                      \tag{16}
$$
第一式用 (12) 和连续模。第二式从 $(l\mathbb Z^2)^c$ 已全部提升出发，再用字典序提升剩余的站。其近端系数为 $a((l\mathbb Z^2)^c\cup(P\cap l\mathbb Z^2))$，周期平均后除以 $l^2a(P)$。这是 (1) 中先排完补集再排其余点，整体次序在周期平移下不变。取极限即得。最后严格号来自第 7 节。故形状增量虽可积，绝不能以统一单站代价代替。式 (16) 的两个极限都先按固定周期取得远距离系数，再扩大周期。

全程没有将粗糙分隔面当作平面传递的整数幂。互补面的额外代价来自它们保留了区分上下两份远场的资料，即 (13) 左边。这里给的是单层有效位移，未得到该方向跨许多层的总耗散，更没有给剪切的球面反向等号。

[rank]: ../../20261211-ising-c4-03-even-channel/annealed.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[diff]: ../../20261213-single-source-dynamics/work/difference.md
