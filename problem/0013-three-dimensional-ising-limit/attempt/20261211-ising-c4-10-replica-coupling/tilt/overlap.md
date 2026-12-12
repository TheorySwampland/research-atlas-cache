# 邻胞摊开可以重叠，另一套粗格可独立切开

ising-10 内部 tilt，Lacia。采用[整层摊开](smear.md)、[真实探针](true-probe.md)、[全部祖先](ancestor.md)与所列上游，再用 09 端[任意环和 (3)](../../20261211-ising-c4-09/cosine/ledger.md)、[随机切口 (1)–(4)](../../20261211-ising-c4-09/exchange/cut.md)。均按条件候选。本页让同一份质量实际按卷积摊开，并将 $Y$ 的分盒奖励放在另一套独立平移的格上。

## 声明

沿用祖先稿 $h,H=h+v,m,g_j,K_j,r_j,E_j,T_j,\sigma,\tau$ 等记号。$\sigma$ 是随机摊开格的平移。对 $C\in\mathcal P_J^\sigma$ 定义
$$
    h_C=h\mathbf1_C,\qquad v_C=m(C)\rho_C,\qquad
       v=\sum_C v_C,\qquad
       H_J^* = 2^{-\delta J}+\sum_{l\ge0}2^{-\delta|l-J|}E_l .
$$
$\rho_C$ 为非负体概率密度，上盖 $A r_J^{-3}$，支在以 $o_C$ 为心的 $A r_J$ 半径内。$A\ge1$ 固定。这里 $v_C$ 是按原胞编号的分量，不表示 $v\mathbf1_C$。常数可依 $A$。取 $J$ 充分大，$\delta>0$ 充分小。

* 若 $h$ 在半径不超过 $C_0r_J$ 的各球上归一磁荷充分小，则对于 $F=Q,m[f],b[f]$ 及不交的有限胞编号组族 $\mathcal A$，有
$$
  \mathbb E_\sigma\sup_{\mathcal A}\sum_{I\in\mathcal A}
       \left|F\left(\sum_{C\in I}h_C\right)
                    -F\left(\sum_{C\in I}v_C\right)\right|
                                                     \le C H_J^*.   \tag{1}
$$
探针及其余条件同[真实探针 (1)](true-probe.md)。在 (1) 的同一局部弱假设下，令 $R_i^\tau(u)=\sum_{P\in\mathcal P_i^\tau}Q(u\mathbf1_P)$，$\tau$ 独立均匀。则
$$
        \mathbb E_{\sigma,\tau}|R_i^\tau(h)-R_i^\tau(v)|
                         \le C H_J^*\qquad(0\le i\le J).           \tag{2}
$$
* 若另有[祖先稿 (1)](ancestor.md#结论)的弱荷上盖，即起始层 $j_0$ 固定，则该稿 (2)–(3) 仍成立，允许本页重叠。以下写为
$$
           \mathbb E_\sigma Z(v)
                  \le \sum_{j\le J}Z_j(h)+C_{j_0}H_J^*.            \tag{3}
$$

所有网格内的胞仍按半开立方计，只有压力和磁荷所用的输入场可重叠。只对有限个非空原胞编号。

## 局部上盖与整胞组

祖先稿 (8) 仍适用于任意编号组，把 $H'|_A$ 理解为将该组中的场分量相加。即所有 $C$ 各选 $w_C=h_C$ 或 $v_C$，有
$$
 c\,m\Big(\bigcup_{C\in I}C\Big)\le
              Q\Big(\sum_{C\in I} w_C\Big)\le
                 C_A m\Big(\bigcup_{C\in I}C\Big).                 \tag{4}
$$
事实上将同色中心距离加大到超过 $A r_J$ 的充分大倍，仍只有固定多种颜色。相对增量在含原胞和新胞的较大盒上用，降至 $m(C)\rho_C/4$ 和升至 $4m(C)\rho_C$ 的证明不变。新胞自身的弱损失用支撑半径和密度上盖。$H=h+v$ 的[确定上盖 (1)](../../20261211-ising-c4-09/exchange/cut.md#分层量)随之保留，$l\le J$ 时把原胞邻域再扩大一固定倍，$l>J$ 时同一小盒只碰固定多枚新分量。仍记 $\bar m(B)=Q(H\mathbf1_B)$，
$\widehat E_l=E_l+\mathbf1_{\{l>J\}}2^{-(6-2\beta)(l-J)}E_J$。

## 新发生的接触费用

用[祖先稿 (5)](ancestor.md#一枚胞的一份账)的 $D_C$，把 $B_0$、$C^*$、有关参照格的邻域都按 $A$ 放大固定倍。下面的唯一重要改变是 $D_0(U,N)$。$U$ 是本编号的一份场或其子源，$N$ 是其它编号在大倍邻域内的当前场，可能部分截断。以 $C^*$ 内的全部编号为集合 $I_C$，足够覆盖这些分量的编号，写 $h_*=\sum_{C'\in I_C}h_{C'}$，$v_*=\sum_{C'\in I_C}v_{C'}$。由单调性，先独立合并本编号内的分量与其它编号内的分量，得到
$$
 \begin{aligned}
      D_0(U,N)
        &\le \sum_{C'\in I_C}[Q(h_{C'})+Q(v_{C'})]-Q(h_*+v_*)\\
        &\le L(C^*,J;h)+
                 \int v_*(i)[1-b_i(h_*+v_*)]\,di .               \tag{5}
 \end{aligned}
$$
末行沿 $v_*$ 积分并用每份 $Q(v_{C'})\le |v_{C'}|$。$L(C^*,J;h)$ 可按原稿支付。虽有多分量重合，第一行只用非负方向的次可加性和混合损失非减。

对 $i$ 在 $v_*$ 支撑内，由 09 端[环带 (3)](../../20261211-ising-c4-09/cosine/ledger.md#总量小时的窗口加法)有
$$
    1-b_i(h_*+v_*)\le C A_J(C)^2+
           C\sum_{l\ge J}K_l\bar m(B_{B_1r_l}(i))^2 .
$$
写 $M_J(C)=m(B_{B_0r_J}(o_C))$、$A_J(C)=g_J M_J(C)$，常数 $B_1$ 足够大。此式传至切线时固定表先截环数，最细端由给定密度和滑动幂可去。由于 $v_*\le C r_J^{-3}M_J(C)$，除 $C M_J(C)A_J(C)^2$ 之外，须向 $D_C$ 增加
$$
  P_C=M_J(C)\sum_{l\ge J}2^{-3(l-J)}K_l
        \sum_{\substack{B\in\mathcal D_l\\B\cap C^{**}\ne\varnothing}}
                                      \bar m(B^*)^2,
$$
其中 $C^{**}$ 为再放大固定倍的盒，$B^*$ 同祖先稿。则
$$
                              \sum_C P_C\le C H_J^* .               \tag{6}
$$
对固定 $l$，每枚 $C$ 只配 $O(2^{3(l-J)})$ 个小盒，每个小盒只配有界枚 $C$。用 Hölder 和 (4)，此层对左端的贡献至多
$$
 C\,2^{-2(l-J)}(K_l/K_J)^{1/3} E_J^{1/3}\widehat E_l^{2/3} .
$$
由滑动上幂及两项加权平均即得 (6)。

以 $\widetilde D_C=D_C+P_C$ 记新费用，$D_C$ 首项可直接用 $h$ 的切口。仍有 $\mathbb E_\sigma\sum_C\widetilde D_C\le C H_J^*$。单胞的实际支撑只扩大固定倍，故去掉固定倍邻域后[相对单胞 (5)–(6)](relative.md)的全部步骤适用；不提外梯度时用摊开稿。由 (5)–(6)，零背景接触项也已支付。真实 $m[f]$ 的零背景损失仍用固定分离情形的 $Q$ 近似，额外费用至多 $C r_J^\gamma M_J(C)$。$b[f]$ 的实际混合上盖允许两输入重合，由同根导数式本身可见。按原稿求和即得 (1)，额外的 $r_J^\gamma T_J$ 由[切口 (4)](../../20261211-ising-c4-09/exchange/cut.md#直接后果)支付。

对 (3)，将祖先稿所说的“整枚”换为原胞与对应摊开分量的支撑均在 $P$ 内。靠壁概率仍为 $O_A(2^{-(J-j)})$。为在祖先稿 (9) 使用 (4)，覆盖内球的编号须让其所有分量仍在 $P$ 内。将该处 $B_0+4$ 改成 $B_0+4+2A$ 即可。其余各式不变，故 (3) 成立。

## 独立粗格上的磁荷差

证 (2)。条件固定 $\sigma$ 及其分量。在每个粗胞 $P$，先按编号中心 $o_C$ 是否属于 $P$ 分配整份 $h_C$ 或 $v_C$，得到按编号的总读数 $\widetilde R_i^\tau$。两种输入按编号的差由 (1) 支付。剩下要比较按编号与按实际位置。对固定的一种输入，令每个分量 $u_C$ 均为原胞或均为摊开胞，$u=\sum_C u_C$。称 $o_C$ 距一张 $i$ 层 $\tau$ 格面小于 $(A+2)r_J$ 时该编号靠壁。记靠壁事件为 $E(C)$，有 $\Pr_\tau(E(C))\le C_A 2^{-(J-i)}$。

先在所有粗胞删除靠壁编号，再按任一顺序加回去。两种分配的未删部分相同。对于一枚靠壁编号，两边分别有整枚增量，或各粗胞上碎片增量之和。用独算磁荷代替各增量时，误差都是和其它编号的零背景混合损失。整枚与碎片的独算磁荷差是切分损失。于是
$$
 \begin{aligned}
 |R_i^\tau(u)-\widetilde R_i^\tau(u)|
 &\le \sum_C\left[\sum_{P\in\mathcal P_i^\tau}
                    Q(u_C\mathbf1_P)-Q(u_C)\right]\\
 &\quad+C_A\sum_C\mathbf1_{E(C)}
       \left[\widetilde D_C+
                   m(C)\sum_{i\le l\le J} A_l(C)^2\right].
 \end{aligned}                                                     \tag{7}
$$
对第二行的核对如下。一份加回分量 $U\le u_C$，其余组为 $N+W$，$N$ 在固定大倍邻域内，$W$ 在外且始终位于 $B_{C_A r_i}(o_C)$。混合损失等于 $D_0(U,W)+D_W(U,N)$。后者由本页 (5) 及摊开稿逐胞比较上盖为 $C_A\widetilde D_C$。前者用[空球稿 (6)](probe-loss.md#整个小胞替换)，由同一费用加 $Q(U)(1-b_{o_C}(W))$ 上盖。该附加项按环带 (3) 至多 $C_A m(C)\sum_{i\le l\le J} A_l(C)^2$，最粗涉及的固定倍较大球由 $B_0$ 预先扩大支付。每个编号的碎片数有共同上盖。这里不要求碎片的独算荷下盖。

第一行对摊开胞至多 $\sum_C(|v_C|-Q(v_C))\le C E_J$。对原胞，用同平移 $\tau$ 的 $J$ 层切分上盖。每个 $C$ 包含于以 $o_C$ 所在 $\tau$ 格 $J$ 盒为中心的三倍放大盒，故其损失至多对应放大盒内 $h$ 的 $J$ 层切分损失。每枚放大盒只配有界枚 $C$。对 $\tau$ 平均，用[切口 (2)](../../20261211-ising-c4-09/exchange/cut.md#随机切口)的 $a=b=J$，总期望至多 $C H_J^*$。第二行中 $\widetilde D_C$ 自身已支付。剩余按靠壁概率和[祖先稿 (7)](ancestor.md#一枚胞的一份账)，记 $n=J-i$，总期望至多
$$
     C 2^{-n}\left[
         \sum_{a=i}^J (a-i+1) E_a+
             (n+1)\sum_{a>J}2^{-\gamma_0(a-J)} E_a\right]
                       \le C H_J^* ,
$$
减小 $\delta$ 即可。由此 (7) 对所有 $0\le i\le J$ 有共同上盖，证明 (2)。必须在总荷差中保留独算磁荷的相消。若对靠壁碎片逐片只收取质量，$i$ 靠近 $J$ 时便没有这份几何能量上盖。
