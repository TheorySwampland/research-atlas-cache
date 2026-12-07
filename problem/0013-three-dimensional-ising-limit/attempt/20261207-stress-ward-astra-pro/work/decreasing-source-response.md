# 上磁窗下降区内两个磁端放置的同号幂下界

沿用[成对格层](paired-source-layer.md)的实际两窗、原完整四次和六次、$q=e_1,n=e_3$ 以及 $R/A_R^2$ 的体项单位。取[磁接触记录尺度](source-layer-cancellation.md)，记 $a_R=\chi_R/R^3$。因 $g$ 是非零、非负、光滑紧支的上磁窗，存在一个固定开盒 $V$，其闭包在上窗内，其上 $\partial_qg\le-\delta<0$。可将 $V$ 缩小使该界在其固定邻域仍成立。令 $B_{i,R}(V,K)$ 是原物理上半空间中只保留
$$
 X/R\in V,\qquad 1\le |(y-X)_q|\le K,\qquad
 |(y-X)_\perp|_\infty\le K
$$
的读数，$y$ 为上磁端，$z$ 仍带原下窗 $f$。所有键及所有原系数都保留。存在只依固定磁窗及 $V$ 的 $\tau>0$，使得对任意 $K\to\infty$、$K\le\tau R$，有
$$
 -(B_{4,R}+B_{6,R})(V,K),\quad B_{6,R}(V,K),\quad -B_{4,R}(V,K)
       \ \ge c T_{\lfloor\eta\sqrt K\rfloor}\ \gtrsim K^{1/6},
 \qquad T_j=\sum_{s\perp q,\ |s|_\infty\le j}G(s).                 \tag{1}
$$
例如 $K=\lfloor\tau R\rfloor$ 给 $c_\tau R^{1/6}$，对应固定宏观的原锚点与端点区域。这里同时计入两种端点放置。原上窗导数在下降区内取负，含近端窗格差的放置与接远端的放置都让完整体项降低。这个局部读数可以从原和逐项扣除。

## 对有限距离的远磁端作望远镜

取 $u_k=s-kq$，$s\perp q$，$v=z-X$，$\theta$ 为过锚点的 $q$ 镜。沿用[成对层 (2)](paired-source-layer.md)的
$L_M(k,s;v)=\langle(\sigma_{-q}-\sigma_q)\sigma_0(\sigma_{u_k}-\sigma_{\theta u_k})\sigma_v\rangle/2\ge0$。
固定 $s$，设 $F_j(v)=\operatorname{Cov}(\sigma_{-q}\sigma_0,\sigma_{u_j}\sigma_v)\ge0$。对任意非负有界支撑权 $b(v)$，记 $W(v)=[b(v)+b(\theta v)]/2$。展开 $d$ 和奇投影，用反射合并同类，再把正侧的轴键平移 $-q$。真空项在每个有相同外端的键差内抵消，精确得到
$$
 \sum_v b(v)L_M(k,s;v)
   =\sum_v\big[W(v)F_k(v)-W(v+q)F_{k+1}(v)\big].                    \tag{2}
$$

在 $f>c_f>0$ 内部固定一个正体积小闭盒，令 $D_0$ 为其在 $R$ 倍坐标下的格点，$D_j=D_0+\{lq:|l|\le j\}$。将 $\tau$ 选小，使 $D_j$ 直至 $j=K+1$ 均在 $f(\cdot/R)\ge c_f$ 内。取
$b_j(v)=c_f {\bf1}_{X+v\in D_j}$，$W_j(v)=[b_j(v)+b_j(\theta v)]/2$，$I_j=\sum_v W_j(v)F_j(v)$。$D_j$ 的两端同时外扩一步，故 $W_{j+1}(v)\ge W_j(v+q)$，反射后的盒也满足这一包含。利用 $L_M,F_j\ge0$，在 (2) 中各层分别用 $b_k$ 作下界，得到
$$
 \sum_{k=j}^K\sum_v f((X+v)/R)L_M(k,s;v)\ge I_j-I_{K+1}.            \tag{3}
$$
这里原下窗始终用于实际读数。内盒只用于估计它的下界。

两份反射下窗的支撑及一步包络都与原点保持固定宏观距离。其上 $G(v),G(v+q)\asymp a_R$ 且 $|G(v+q)-G(v)|\le C a_R/R$。上界用[原磁二点格差](translation-current-estimate.md)。下界可直接由轴向谱正性推出：记 $Q(j)=G(jq)$，在记录尺度 $N=R-2$ 有 $Q(N)\ge ca_R$、$Q(\lfloor N/2\rfloor)\le Ca_R$。$Q$ 的对数凸性给每个固定 $b>1$ 都有 $Q(\lceil bR\rceil)\ge c_ba_R$（以跨度 $N-\lfloor N/2\rfloor$ 将相邻比值向右比较）。取 $b$ 大于两窗相对位移的最大一范数除以 $R$，由 MMS 即得所需下界。于是 $m_j=\sum_vW_j(v)G(v)\asymp M_R:=R^3a_R$，一致于 $X/R\in V$、$j\le K+1$。

令 $P_j(s)=G(u_j)+G(u_j+q)$。Lebowitz 上界给 $0\le F_j(v)\le C a_RP_j(s)$ 于上述支撑。因此 $I_{K+1}\le C M_R P_{K+1}(s)$。四源开关的交叉配对行列式下界给
$$
 F_j(v)\ge G(u_j+q)G(v)-G(u_j)G(v+q).
$$
该式容许带标签的重根，见[成对层 (5)–(6)](paired-source-layer.md)。$G(u_j+q)-G(u_j)\ge0$，故
$I_j\ge c M_R[G(u_j+q)-G(u_j)]-C M_R G(u_j)/R$。

取 $m=\lfloor\sqrt K\rfloor$，$J=\lfloor\eta m\rfloor$，$\eta$ 固定且充分小。因 $L_M\ge0$，在 $k$ 重计数的三角和中只取 $1\le j\le m,\ j\le k\le K$。使用 (3)，在 $|s|_\infty\le J$ 求和。除以 $M_R$ 的结果下界为
$$
 c T_J-\sum_{|s|_\infty\le J}[c G(s-mq)+C mP_{K+1}(s)]
       -\frac{C}{R}\sum_{|s|_\infty\le J}\sum_{j=1}^{m}G(s-jq).
                                                                    \tag{4}
$$
第一项后的方括号之和按[滑动红外估计](flat-flux-exhaustion.md)至多 $C\chi_J(1/m+m/K)$，而 $T_J\ge\chi_J/(2J+1)$。最后的双和至多 $\chi_m\le C_\eta\chi_J$。选定 $\eta$ 后，其系数乘上后相对于 $T_J$ 的费用为 $O_\eta(J/R)=o(1)$，故 (4) 至少为 $c' T_J$。全程没有将远端换成 IIC 极限。原模型的 $\chi_J\gtrsim J^{4/3}$ 给出 (1) 中的幂。

## 合回原四次、六次及分裂

对 $X/R\in V$、$|s|_\infty,k\le K$，先将 $\tau$ 取小，两个上端位置 $X+s\pm kq$ 之间全段均在 $\partial_qg\le-\delta$ 的邻域内，所以原窗格差至多 $-2\delta k/R$。下端接普通腿时，[原星算符比较 (2)–(3)](paired-source-layer.md)给完整四、六次合计的核为该格差乘 $L_Q\ge cL_M$，六次为同一格差乘 $-L_6$，其中 $L_6\ge cL_M$。将 (4) 的估计乘回 $M_R/A_R^2$ 再累加 $X$；由于 $\sum_{X/R\in V}M_R\asymp R^6a_R=A_R^2$，仅此近放置已给三项下界。对另一放置，$z_q<X_q$，普通上端不在锚点，原完整合计逐点非正、六次逐点非负，如[原删图核](reflected-ursell-response.md)。四次等于合计减六次，故这第二笔也加强三个号。由此得 (1)。

当 $K=o(R)$ 时，同一区域的**近放置**还可看清四次分裂的尺度。沿 [三槽原分裂的系数比较 (6c)–(6d)](paired-source-layer.md)，对所有 $k,s$，在负侧以 $D_k(s)=G(s+(k-1)q)-G(s+(k+1)q)$ 计的有向分裂幅度介于 $cD_k(s)G(v)$ 与 $CD_k(s)G(v)$ 之间，对充分大的 $R$ 一致成立。这里只对远端的有限种固定星槽使用磁 IIC 比值，其误差至多 $o(1)D_k(s)G(v)$。将原窗的负格差乘回，该放置的四次分裂为 $-\Theta(\chi_K)$。内立方盘的下界正是 (6d) 中 $|s|\le\eta'K$ 的三角和，上界可放宽到整平面。另一方面，[有限距离近放置上界 (7)](cut-avoidance-bound.md)的证明对原格差的绝对值取非负包络，该包络同样涵盖这里的子区域，故本区域完整近放置四次为 $o(\chi_K)$。其六点全连通部分补回正的 $\Theta(\chi_K)$，仍留下绝对值至少 $c K^{1/6}$ 的负读数。这里 $o(\chi_K)$ 的上界用近根避让，(1) 的下界独立于该输入。

若原完整四、六次体项在 Ward 单位是 $o(1)$，在这一条件下，所选区域的原补集必须有正的读数，并以绝对 $o(1)$ 的精度补回 $-(B_{4,R}+B_{6,R})(V,K)$。式 (1) 给出该补偿的幂下界。它不确定补集的实际读数。

## 用末层的避让率扩大横向盘

若再采用[两根相邻的真实电流避让率](fixed-root-cancellation.md) $\epsilon(l)\to0$，可在同一个固定宏观区内增强 (1)。在 $F_{K+1}(v)$ 中，局部键仍是 $(-q,0)$，两外端分别离它至少 $K-O(1)$ 和 $cR$。在四源开关上界的两种跨配对中，两个近根不并合的概率均至多 $\epsilon(\lfloor c_0K\rfloor)$，故 (4) 中的 $C m P_{K+1}(s)$ 可换成 $C m\epsilon(\lfloor c_0K\rfloor)P_{K+1}(s)$。这一步只用于三角和的末层。置
$$
 e_K=\max\{K^{-1},\epsilon(\lfloor c_0K\rfloor)\},\qquad
 m=\lfloor\sqrt{K/e_K}\rfloor,\qquad J=\lfloor\eta m\rfloor .
$$
有 $m\le K$。在 (4) 的相同格点求和中，方括号损失除以 $T_J$ 至多是 $C J(1/m+m e_K/K)\le C'\eta$。最后一项损失至多 $C\chi_m/(R T_J)\le C_\eta J/R$。先取 $\eta$ 足够小，再把固定的 $\tau$ 取得足够小，即能对所有 $K\le\tau R$ 同时吸收这两项。恢复原窗和两种放置，得到
$$
 -(B_{4,R}+B_{6,R})(V,K),\quad B_{6,R}(V,K),\quad -B_{4,R}(V,K)
       \ \ge c T_J\ \ge c'(K/e_K)^{1/6}.                            \tag{5}
$$
特别在 $K=\lfloor\tau R\rfloor$，这三个正量除以 $R^{1/6}$ 均趋于无穷。增强因子只取决于原相邻根避让，不需要其幂次速率。
