# 标出两处中心的确定切分

ising-05 · Lacia。条件几何引理。接 01 [确定切分 (1)–(3)、(8)][forest]。允许原格任意多枚中心，保证每枚末端的整团留在本叶中。常数不依赖中心数及彼此间距之比。

## 距离与测度

给有限个互异格心 $x_i$，至少两个。令 $l_i=\min_{j\ne i}|x_i-x_j|_\infty$，假设 $\min_i l_i$ 大于固定模型常数。取非负质量 $q_i$，置 $\mu=\sum_i q_i\delta_{x_i}$。用轴向二点根 $g$，在 $0<s<1$ 延伸为 $g_1 s^{-\alpha}$，以保持[滑动幂][power]。记
$$
 \Pi=\max_i\sum_{m\ge0}
        [g_{2^m l_i}\mu(Q_{2^m l_i}(x_i))]^2,\qquad
 L_{ij}=\sum_k g_{d_{ijk}}^2 q_k,\qquad
 d_{ijk}=\operatorname{diam}_\infty(x_i,x_j,x_k) ,
                                                                    \tag{1}
$$
其中 $i\ne j$。锚点任选这两个 $x_i,x_j$。所有估计对其选择一致，树可以随这对位置改变。

初始取一枚中心半盒含全部点的立方。沿最长边在中间三分之一切，子盒中不超过一个中心即停。对盒 $D$，记 $r_D$ 为最长边，$g_D=g_{r_D}$，$d_D(x)$ 为到其矩形壁的距离。置
$$
  b_D=g_D\mu(D),\qquad
  H_D=\sum_{x_k\in D}g_{d_D(x_k)} (r_D/d_D(x_k))^a q_k,\qquad
        0<a<1-\beta .
$$
每次切面 $F_D$ 要求不含任何中心，到本盒内每个锚点的距离至少 $c_*r_D$，并要求
$$
     \sum_{x_k\in D}g_{d(x_k,F_D)}(r_D/d(x_k,F_D))^a q_k\le C b_D .
                                                                    \tag{2}
$$
因为 $\beta+a<1$，对整个中段平均可得左边平均至多常数倍 $b_D$。取足够小的 $c_*$ 再取足够大的 $C$，便有满足全部条件的切面。每代最长边至少为原来的三分之一，每三代至多为原来的 $2/3$，故树有限。任一非空盒 $D$ 对其所含中心均有 $r_D\ge l_k/3$，末叶可用其父盒还含另一中心。

## 整颗划归中心

固定 $\tau=1/100$。把每个 $Q_{\tau l_k}(x_k)$ 内的格站映到 $x_k$，其余格站不动。这些闭盒互不相交。将矩形树各盒作半开处理，用该映射的原像 $\widetilde D$ 作格域。以 $S_D$ 记 $\widetilde D$ 中有最近邻在域外的站。则子域不交，母域为子域的并，$S_D$ 包含整份该域的内部边界。全部子壁的并包含母壁。给定子壁后，子域内部彼此独立，且给定母壁的投影可与此前子壁的投影复合。更一般地，若 $V$ 只读某个后代 $\widetilde B$ 上的自旋，沿途给壁投影复合后等于直接投至 $S_D$。这是零场最近邻分隔，允许各层格壁有重叠。

对于 $x_k\in D$，$\widetilde D$ 收在 $x_k$ 周围 $C r_D$ 内，且
$$
           d(x_k,S_D)\ge c\max\{l_k,d_D(x_k)\}.                     \tag{3}
$$
第一项由整颗保留及 $l_k$ 足够大得到。若某邻站在域外，且本身的矩形坐标也在 $D$ 外，则其距 $x_k$ 至少 $d_D(x_k)$。否则该站在另一枚中心 $x_h\notin D$ 的移动盒内，距 $x_k$ 至少 $(1-\tau)|x_h-x_k|_\infty$。扣除一步后与第一项合并得 (3)。不含中心的域只放恒等消息。

## 投影与求和

对 $B\preceq D$ 表 $B$ 是 $D$ 本身或后代，限非空节点，记
$$
 s(D,B)=r_B+d(B,\partial D),\qquad
 R(D,B)=g_{s(D,B)}/g_B,\qquad
 K_j(D,B)=R(D,B)^j(r_B/s(D,B))^\gamma\quad(j=1,2).
$$
距离用未变形矩形，$\gamma>0$ 可用于奇偶投影。若 $V$ 是只读 $\widetilde B$ 的奇函数，$U$ 是同处居中偶函数，$\mathcal P_D$ 是给 $S_D$ 的零场投影，则
$$
 \begin{aligned}
   \|\mathcal P_D V\|_\infty
      &\lesssim g_{s(D,B)}|\ell(V)|+K_1(D,B)\|V\|_\infty,\\
   \|\mathcal P_D U\|_\infty
      &\lesssim K_2(D,B)\|U\|_\infty,\qquad
          |\ell(V)|\lesssim\|V\|_\infty/g_B .
 \end{aligned}                                                      \tag{4}
$$
近壁用条件期望收缩，远壁由 (3) 提供足够宽的完整缓冲，分别用[有号投影][odd]与[偶融合][even]。复函数按实虚部分别估计。

有下列确定求和界
$$
 \begin{gathered}
   b_D\lesssim H_D\lesssim\sqrt\Pi,\qquad
       H_{D_1}+H_{D_2}\lesssim H_D,\\
   K_j H^j\lesssim H^j,\qquad R H^3\lesssim \Pi H,\qquad
   \sum_{B\preceq D,\ B\ {\rm 叶}} R(D,B)b_B\lesssim H_D .
                                                                    \tag{5}
 \end{gathered}
$$
矩阵作用按后代求和，$D_1,D_2$ 为两个儿子。确实对任意链，$b_B^2$ 之和至多 $C\Pi$，按末端中心和 $r_B\ge l_k/3$ 作二幂分档即可。每张继承面来自某个祖先切面或初始外壁，其对 $H_D$ 的贡献至多为 $(r_D/r_A)^a C b_A$，其中 $A$ 是该面产生处。初始外壁用全部点位于中心半盒。于是 $H_D\lesssim\sqrt\Pi$。其余各项直接用[确定切分 (2)–(3)][forest]的逐面求和，输入是矩形质量、(2)、链平方和与后代不交性，允许原子。原格上实际各域所需的投影核已在 (4) 验证。

## 标记链

若 $B\preceq D$ 同含一枚锚点，则
$$
       s(D,B)\asymp r_D,\qquad
       R(D,B)\lesssim g_D/g_B .
$$
确实锚点距 $D$ 的每个面均至少 $c_*r_D$，又到 $B$ 各点至多 $r_B$。对任一锚点及两枚共同锚点分别有
$$
 \boxed{\qquad
   \sum_{D\ni x_i}H_D^2\lesssim\Pi,\qquad
   \sum_{D\supset\{x_i,x_j\}}g_D H_D\lesssim L_{ij}.
 \qquad}                                                           \tag{6}
$$
锚点距产生于 $A$ 的继承面至少 $c_*r_A$，但面仍在 $D$ 上时距离至多 $r_D$。故沿锚点链每张继承面只来自此前固定代数内，$H_D$ 至多为这些祖先 $b_A$ 之和的常数倍，$g_A\asymp g_D$。首式由链平方和得到。次式只须对共同祖先求 $g_A^2\mu(A)$ 之和。每个 $x_k$ 只在 $r_A\ge d_{ijk}$ 的层上出现，由滑动下幂及有限的同档重叠数，一共至多付 $C g_{d_{ijk}}^2 q_k$。这给出 (6)，没有最近邻比或标签数的损失。

[forest]: ../../20261211-c4-01-dilation-order/rank/forest.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[even]: ../../20261211-tangent-uniqueness/fk/fusion.md
