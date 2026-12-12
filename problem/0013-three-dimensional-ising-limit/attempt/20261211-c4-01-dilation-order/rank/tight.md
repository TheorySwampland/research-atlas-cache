# 总质量谱端的极值可以取空间紧列

ising-01 · Lacia。候选。只用[谱端稿 (1)–(7)](endpoint.md)、[壁上偶部 (2)](wall.md)及其所引单场输入。此处紧性指归一质量的概率测度列紧。支撑不必落在一个固定盒内。

## 定理

沿用[谱端稿](endpoint.md)的子窗封闭族，$g$ 为相应场的二点平方根，$m$ 为窗质量。若
$$
       A=\lim_{u\downarrow0}\sup_{Z,v} a_v(u)>0,\qquad
       a_v(u)=u\,t(u) J_Z(t(u)v)/m,\qquad t(u)=(1+u)^{-1/2},
$$
则任取 $\epsilon_j\downarrow0$ 和 $a_{v_j}(\epsilon_j)\to A$ 的极值列，沿子列有非空子窗 $w_j\le v_j$ 与中心 $x_j$，使
$$
 \boxed{\qquad
     a_{w_j}(\epsilon_j)\longrightarrow A,\qquad
     \lim_{L\to\infty}\limsup_j
       \frac{w_j(Q_{L r_j}(x_j)^c)}{|w_j|}=0,
                 \qquad g_j(r_j)|w_j|=1 .
 \qquad}                                                          \tag{1}
$$
$Q_r$ 是最大范数半宽 $r$ 的盒。$r_j$ 由连续性及滑动幂可选，也可只要求最后一个乘积在统一的正紧区间内。原始场与所取的另一场若有限制，始终在原来的同一对上取子窗。

## 切面只付分开的质量

省略列号。用最长边为 $r_C$、最短边至少 $r_C/3$ 的盒 $C$，记 $v_C=v\mathbf1_C$、$a_C=a_{v_C}$、$m_C=|v_C|$、$g_C=g(r_C)$、$b_C=g_C m_C$。下式的 $\omega_C$ 是两独立点在盒尺度上分开的概率。固定 $d=1/100$，
$$
            \omega_C=\frac1{m_C^2}
               \iint_{|x-y|_\infty\ge d r_C}dv_C(x)dv_C(y).
$$
空盒略去。可以沿最长边的中间三分之一切出两儿子 $P,Q$，使
$$
 \begin{aligned}
  1-(m_P^2+m_Q^2)/m_C^2 &\le C_0\omega_C,\\
  0\le d_C(u):=a_C(u)-\sum_{D=P,Q}\frac{m_D}{m_C}a_D(u)
              &\le C_0\,\omega_C\, b_C^2/u^2
               \qquad (0<u\le1,\ b_C/u\le c_0).
 \end{aligned}                                                     \tag{2}
$$
常数是模型常数，切面同时适用于全部这些 $u$。

若 $\omega_C<1/4$，取一个半宽 $d r_C$ 的盒含 $C$ 中至少 $(1-2\omega_C)m_C$ 的质量，由平均即得。若 $\omega_C=0$ 取满质量盒。排除距此小盒不到 $d r_C$ 的切面位置。此时每次都有一个儿子的整份质量在小盒以外，记小盒以外的部分为 $T$。若 $\omega_C\ge1/4$，不排除位置，取 $T=C$。在可选区间内按位置平均，滑动上幂小于一给出可选的一张面 $H$ 使
$$
        \int_C g(\operatorname{dist}(x,H))\,dv(x)\lesssim b_C,
        \qquad
        \int_T g(\operatorname{dist}(x,H))\,dv_C(x)
                                      \lesssim g_C v_C(T).
$$
由 Markov 两个上盖可同时满足。这就给出 (2) 第一行。

计算 $d_C$ 时另取距 $C$ 至少 $r_C$ 的外壁，例如以 $C$ 中心作半宽 $3r_C$ 的盒，再用 $H$ 分成两半。虚源只放在 $C$ 内，不需要沿任何祖先壁给条件。两儿子的全正壁费用记为 $H_P,H_Q$，即两侧密度对到本侧边界距离的 $g$ 积分。由选择，
$$
            H_P+H_Q\lesssim b_C,\qquad
            \min(H_P,H_Q)\lesssim b_C\omega_C .
$$
按[壁稿 (3)](wall.md#一张壁两侧的磁荷增量)的证明，保留两侧各自的量。奇部配对至多 $C H_P H_Q/u^2$，偶部配对有同一上盖，含一奇一偶的远端荷至多 $C H_P H_Q(H_P+H_Q)/(g_C u^3)$。而 $q_P+q_Q\lesssim m_C/u$。故交叉磁荷增量至多 $C H_P H_Q b_C/(g_C u^3)$，乘 $u t(u)/m_C$ 即得 (2)。这里 $1-t(u)\asymp u$。两侧格逼近时先固定这一张表和参数，切面无体积。单儿子为空时两行都为零。

先按 (2) 持续切分，树的几何与 $u$ 无关。[切分稿](../terminal/cut.md)中每三代最长边缩小到至多 $2/3$、每代至少剩 $1/3$ 的性质保留。因此沿任一链 $C_0,\ldots,C_n$ 有
$$
           g_{C_i}/g_{C_k}\le C_1 e^{-c_1(k-i)}
                                         \quad(0\le i\le k\le n).   \tag{3}
$$

## 两个探测强度的组合

用 $E\succeq C$ 表祖先含本身。取
$$
 \begin{aligned}
     R_C^2&=\epsilon_j^2+\sum_{E\succeq C} b_E^2,\qquad
     h_C=(b_C/R_C)^2,\qquad e_C=h_C\omega_C,\\
     U_C&=H R_C,\qquad
     B_C(u)=\frac{\lambda a_C(\lambda u)-a_C(u)}{\lambda-1}
                       \quad(\lambda>1).
 \end{aligned}                                                     \tag{4}
$$
大写 $H$ 从本节起表示统一常数。$R_C$ 是谱参数，与盒的边长 $r_C$ 不同。两个儿子均有 $R_C\le R_D\le K R_C$，$K$ 固定，由 $b_D\le C b_C$。按谱端稿 (1)，$B_C(u)$ 的核是
$$
                   1-\frac{x^2}{(u+x)(\lambda u+x)} .
$$
因此沿链上升的 $U_C$ 对 $a_C,B_C$ 都使读数增加。对任意子窗及 $0<u\le z$，
$$
       a_C(u)\le A+\xi(z),\qquad
       B_C(u)\le A+\widetilde\xi_\lambda(z),
         \qquad \xi(z),\widetilde\xi_\lambda(z)\longrightarrow0
                                   \quad(z\downarrow0).
$$
后者由紧化半轴弱极限直接得到。对任意列 $u\to0$ 作 $x/u$ 的推前，极限在有限半轴上的总质量至多 $A$，两核均在 $[0,1]$ 取值且无穷端为零。若根盒 $C_0$ 足够大使 $b_{C_0}\le\epsilon_j$，则 $a_{C_0}(U_{C_0}), B_{C_0}(U_{C_0})\to A$，用[谱端稿 (2)](endpoint.md#读数)及单调性。

固定后文所需的正整数 $l$。先取 $H$ 大于模型常数，$\lambda\ge2$，再取 $\rho>0$ 小，最后送 $j\to\infty$。基本树遇到以下任一条件即停在 $D$，
$$
        R_D\ge\rho,\qquad \sum_{E\succ D}e_E\ge1,\qquad
        \operatorname{depth}(D)=n_j .
$$
深度 $n_j$ 取得足够大，以致这一层各片 $F_Z(v_D)\le1/2$。对每次试验可单独用有界密度及小盒方差上盖。再把每片末端延长 $l$ 代，称扩展树。所有节点都有 $R_C\le K^{l+1}\rho$，设 $\lambda H K^{l+1}\rho<1$。用 $w_C=m_C/m$。沿路径取和再对 $v/m$ 平均，在扩展树上
$$
           \sum_{C\ \mathrm{非叶}} w_C e_C\le 2+l .                \tag{5}
$$

以下 $o_\rho(1)$ 表示先取 $j$ 的上极限、再送 $\rho\downarrow0$ 时消失，固定 $l,H,\lambda$。在扩展树任意截断形成的分拆上，末端 $D$ 都有
$$
      \sum_D w_D a_D(U_D)
        \ge a_{C_0}(U_{C_0})-\sum_{C\ \mathrm{非叶}}w_C d_C(U_C)
        \ge A-C(2+l)/H^2-o_\rho(1).
$$
这是逐代望远镜相加，向儿子改用较大的 $U_D$ 只增加左边。特别取首次 $a_D(U_D)<A/2$ 时停，若一直未遇则在扩展树叶停。遇到低读数的路径概率 $p_{\rm low}$ 满足
$$
                      p_{\rm low}\le C_{A,l}/H^2+o_\rho(1).        \tag{6}
$$

再将扩展树全程用于 $B$。在每个分叉处，父盒的 $B$ 超过两儿子以父参数读取的加权和恰为
$(\lambda d_C(\lambda U_C)-d_C(U_C))/(\lambda-1)$。
因此
$$
 \boxed{\quad
       \sum_{C\ \mathrm{非叶}}w_C d_C(U_C)
       \le\lambda\sum_{C\ \mathrm{非叶}}w_C d_C(\lambda U_C)
              +o_\rho(1)
       \le \frac{C(2+l)}{\lambda H^2}+o_\rho(1).
       \quad}                                                       \tag{7}
$$
第一步是用末端的 $B$ 平均至多 $A+o_\rho(1)$ 减去根盒的 $B$。此处若只用一个强度的单调性，所得误差没有 $\lambda^{-1}$。

## 分开的两支消耗正的读数

固定 $l$ 充分大，仅依赖 $A$ 和模型，使任一基本树非叶 $C$ 的 $l$ 代后各小盒直径不到 $d r_C/20$，还能在相距 $d r_C/4$ 以上时应用[两盒下盖 (6)](endpoint.md#两个分离盒的下盖)的几何条件。每个这样的后代都在扩展树内。记 $p_C$ 为在 $C$ 内条件于 $v_C/m_C$，从根到这 $l$ 代末遇到过低读数的概率。沿此段共同读参数
$$
                        V=H K^l R_C .
$$
在未遇低读数的后代 $D$ 上，$a_D(V)\ge A/2$。由 $m_D\le m_C$、固定层数的尺度可比和 $V\ge H b_C$，取 $H$ 充分大即可保证 (6) 的两盒小量条件。两盒支撑可包在共同的半宽为固定小倍 $r_C$ 的盒内，分别以各自中心为心。

这些 $l$ 代后的后代至多 $N=2^l$ 枚。取质量最大的 $D_0$，其质量至少 $m_C/N$。若 $D_0$ 已遇低读数，$p_C\ge1/N$。否则与 $D_0$ 中心相距至少 $d r_C/3$ 且未遇低读数的后代质量和至少为 $m_C(\omega_C/2-p_C)$。确实两点都在近侧后代时其距小于 $d r_C$。逐对用两盒下盖，并将与 $D_0$ 的混合差相加。每个差只保留恰好用到这两盒的项，故由非负混合系数，其和被整个 $l$ 代合并差所盖。于是无论 $D_0$ 是否遇过低读数，均有
$$
   a_C(V)-\sum_{D\text{ 在第 }l\text{ 代}}\frac{m_D}{m_C}a_D(V)
                 \ \ge\ \frac{c_{A,l}}{H^2}h_C
                                  (\omega_C-C_l p_C).             \tag{8}
$$
这里一次两盒的贡献至少为
$c g_C^2 m_{D_0}m_D(m_{D_0}+m_D)/(m_C V^2)$，从而保住了小盒质量的一次幂。

左边可按 $l$ 代内各节点 $E$ 的 $d_E(V)$ 加权相加。因为 $V\ge U_E$，且虚磁荷混合差对实 $t$ 非减，有
$$
        d_E(V)\le (V/U_E)d_E(U_E)\le K^l d_E(U_E).
$$
将 (8) 用于从根至自身都未遇低读数的基本非叶。按 $w_C$ 加权，每个 $E$ 至多被付 $l$ 次。含 $p_C$ 的误差至多 $l p_{\rm low}$ 乘常数，因为沿一条路径只有首次遇低读数之前的至多 $l$ 个祖先会贡献。已遇低读数的节点直接用 (5) 在这些路径上给出总费用至多 $(2+l)p_{\rm low}$。代入 (6)–(7)，得到
$$
       \sum_{C\text{ 基本非叶}}w_C e_C
                \le C_{A,l}(\lambda^{-1}+H^{-2})+o_\rho(1).
$$
基本树本身与 $H,\lambda$ 无关。固定 $l$ 后，先取上述两重极限，再让 $\lambda,H$ 任意大，即得
$$
       \lim_{\rho\downarrow0}\limsup_j
            \sum_{C\text{ 基本非叶}} w_C e_C=0 .                     \tag{9}
$$
停止在累计费用一的路径概率遂趋零。若在到达 $\rho$ 前达到 $n_j$，则 $a_D(U_D)\le C H\rho$，对小 $\rho$ 必是低读数。按 (6) 同样送极限，知未到达 $\rho$ 的路径概率趋零。

## 从质量路径选子窗

沿质量随机点的路径，在父子 $C_i,C_{i+1}$ 间置
$$
       z_i=1-m_{C_{i+1}}/m_{C_i},\qquad
       P=\sum_{i<n} h_{C_i} z_i ,
$$
其中 $C_n$ 是基本树末端。给定 $C_i$ 时 $z_i$ 的均值是 (2) 第一行左侧，故 $E P$ 按 (9) 的两重极限趋零。

在某条路径上写 $b_i,R_i,m_i$ 等。对任意 $k\le n$，由 (3) 与
$m_i^2=m_k^2+\sum_{h=i}^{k-1}(m_h^2-m_{h+1}^2)$ 有
$$
 \begin{aligned}
       R_k^2-\epsilon_j^2
        &=\sum_{i\le k} b_i^2\\
        &\le C_2 b_k^2+C_2\sum_{i<k}b_i^2 z_i
          \le C_2 b_k^2+C_2 R_k^2 P .
 \end{aligned}                                                     \tag{10}
$$
于是若 $P$ 比固定常数小，凡 $R_k\ge2\epsilon_j$ 就有 $h_{C_k}\ge c_2>0$。在到达 $\rho$ 的这种路径上，记首次 $R_k\ge2\epsilon_j$ 的盒为 $D$，则
$$
           m_n\ge (1-P/c_2)m_D,\qquad b_n\ge\sqrt{c_2}\,\rho.       \tag{11}
$$

独立于 $\rho$，在完整树上首次 $R_k\ge2\epsilon_j$ 时停，否则在 $n_j$ 停。所有非叶 $\sum_{\rm 路径} b_i^2\le4\epsilon_j^2$。虽 (2) 的切面规则未必采用旧的随机取法，但直接由 (2) 第二行逐枝相加，在 $s$ 充分大时这份分拆的 [谱端稿 (3)](endpoint.md#允许按树截断) 仍成立。因此所选 $D$ 的 $a_D(\epsilon_j)$ 在质量概率下趋于 $A$。

最后选 $\eta_k\downarrow0$，取固定的逐次减小的 $\rho_k$，使到达 $\rho_k$ 且 $P\le\eta_k$ 的失败概率上极限小于 $2^{-k-3}$。沿子列对前 $j$ 个条件同时取好点 $x_j$，并满足 $a_D(\epsilon_j)\to A$，这是由有限并上盖及上段的概率收敛。取 $w_j=v_D$。对每个固定 $k$，相应 $C_n$ 含 $x_j$。由 (11) 及 $g(r_j)m_D=1$，
$$
      g(r_{C_n})/g(r_j)\ge\sqrt{c_2}\,\rho_k,\qquad
                 r_{C_n}/r_j\le C\rho_k^{-1/\alpha},
$$
这里 $\alpha>0$ 为滑动下幂。于是半宽 $C\rho_k^{-1/\alpha}r_j$ 的盒含 $w_j$ 至少 $1-\eta_k/c_2$ 比例的质量。令 $k\to\infty$ 得 (1)。

本页将总质量归一的无原子问题化到紧列。若要用[支撑归一的无原子性](../walk/silent.md)，还需控制质量很小但位置任意远的尾部，或对这类紧列直接排除正原子。
