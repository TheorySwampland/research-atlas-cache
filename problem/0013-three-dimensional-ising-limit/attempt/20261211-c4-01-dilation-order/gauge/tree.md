# 分离树上带局部代价的精确三次幂

ising-01 · Lacia。接 09 端的[精确三次幂缺口 (H)][gap]及[分胞代价 (1)–(3)][cell]。新候选。采用[共同主项 (1)–(2)](relay.md)及所引模型输入。本页的幂次是三，代价指数严格大于二。树要有预先给定的正间隙，全部常数可依赖该几何。尚无任意密铺形状的此式。

## 结论

取[共同主项](relay.md)的有根分离树及其记号。$C$ 遍历非空父盒，根也在内。令
$$
 p_i=\tanh h_i,\quad M=\sum_i p_i,\quad
 Q=Q_{\mathrm{根}},\quad E_C=\sum_{i\in C}p_i\partial_{p_i}Q_C,\quad
 E=E_{\mathrm{根}},\quad q_C=g_{r_C}Q_C .
$$
$r_C$ 为盒半径。$p_i=1$ 处取左导数，$E_C$ 在子胞单独的场上重算。存在 $\sigma>0,\ \Lambda<\infty$，不依赖树高、各剂量和活跃位置，令 $p=2+\sigma$，则对每枚非零非负表有
$$
 \boxed{\qquad
      E+\Lambda\sum_C q_C^p E_C\ \ge\ \frac{Q^3}{M^2}.
       \qquad}                                                     \tag{1}
$$
把和项换到右边即给[缺口 (H)][gap]所需型式，条件是已有加权导数总和上盖 $O(t^3 M)$。这里使用**和**，只逐胞给单项上盖尚不够。[分胞代价 (1)][cell]自身的方向导数给和，不必先放松到该稿 (3)。任一子树都可单独使用 (1)，仍须从该节点到叶保留各父盒的代价。

## 截断单步损失

先取 $0<p_i<1$，零站删掉。写 $a_C(i)=\partial_{p_i}Q_C$，它是 $b_C(i)$ 除以 $1-p_i^2$。若 $D=D(i)$ 是 $C$ 中含 $i$ 的第一层孩子，记
$$
 R_C(i)=\log(a_D(i)/a_C(i)),\quad
 S_C=\sum_D Q_D,\qquad L_C=\log(S_C/Q_C).
$$
由[共同主项 (1)–(2)](relay.md)，有固定 $A,c>0$ 使 $0\le R_C\le A q_C^2$，且在 $q_C\le c$ 时
$$
         \int R_C\,d\nu_C\le (3+A q_C^\eta)L_C .                  \tag{2}
$$
确实误差中的 $\omega$ 正由 $L_C\ge c' q_C^2\omega$ 支付。$\nu_C$ 是从该节点起按孩子荷占比下行的路径概率。

取 $0<\sigma\le\eta$。可固定 $\Lambda$ 足够大，使在每一节点都有
$$
  \int \left[R_C-\log(1+\Lambda q_C^{2+\sigma})\right]_+\,d\nu_C
                         \le 3L_C .                                \tag{3}
$$
先在小 $q_C$ 区间用
$$
       [R-d]_+ \le R\,(1-\min(1,d/(Aq_C^2)))\quad(0\le R\le A q_C^2).
$$
选一个初始 $\Lambda$ 使 $\Lambda/(2A)>A/3$，再缩小 $c\le1$ 使 $\Lambda c^{2+\sigma}\le1$。于是 $\log(1+\Lambda q_C^{2+\sigma})\ge\Lambda q_C^{2+\sigma}/2$，配合 (2) 得 (3)。余下 $q_C\ge c$ 时，由整盒单臂上盖 $q_C\le C_0$，增大 $\Lambda$ 到让对数超过 $A C_0^2$ 即可，增大时小 $q_C$ 范围的不等式只会变强。

## 将额外导数沿路相加

对过站 $i$ 的任意胞 $C$ 定义
$$
     A_C(i)=a_C(i)+
          \Lambda\sum_{\substack{U\subseteq C,\ i\in U\\U\ {\rm 父盒}}}
                    q_U^p a_U(i).
$$
求和含 $C$ 本身，末盒没有额外项。于是
$$
 \frac{A_C(i)}{A_D(i)}
    =1+\frac{a_D(i)}{A_D(i)}
          \left[(1+\Lambda q_C^p)e^{-R_C(i)}-1\right]
    \ge \exp\{- [R_C(i)-\log(1+\Lambda q_C^p)]_+\}.
$$
末站 $a_{\{i\}}(i)=1$。写 $\nu=\nu_{\rm 根}$、$A(i)=A_{\rm 根}(i)$、$T(i)=\sum_{C\ni i}L_C$，最后的和只过父盒。条件在路径已经到达 $C$ 时，下方按 $\nu_C$ 分布。对上式取对数、按路径相消并用 (3) 即得
$$
                          E_\nu\log A(i)\ge -3 E_\nu T .
$$
路径概率本身精确为 $\nu(i)=p_i e^{-T(i)}/Q$。故 Jensen 给
$$
 \frac{\sum_i p_i A(i)}Q
       = E_\nu[A(i)e^{T(i)}]
       \ge \exp[-2 E_\nu T]\ge (Q/M)^2 ,
$$
其中 $E_\nu e^T=M/Q$。左边的分子正是 (1) 左边。每张有限表都可让任意一批 $p_i$ 趋于一，分母是相应正钉事件经正归一的概率，导数按有限表分式连续。因而包括硬钉。

## 切线上的限制

若在给定实际切线上将支撑限于这样的无限分离树，每层的保留胞数为 $N$，$B,N$ 固定，每枚父盒中均保留 $N$ 枚孩子，$d=\log_B N>2\beta$，可用自然等权概率 $\lambda$。$\beta<3/4$ 是[滑动上幂][power]。在此树上取 $h$ 为相对 $\lambda$ 的有界非负密度，$M=\int h\,d\lambda$，$Q_C=Q_X(h\lambda|_C)$，$E_C=\partial_s|_{s=1}Q_X(s h\lambda|_C)$，$q_C=g_X(r_C)Q_C$。式 (1) 以同样形式成立。

具体地，沿格宽分母 $R\to\infty$ 的实际切线列，记磁单位为 $u_R$。在物理半径 $r_j\asymp B^{-j}$ 缩至 $C_*/R$ 时停止，在每个末胞选一站，$p_i=u_R\int_{\text{该胞}}h\,d\lambda$。预留间隙及取 $C_*$ 大，使格点取整后仍为上文的树。$u_R=O(R^\beta)$，故 $\max_i p_i=O_h(R^{\beta-d})\to0$。把原格磁荷与 $M,E_C$ 除以 $u_R$，$g_{r_C R}$ 乘 $u_R$。任意固定层、固定子树的磁窗均传递，因为离散质量在半径 $r\ge1/R$ 球中至多 $C_h r^d$，近对角的任一二点积分至多付 $C_h\epsilon^{d-2\beta}$。磨光和格逼近按二阶矩控制，用 Wick 与共同紧支上远腿的一次范数上盖即可传递指数与导数，见[实测度稿][measure]与[磁泛函][charge]。将格剂量 $\operatorname{arctanh}p_i$ 换成 $p_i$，及把 $\sum p_i\partial_{p_i}$ 换成对数剂量导数，误差至多 $C\max p_i^2$ 乘有界质量，使用 $0\le b\le1$。所有固定层上 $q_C$ 也传递。余尾一致可求和，因为第 $j$ 层 $\sup_C q_C\le C_h B^{-j(d-\beta)}$，且 $\sum_C E_C/u_R\le C M$（此处 $E_C$ 指格值）。由此得切线版。量化全部有界密度时常数不依赖其上盖，取极限速度可以依赖。

## 还需的步骤

式 (1) 补的是有间隙树上的一条下盖。即使另知 $E+\Lambda\sum_C q_C^p E_C\le C t^3 M$，当前只会推出 $Q\le C' t M$。若原窗为 $g/t$，这与 $Q$ 及 $|g|$ 同阶相容。还须在[正源变分][var]或其它选择机制中排除该种饱和，不能把 (1) 独自用于宣称 C。

[gap]: ../../20261211-ising-c4-09/audit/handoff.md
[cell]: ../../20261211-ising-c4-09/cell.md
[base]: ../../20261211-ising-c4-09/audit/tree.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[measure]: ../../20261211-tangent-uniqueness/field/cube/measure.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[var]: ../../20261211-ising-c4-09/polar/variation.md
