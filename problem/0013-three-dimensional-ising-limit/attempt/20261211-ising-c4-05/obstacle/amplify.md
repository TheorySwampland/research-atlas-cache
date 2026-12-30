# 悬浮正钉的最深点响应可把场律差别放大到指数级

**条件证明，Comparator C 的等价判据。** 允许零层的正壁上方有悬浮的正硬钉盒，盒下方不接柱。用[两洞的反向投影](pair.md)、[中心片稿 (4)](disk.md)、[局部平壁 (2)、(4)](../edge/flat.md)、[柱并稿 (1)、(3)](../hull.md)，以及 t13v 的[有序投影 (1)](../../20261211-ising-kac-fold/extremal/order.md)、[同尺寸盒的场律识别 (1)–(7)](../../20261211-ising-kac-fold/extremal/capacity.md)与 t13s 的[固定正盒极限 (1)](../../20261211-tangent-uniqueness/box/fixed.md)。最后从方差归一化切线唯一性到 C 用[量词换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。

## 几何和读数

记 $u=(0,1)$，$z_t=(0,t)$，$T_t=\sigma_{z_t}$，$L_t=\Gamma_+(u,z_t)$。对有限钉集 $E$ 定义
$$
        b(E)=\lim_{t\to\infty}\Gamma_{+,E}(\sigma_u,T_t)/L_t .
$$
正壁高度记为零，$b(\varnothing)=1$。若未钉的根通过未钉站和上方相通，则 $b(E)>0$。确实可沿固定有限路径到达一个高于全部钉点的站，二值中转和有限能支付一个有限因子，再按 GHS 用移高至最大钉高的整面下盖。极限存在用[柱并 (1)](../hull.md)和一次加钉。

每个模板 $P$ 为一份非空的等大整数格胞立方体并，各块有正间距。水平以 $[i,i+1)$ 为胞，竖向以 $(j-1,j]$ 为胞，按此方式把模板放大 $r$ 倍，所有格胞填满，记 $P^{(r)}$。故 $(P^{(r)})^{(q)}=P^{(qr)}$。模板满足
$$
        |i-(d,0)|_\infty\le\epsilon_0 d,\qquad
                   2\le j\le\epsilon_0 d
             \quad((i,j)\in P) .                                   \tag{1}
$$
$d$ 为某个正整数，$\epsilon_0>0$ 是统一足够小的常数。可取所有满足条件的可数模板。尤其支撑离壁有正距，不接触根上方的竖轴。

取任意正整数列 $q_N$，每个 $N$ 选 $N$ 个正整数
$$
     r_1<\dots<r_N,\qquad
     r_1\to\infty,\qquad \min_{k<N} r_{k+1}/r_k\to\infty
                      \quad(N\to\infty),
$$
记 $U_N=\bigcup_{k=1}^N P^{(r_k)}$，各 $r_k$ 允许随 $N$ 改变。则
$$
 \boxed{\quad
  \text{Comparator C}\quad\Longleftrightarrow\quad
  \frac{1}{N}\log\frac{b(U_N^{(q_N)})}{b(U_N)}\longrightarrow0
       \quad\text{对每个固定 }P\text{ 及上列所有选择。}
 \quad}                                                             \tag{2}
$$
如果 C 失败，对某个**固定**模板，允许预先任意指定最小尺度、倍率 $q_N$ 和相邻尺度比的下限，仍能选出 $U_N,q_N$ 使对数差绝对值至少 $c_P N$。证明不要求两条实际切线同时回返，也不需要场有尺度律。尚未排除 (2) 右边的指数分离。

## 一个模板的最深点响应

先取 $A=P^{(r)}$，$D=rd$。记 $s$ 为装入以 $((D,0),0)$ 为心半盒的半宽。若 $s\le D/C_*$，则
$$
   1-b(A)= C(A)J((D,0))
             [1+O((s/D)^\gamma+D^{-3})].                          \tag{3}
$$
确实，对 $\{u\}$ 和 $A$ 用[两份清洁补钉 (4)](../edge/flat.md)的完整平壁情形，也可直接用[远距式 (1)](pair.md)。设 $m=E_+\sigma_u$，$m_A=E_{+,A}\sigma_u$，左边的容量混差是 $1/(1+m)-b(A)/(1+m_A)$，右边是 $C(A)J((D,0))[1+O((s/D)^\gamma)]/(1+m)$。将 $\sigma_u-m$ 和 $A$ 的中心化归一权分别投影到两个半宽 $\lfloor D/8\rfloor$ 半盒的侧顶壁，由[两洞稿 (3)](pair.md)得 $|m_A-m|\le C C(A)D^{-6}$，故 (3) 成立。由 $C(A)\le C s^3$ 及 $J\asymp D^{-3}$，可固定 $\epsilon_0$ 足够小使 $1/2\le b(P^{(r)})\le1$ 对所有 $r$。对固定 $P$，$1-b(P^{(r)})$ 还一致有正下界，取内含的一段长度与 $r$ 可比的竖线，按下段或[单柱下盖](../hull.md)中的清洁盒论证即可。

## 只要所有单模板响应收敛，就有 C

取任意两份全格的同尺寸有理立方并 $K,K'$，各份内部等边长、两两正距。先通分成整数格胞模板，放在半宽 $s_0$ 的公共盒内。平移至高度 $H$，再水平平移 $(d,0)$，$s_0\ll H\ll d$，两份用同一组参数。记所得模板为 $P,Q$，满足 (1)。设 $\mathfrak c(K^{(r)})$ 是**无壁原全格**的正钉磁荷，即原格给定全部钉为正后的远点磁化除以原格二点的极限。则
$$
    C(P^{(r)})=\chi(\sigma_{(0,rH)})\,
            \mathfrak c(K^{(r)})
              [1+O_{K}((s_0/H)^\gamma)] .                          \tag{4}
$$
这里 $\chi$ 为[两洞稿 (2)](pair.md)的正壁远端泛函。证明在位置 $((rd,0),rH)$ 周围半宽 $rH/3$ 的完整盒中，用[有序投影 (1)](../../20261211-ising-kac-fold/extremal/order.md)作用于原全格按 $K^{(r)}$ 全正而归一的指标。与 $T_t$ 的协方差投影误差相对中心点协方差至多 $C(s_0/H)^\gamma/g_{r s_0}$，见[同尺寸稿 (3)](../../20261211-ising-kac-fold/extremal/capacity.md)。该指标在正壁下均值为 $1+O((s_0/H)^\gamma)$，用[全格相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)后按完整盒壁图样取平均。原全格磁荷由一枚内立方下盖于 $c_K/g_{r s_0}$，因此可取相对误差。固定 $r$ 送 $t$ 到无穷时，中心的水平位移不影响 $\chi$，得 (4)。

由 (3)、(4)，
$$
 \frac{1-b(P^{(r)})}{1-b(Q^{(r)})}
   =\frac{\mathfrak c(K^{(r)})}{\mathfrak c((K')^{(r)})}
       \left[1+O_{K,K'}((s_0/H)^\gamma+(H/d)^\gamma+D^{-3})\right].
                                                                        \tag{5}
$$
若所有单份 $b$ 有极限，固定 $H,d$ 的左边有极限。再令 $H$ 及 $d/H$ 趋无窮，右边原全格磁荷比分别在所有切线上相同。整数通分只把物理尺度列沿相应整数缩放，实尺度改成最近的公分母倍数用[对数尺度连续性](../../20261211-tangent-uniqueness/transport/mesh.md)及[硬钉极限 (1)](../../20261211-ising-kac-fold/extremal/capacity.md)。因此[同尺寸盒识别](../../20261211-ising-kac-fold/extremal/capacity.md)给 C。

## 从 C 到每个单模板

若 C 成立，$b(P^{(r)})$ 对每个固定 $P$ 都有极限。取 $0<\rho\ll1$，以 $Q_r$ 表高度从 $\lfloor\rho r\rfloor+1$ 到 $2\lfloor\rho r\rfloor$、水平以原点为心、边长 $\asymp\rho r$ 的小正立方。$r$ 足够大。用[局部平壁 (2)](../edge/flat.md)，
$$
   \frac{C(A\cup Q_r)-C(A)}{C(Q_r)}
                        =b(A)[1+O_P(\rho^\gamma)].                  \tag{6}
$$
这里 $A=P^{(r)}$。$C(Q_r)\asymp (\rho r)^3$，上界用半盒，下界只留中间一段竖线，照[单柱下盖](../hull.md)的证明，未用到该线以下也钉正。

固定 $\rho$，取 $t=\lfloor Lr\rfloor$，$L$ 充分大。按[柱并 (3)](../hull.md)，(6) 左边可由
$$
         \frac{E_{+,A\cup Q_r}T_t-E_{+,A}T_t}
              {E_{+,Q_r}T_t-E_+T_t}
$$
逼近，误差 $O_{P,\rho}(L^{-\gamma})$，分母有 $c_{\rho,L}g_r$ 的下盖。各磁化乘方差单位 $u_r\asymp1/g_r$ 后收敛。具体地先将无限平壁换为下方半宽 $Mr$、厚 $Mr$ 的正钉长方体，$M\gg L$。在 $T_t$ 附近半宽 $Mr/4$ 的共同条件核中，用实场边界影响比较与原全格单臂，误差至多 $C g_{Mr}$。送 $M$ 至无穷后该误差除以 $g_r$ 趋零。固定 $M$，各钉盒互相保持正的物理间距，且离 $T_t$ 有固定正距。[固定钉盒 (1)](../../20261211-tangent-uniqueness/box/fixed.md)给远处的磁窗收敛。单点可用物理半宽 $\eta$ 的小盒平均替代，未归一误差 $O_{P,\rho,L}(\eta^\gamma g_r)$。在 $T_t$ 周围完整盒中对全正条件与翻号的全负条件作有序耦合，近处两点先用半宽 $O(\eta r)$ 的内盒预测，磁荷均为一，上确界至多 $C g_{\eta r}$，再用有序投影 (1) 即得。磁窗的一致可积性也可由无场预测和共同实场协方差上盖得到。先送 $r$，再送 $L$，最后送 $\rho$ 至零，证毕。

## 多档乘积

记 $m_N=\min_{k<N} r_{k+1}/r_k$。由最远的模板开始逐个加到最近。对有限外背景 $F$ 在距原点 $D_1$ 以外，新正钉模板 $A$ 位于半径 $R$ 到 $C_P R$ 的环内，$D_1\gg C_P R$。则
$$
          b(F\cup A)=b(F)\,[b(A)+O_P((R/D_1)^\gamma)] .           \tag{7}
$$
这是[高段稿 (4)](disk.md)的证明，不需要高段几何。只需 $A$ 离中心至少 $R$，其归一指标递增且裸壁均值为一。把标准根投到半宽 $R/4$ 壁，其中心化预测加上 $CR^{-3}$ 后为非负递增，与 $A$ 的指标相乘仍递增。该稿 (4) 的所有配对和分母估计随即成立。

由于单模板 $b$ 至少为 $1/2$，有
$$
 \begin{split}
  \frac1N\log\frac{b(U_N^{(q_N)})}{b(U_N)}
       &=\frac1N\sum_{k=1}^N [f(q_N r_k)-f(r_k)]
                    +O_P(m_N^{-\gamma}),\\
              f(r)&=\log b(P^{(r)}).
 \end{split}                                                         \tag{8}
$$
误差与 $q_N$ 及两个联合读数本身的大小无关。若 C 成立，单模板收敛且 $r_1\to\infty$，故 (8) 趋零。

## 一次选定所有档的放大倍数

若 C 失败，(5) 给一份固定 $P$，使有界数列 $f(r)$ 不收敛。选 $\eta>0$ 及任意大两组 $s_1<\cdots<s_N$，$t_1<\cdots<t_N$，使每组最小尺度与相邻比都超过任意预定下限，且 $f(s_j)-f(t_j)\ge 4\eta$。

存在任意大的同一正整数 $q$，使
$$
     \sum_{j=1}^N \big[f(s_j)-f(qs_j)+f(qt_j)-f(t_j)\big]
                           \ge 2\eta N .                            \tag{9}
$$
确实，取所有 $s_j,t_j$ 的素因子表 $p_1,\ldots,p_l$。固定大整数 $q_0$，令 $q=q_0\prod_i p_i^{e_i}$，$e_i$ 独立均匀于 $0,\ldots,K-1$。对任一表内数 $w$，把指数盒平移其素因子指数组，在乘 $q_0$ 后的两个乘积律总变差至多 $\sum_i v_{p_i}(w)/K$。固定 $N$ 及两表后取 $K$ 足够大，$|E f(qw)-E f(q)|\le\eta$ 同时成立，故 (9) 左边期望至少 $2\eta N$。

于是要么 $s$ 组的反向和至少 $\eta N$，要么 $t$ 组的正向和至少 $\eta N$。取相应的一组作为 $r$ 表，令 $q_N=q$。由 (8) 得到绝对值至少 $\eta/2$ 的归一对数差，完成 (2)。取更大的两表再删去不合方向或差额过小的档，也可保证最终每档都同向且差额一致离零。
