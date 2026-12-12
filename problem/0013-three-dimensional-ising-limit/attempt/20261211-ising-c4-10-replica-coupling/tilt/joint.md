# 从真探针删除差到两张表在同一原控制上的势关系

ising-10 内部 tilt，Lacia。采用[饱和等式 (1)](equal.md)、[逐支撑点取等](contact.md)、[换表代表](representative.md)、[逐点三次势 (1)–(8)](equilibrium.md)、[空球二次位置模 (1)、(6)](probe-loss.md)、[真实探针 (5)–(6)](true-probe.md)及下列 09 端候选。这里保留原来的两张表和同一枚探针，既算 $V_C$ 也算 $U_C$。结论限于本稿价格，特别是 $X$ 的 $\eta$。没有替换成 01 端的混合奖励，未得 C。

## 结论与权

沿用[逐支撑点稿](contact.md#结论)的非零极限控制 $\mu$ 及全部价格。以 $\overline\beta<3/4$ 表二点的滑动上幂，避免与层权 $\beta_m=(1+m)^{-p_0}$ 混淆，$0<p_0<1/8$。在固定 $X$ 价格时，取
$$
          0\le u\eta'(u)\le\eta(u),\qquad
                    |u^2\eta''(u)|\le C\eta(u).
$$
这可在[三次稿](cubic.md)允许的更大慢降权中预选。具体对原 $\eta_0$ 在对数坐标上取 $\sup_{v\ge u}(u/v)\eta_0(v)$，再用非负光滑概率核在 $\log u$ 的正向固定小区间取均值。结果在零处仍趋零，单调，翻倍增长至多一次，高阶界由固定核求导给出。其余选价次序完全同[压缩 (1)](compression.md#两个网格与取价顺序)。

球心 $i$ 固定，$U_j=B_{r_j}(i)$，$r_j=2^{-j}$，$g_j^2=K_X(r_j)$。沿用 $\mu$ 上 $Z,\mathcal L$ 及 $l,p$ 的定义，写
$$
 \begin{aligned}
    B_j&=\lim_{s\to\infty} b_X(s\mu|_{U_j^c};i),
               &d_j&=B_j^{1/3}/Z(i),\\
    T_j^W&=DP_W(\mu|_{U_j};i),\quad W=X,Y,
               &v_j^S&=\zeta DS_{\ge j}(\mu;i).
 \end{aligned}
$$
$P_W$ 是磁荷的真实三次项，$P=\delta_0|\cdot|+\zeta S$ 才是原质量价，$S$ 为四次。则对 $\mu$ 几乎每个 $i$，在**全部层号**上有
$$
 \boxed{\qquad
       T_j^X=(\tfrac32+o_i(1))d_j^2,\qquad
       T_j^Y+\frac{v_j^S}{p(i)}=c\,T_j^X+o_i(d_j^2),
               \qquad c=c_* .
 \qquad}                                                           \tag{1}
$$
这里 $v_j^S$ 是实收费用的非负尾，未把它删去。特别有 $\limsup_j T_j^Y/T_j^X\le c$。不从同窗三次项下盖直接推带一枚固定标记的导数下盖。

进一步，固定充分大的常数 $A$，只看 $x(U_{j-2})\le A x(U_{j+2})$ 的层，$x(U)=Q_X(\infty\mu|_U)$。这些层无穷多。在每一层取宽 $r_j$、中心位于 $B_{r_j/8}(i)$ 的一枚胞 $C$，可使
$$
 \boxed{\begin{aligned}
       M_C/x_C&=(1+o_i(1))d_j,\\
       V_C&=(c\,p(i)+o_i(1))d_j^2 M_C,\\
       U_C&=(c\,p(i)+o_i(1))d_j^2 M_C,\qquad
       M_C-y_C=(c/2+o_i(1))d_j^2 M_C .
 \end{aligned}}                                                    \tag{2}
$$
仍取 $M_C=\mu(C),\ x_C=x(C),\ y_C=Q_Y(\mu|_C),\ \nu=\mu|_C,\ \sigma=\mu-\nu$ 及
$V_C=A_\sigma-A_\mu,\ U_C=G(\mu)-G(\sigma)$。$A$ 作为函数名时取[压缩 (1)](compression.md)，与此处的常数区分。

## 固定原控制的好点

取 $i\in E_0$ 为 $Z$ 的 $\mu$ 微分好点，使
$$
             0<Z(i)<\infty,\qquad
             Z(i)^3\mathcal L(i)=c p(i),\qquad l(i)=p(i).
$$
同时用[饱和比 (8)](../../20261211-ising-c4-09/entropy/trace.md#同一探针的饱和斜率)及[每个固定祖先 (13)](../../20261211-ising-c4-09/entropy/root.md#保留全部平均胞价)的好点条件，后者取每层几乎每个平移。这些条件只舍去一个零集。以下 $o(1)$ 可依这个 $i$，各处最终常数亦可依 $i$。第一式 (1) 已由[逐点三次势 (2)](equilibrium.md#结论)得到。

由[代表 (3)–(6)](representative.md#外梯度与累积荷)、$\lambda_X=Z\mu$ 和微分定理，
$$
 \begin{gathered}
       d_j\downarrow0,\quad d_{j+1}/d_j\to1,\quad
           d_m/d_j\le C_\epsilon 2^{\epsilon(j-m)}
                      \quad(0\le m\le j,\ \epsilon>0),\\
       q_j=g_j x(U_j)\to0,\qquad
       u_j=g_j\mu(U_j)\le C d_j q_{j-2}=o(d_j),\qquad
       T_j^Y\asymp T_j^X\asymp d_j^2 .
 \end{gathered}                                                     \tag{3}
$$
最后的双侧比较按两表三标核与直径二点可比。特别地，$u_j$ 的任一固定几何权双向卷积都是 $o(d_j)$，$2^{-\gamma j}=o(d_j^a)$ 对固定 $\gamma,a>0$。下文可选 $\epsilon$ 小于所用的任一固定衰减指数的十分之一。

对含 $i$ 于内部的固定收费胞 $P'$ 写 $B_{j,P'}$ 为外梯度在限制表上的版本。由上述固定祖先的证明，$\mathcal L(i)$ 中的比值为
$$
             L_{P'}(i)=\lim_{j\to\infty} B_{j,P'}/B_j .
$$
确实可先把全表和限制表在 $U_j$ 内的共同因子约去，按[无空环分离 (1)](../../20261211-ising-c4-09/entropy/factor.md#结论)只余 $1+o_j(1)$。固定 $j$ 后才送剂量。两份全空间的 $c_X/b_X,\ell_X/b_X$ 极限也等于外球对应比值的极限。

## 体窗的 X 价在该点的相对上盖

$\pi_j$ 取[外梯度稿 (4)](shield.md#体位置障碍延至指定点)的任意体概率窗，支在 $D\cap B_{A_0r_j}(i)$，密度至多 $A_0r_j^{-3}$，$A_0$ 固定。则
$$
                    H_*[\pi_j]\le(\mathcal L(i)+o(1)) B_j .
                                                                    \tag{4}
$$
先看全空间及各个固定祖先。撤下 $B_{M r_j}(i)$ 内场，按[逐支撑点 (3)](contact.md#体位置的下盖与外梯度的上盖)的证明，$\ell_X$ 只需另付 $C/g_{j-\log_2 M}=o(B_j)$，$M$ 先固定为大二幂。空球位置误差按[空球相对式 (4)](../../20261211-ising-c4-09/entropy/trace.md#固定空球内的读数)为 $C(A_0/M)^\gamma$ 乘外梯度。送 $j$ 后送 $M$，由 (3) 及上述外球比值，即给相应分量的上盖。对单胞的系数保留未撤场的 $p_m(g_m x(P'))$，$p_m(v)=v^2[\lambda_1\eta(v)+3\lambda_2\beta_m]$，负层的 $\beta_m=0$。

核对平移及无限多层。令 $\alpha_m=q_m^2(\eta(q_m)+\beta_m)$。有
$$
                   \sum_{m\ge0}\alpha_m/B_m<\infty .
                                                                    \tag{5}
$$
在层 $m-2$ 的胞含 $U_m$ 的平移中，首导系数至少 $c_0\alpha_m$，这类平移有固定正概率。该胞含于 $U_{m-2}$ 的闭包，对全表的梯度比至少为保留 $U_{m-3}$ 内场时的比。按无空环分离，后者的饱和极限至少 $c_0/B_{m-3}\asymp1/B_m$。故 (5) 由 $\mathcal L(i)<\infty$ 得到，略去有限初层。

对 $0\le m\le j$，每个测试位置 $z$ 的胞含于 $U_{m-L}$，$L$ 为依 $A_0$ 的固定大整数。系数至多 $C_L\alpha_{m-L}$，初层单列。若 $z$ 到胞外距离在 $[2^{-h-1}r_m,2^{-h}r_m)$，则该平移的饱和导数中 $b_X$ 因子至多
$$
                       C_\epsilon 2^{\epsilon h} B_j/B_m .
$$
实际先把场限到 $z$ 的半径 $r_{m+h+2}$ 的球内，再撤去半径 $r_j$ 的球内场。$m+h+2<j$ 时无空环分离将余下梯度上盖为 $C B_j(z)/B_{m+h+2}(z)$，用[代表 (4)](representative.md#外梯度与累积荷)及 (3) 即得，指数预先缩小。若 $m+h+2\ge j$，直接用一。有限初层可先将球截到固定充分小半径。负层的同一估计用 $m=0$ 的粗端常数，系数至多 $C g_m^2$。这类平移的概率至多 $C 2^{-h}$，于是得到关于壁距离的一致可积性和 (5) 的可和上盖。对每个固定层可先舍去距 $i$ 不到 $\tau r_m$ 的墙，剩余的逐平移上极限已由上一段给出，再令 $\tau\downarrow0$。

对 $m>j$ 设 $d=m-j$，只需看 $U_{j-L}$ 内的胞。在固定网格上有
$$
             \sum_{P'\subset U_{j-L},\ {\rm level}=m}x(P')
                            \le C_{\nu_0}2^{\nu_0 d}x(U_{j-L-1})
                                  \qquad(\nu_0>0).
$$
为证，固定大步数 $n$，每个父胞在第 $n$ 代按各坐标奇偶染成八色。同色各子胞互隔一份子胞宽。由[固定组分离](equilibrium.md)，每色独算荷和至多 $(1+o_n(1))$ 乘父荷，这里固定 $n$ 而父层号趋于无穷。故每 $n$ 层至多乘十六，选 $16^{1/n}<2^{\nu_0}$。起始层仅固定数目父胞，其余不足 $n$ 层用粗常数。可将 $L$ 加大固定数以容纳所有起始胞。

每枚胞在 $\pi_j$ 下质量至多 $C2^{-3d}$。用 $b\le1$、$g_m/g_{j-L}\le C_L 2^{\overline\beta d}$、$\eta(av)\le a\eta(v)$（$a\ge1$）及 $\beta_m$ 非增，这些胞对该层的贡献至多
$$
              C_L2^{-(3-3\overline\beta-\nu_0)d}\alpha_{j-L-1}.
$$
具体将 $x(P')^2$ 中一份以 $x(U_{j-L-1})$ 支付，余下一份用上式求和，$\eta$ 的增长最多再付一个滑动幂。取 $\nu_0$ 小，求和后由 (5) 及 (3) 得 $o(B_j)$。证明 (4)。

## Y 斜率的精确二次项

令 $L_j^o$ 为 $DL(\mu|_{U_j^c};i)$，在每一份奖励的胞中也先撤下这个球。则
$$
              l[\pi_j]=L_j^o+o(d_j^2)
                         =p(i)(1+T_j^Y)+o(d_j^2).
                                                                    \tag{6}
$$
先说明从一点移到体窗。撤下半径 $2^{L}r_j$ 内源，$L$ 取固定充分大。按[移场 (1)](../../20261211-ising-c4-09/polar/shell.md#改动任意一份场)及[外梯度体平均](shield.md#体位置障碍延至指定点)的核平均估计，体窗上的误差至多
$$
  C_L\left\{\mu(U_{j-L})+u_{j-L}^2+
            u_{j-L}\sum_{m<j-L}2^{-\alpha(j-L-m)}u_m\right\}
                                                    =o(d_j^2).
$$
负层可用总质量和滑动幂。在 $i$ 上只撤去 $U_{j-L}\setminus U_j$ 也有同样费用。空球内的移点误差按[二次位置模 (1)](probe-loss.md#两个位置)及[真探针 (5)](true-probe.md#两位置的一阶变化)，为 $C_L[(\sum_{m\le j-L}2^{-\gamma(j-m)}u_m)^2+2^{-\gamma j}]=o(d_j^2)$。这些估计在任意限制表保持。第 $m$ 层奖励如遇墙，已撤场的两份 $b$ 都可改和一比较，付 $C d_{\min(m,j)}^2$，由 $1-b\le DP_Y$、球包含及 (3)。墙概率至多 $C\min(1,2^{m-j})$。按可和的奖励 $v_m$、(3) 的慢变及支配收敛，全部碰壁费用为 $o(d_j^2)$。

再从原点值撤去 $U_j$。对全表 $\ell_Y$ 和任一固定胞限制的 $b_Y$，胞含 $i$ 于内部时，
$$
        F(\mu;i)=b_Y(\mu|_{U_j};i) F(\mu|_{U_j^c};i)+o(d_j^2).
$$
对限制表，右侧的外场同取限制。先多撤固定宽度的外侧中带，仅费上段的小量。对内源 $H=\mu|_{U_j}$ 与隔开的外源 $W$，用[空球 (6) 证明中的导数商](probe-loss.md#整个小胞替换)及[真探针 (6) 证明中的导数商](true-probe.md#单胞和整层)，即在沿内源积分**之前**有
$$
  |F(H+W;i)-b_Y(H;i)F(W;i)|
          \le C\{J(q+L_i)+r_j^\gamma\},
$$
$q=g_j Q_Y(H)$，$J$ 是外侧归一荷的几何折扣和，$L_i$ 为内侧相同的局部和。三者均为 $o(d_j)$，由 (3)。全尺度内源弱荷由细球一致弱及固定倍支撑保证。使用这些式子时可先在 $i$ 留更小空球、各个固定限制分别磨光，再按[固定点撤场](shield.md#两类代表)恢复该点的代表。几何和对更细端有容量上盖，外侧负层用支撑。对任意奖励层，撤场的粗误差仍至多 $C d_j^2$，由移场 (1) 及 (3)，故逐固定层的结论可以按 $v_m$ 求和。

最后按[单点三次余量 (3)](../../20261211-ising-c4-09/polar/shell.md#一站弱损失)，
$$
                1-b_Y(\mu|_{U_j};i)=T_j^Y+o(d_j^2).
$$
确实该式的余量至多 $C T_j^Y$ 乘 $U_j$ 内源的最大平方势，后者在 $i\in E_0$ 时由[一致尾 (2)](shield.md#结论)及粗层 $u_j^2$ 趋零。对离开 $U_j$ 两倍球的中心也可直接用 $u_j^2$。固定球内的磨光按核平均和固定点撤场传递。用 $l(i)=p(i)$ 得 (6)。

## 慢增费用的移动与体位置障碍

记 $b_m^S=v_m^S-v_{m+1}^S$，取足够小的固定 $\xi>0$，令
$$
             E_m=\sum_{0\le n<m}2^{-\xi(m-n)} b_n^S .
$$
$E_m$ 只在本稿中表这份几何和。由同胞核在半胞内的下盖，$a_m u_m^3\le C b_{m-2}^S$ 对充分大 $m$ 成立。对 $j$ 充分大，
$$
 \begin{aligned}
       p[\pi_j]&\le p(i)-v_j^S+C E_j,\\
       [P(\mu)-P(\mu-\nu)]/|\nu|
            &\ge p(i)-v_m^S-C E_m \qquad
        (0<\nu\le\mu|_{U_j},\ m\le j,\ m\text{ 充分大}).
 \end{aligned}                                                     \tag{7}
$$
首式的粗层费用按同胞核的 Lipschitz 界，每层至多 $C2^{n-j}a_n u_{n-L}^3$，$L$ 固定足够大。细层按[外梯度 (4) 的证明](shield.md#体位置障碍延至指定点)，总和至多 $C a_j u_{j-L}^3$。有限初层的 $O(2^{-j})$ 可放入 $C E_j$，因至少一层 $b_n^S>0$。第二式只用 $n<m$ 的费用下盖。沿删除段移动首导与上述粗层相同，再减掉的每层误差至多
$$
       C a_n g_n^3 \mu(U_{n-L})^2\mu(U_m)
                 \le C2^{-\alpha(m-n)}(a_n u_{n-L}^3+a_m u_m^3).
$$
用 $a_n\le a_m$ 和三数乘积的立方和上盖即可。固定倍移位吸收入 $E_m$。得 (7)。

在[体位置障碍 (1)](../../20261211-ising-c4-09/diffuse/ambient.md#两种测度下的读数)用 $\lambda_j=d_j/\sqrt{1+c d_j^2}$，则 $\phi(\lambda_j)=d_j$。由 (4) 和饱和等式，$H_*[\pi_j]\le(c p(i)+o(1))d_j^3$。代入 (6)–(7)，展开到 $d_j^3$，得
$$
               p(i)T_j^Y+v_j^S
                   \le \tfrac32 c p(i)d_j^2+C E_j+o(d_j^2).        \tag{8}
$$

## 不预设慢增费用尾的速度

先有 $v_j^S=O(d_j^2)$。若否，取趋于无穷的一列创纪录层 $j$，使 $v_j^S/d_j^2$ 为截至该层的最大值且趋于无穷。固定大整数 $L$，对 $k=j-L,\ldots,j$，
$$
                  \sum_{k=j-L}^j E_k\le C v_j^S
$$
在上述序列充分晚时成立，$C$ 可取与 $L$ 无关。确实从 $j-L$ 起的 $b_n^S$ 总和至多 $v_{j-L}^S\le(1+o_L(1))v_j^S$。更早各项取 $b_n^S\le v_n^S\le (d_n/d_j)^2 v_j^S$，用 (3) 的慢变并从 $j-L$ 起求几何和。先固定 $L$ 送 $j$。在这段对 (8) 求和，左边至少 $(L+1)v_j^S$，右边除以 $v_j^S$ 后上极限至多固定常数，取 $L$ 大得矛盾。

同一估计现在给
$$
            \sum_{k=j-L}^j E_k\le C d_j^2
                      \qquad(j\text{ 充分大，先固定 }L).           \tag{9}
$$
在上述段落取 $E_k$ 最小的一层。因 $T_k^Y\ge T_j^Y,\ v_k^S\ge v_j^S$ 且 $d_k/d_j\to1$，由 (8) 先送 $j$ 后送 $L$，得到
$$
                    p(i)T_j^Y+v_j^S
                          \le \tfrac32 c p(i)d_j^2+o(d_j^2).        \tag{10}
$$

## 可用层上的真删除

取 (2) 所定各层，简称可用层。以 $z$ 在 $B_{r_j/8}(i)$ 中均匀取胞心。设 $B_{j,P'}$ 仍指 $i$ 的外梯度。在这些层，可以同时取得
$$
             M_C=(1+o(1))d_j x_C,\qquad
                       V_C\ge(\mathcal L(i)-o(1)) B_j x_C .
                                                                    \tag{11}
$$
首式由[两种分配 (4)](equilibrium.md)所用的单胞证明，平移平均后 $\lambda_X(C)=B_j^{1/3}(x_C+o(x(U_{j-2})))$，这里误差按绝对值平均。再用 $Z$ 的微分好点及 $\mu(U_j)\le C d_j x(U_{j-2})$。因为 $U_{j+2}\subset C$ 且 $x_C\ge x(U_{j-2})/A$，得到首式依概率成立。

次式用[逐支撑点 (7)–(10)](contact.md#逐个固定祖先取回完整的删除增量)，但须在壁费中保留 $B_{j,P'}$。固定任一 $P'$ 含 $i$ 于内部，$P'$ 可为全空间。取大倍数 $M$，在 $h_a=s\mu|_{P'\setminus C}+a\mu|_C,\ 0\le a\le s$ 下，
$$
          h_a\ge a\mu|_{U_j}+s\mu|_{P'\setminus B_{M r_j}(i)} .
$$
由 GHS 及[分离相对传递](../../20261211-ising-c4-09/cosine/relative.md)在 $C$ 上有
$$
     b_X(h_a;u)\le C b_X(s\mu|_{P'\setminus B_{M r_j}(i)};i)
                                      b_X(a\mu|_{U_j};u).
$$
可先选 $C$ 使 (11) 首式成立，且
$$
       \int_0^\infty\int_C w_C(u)b_X(a\mu|_{U_j};u)\,d\mu(u)\,da
                                            \le C_1 x(U_j),
$$
由平移的壁距离平均及 Markov 不等式。此选择不依 $P',s,M$。因此 (7) 的分胞误差沿 $d\nu\,da$ 积分，送 $s\to\infty$ 后至多
$C(M^{-\gamma}+\omega_M(j)) B_{j-\log_2 M,P'}x_C$。其中不用壁因子的项亦由同一分离式控制。固定 $P'$ 时，$(B_{j-\log_2 M,P'}/B_j)\to L_{P'}(i)$。分胞主项的外球中心在 $z$，用空球位置模和固定倍半径夹逼可换到 $i$，相对误差至多 $C M^{-\gamma}+o_M(1)$。对 $\ell_X,c_X$ 用[同探针饱和比 (8)](../../20261211-ising-c4-09/entropy/trace.md#同一探针的饱和斜率)的分胞式即可，误差也只乘 $B_j$。先送 $j$ 后送 $M$，固定价格层逐胞取均值公式、再用非负项的 Fatou，给 (11) 次式。由 $Z^3\mathcal L=c p(i)$，
$$
           U_C\ge V_C\ge(c\,p(i)+o(1))d_j^2 M_C .                  \tag{12}
$$

## 同一枚胞的 Y 损失

记 $D_C=M_C-y_C$，取固定整数 $L$，$j-L\le m\le j$。则
$$
 \frac{U_C}{M_C}\le
       p(i)T_j^Y+v_m^S+C E_m
                    -(p(i)-o(1))D_C/M_C+o(d_j^2).                \tag{13}
$$
先按 (7) 支付原价格。对 $L(\mu)-L(\sigma)$（此处 $L$ 为目标中的函数），撤去 $U_{j-L_0}\setminus C$ 中的源，$L_0$ 足够大固定。对分离探针的增量上盖仅多 $C\mu(U_{j-L_0})M_C=o(d_j^2) M_C$，由[删根一侧式](secant.md#探针和磁荷)。对各奖励增量则只用 GHS。

对外场按[真探针 (6)](true-probe.md#单胞和整层)和[磁荷 (6)](probe-loss.md#整个小胞替换)，主项为 $y_C$ 乘外场在 $i$ 的梯度。由 (3)，$J,q=o(d_j)$。还须控制 $J\int L_u\,d\mu_{\nu}(u)$，$\mu_\nu$ 为胞内磁荷分配。由 $\mu_\nu\le\nu$ 和几何和的 Cauchy，
$$
      \int L_u\,d\mu_\nu(u)\le C(M_C\mathcal E_X(\nu))^{1/2}
                                             \le C(M_C D_C)^{1/2}.
$$
最后一步按[活跃下盖下的合并望远镜 (4)](../../20261211-ising-c4-09/audit/compact.md#从分盒损失到三次能量)，只在本胞和后代用，宽度以上的直径核由起始胞支付。因此该误差至多 $o(1)D_C+o(d_j^2)M_C$。上述有界体窗公式用于固定胞的限制可沿磨光传递，右边的局部和已改为有限三点能量，外部几何和可对固定环带逐层传递。

对奖励层若 $C$ 横跨胞壁，直接用 $M_C$ 上盖该增量，较 $y_C$ 乘外梯度至多另付 $D_C+C d_{\min(n,j)}^2 M_C$，其中 $n$ 是奖励层号。遇墙概率至多 $C\min(1,2^{n-j})$。计入 $v_n$ 后同 (6) 的证明，总计 $o(1)D_C+o(d_j^2)M_C$。未碰壁层使用前段磁荷公式。故增量上盖为
$L_{j-L_0}^o y_C+o(1)D_C+o(d_j^2)M_C$。由 (3)，固定层数的 $T_{j-L_0}^Y-T_j^Y$ 至多 $C\sum_{k=j-L_0}^{j-1}u_k^2=o(d_j^2)$。用 (6) 得 (13)。

由[逐支撑点 (12)](contact.md#用内场费用闭合)及 (11)，
$$
                        D_C/M_C\ge(c/2+o(1))d_j^2 .
$$
这里须保留[原质量费用 (1)](../../20261211-ising-c4-09/packet/transfer.md#结论)右边为 $o(1)D_C$，可用上述合并望远镜支付胞内全部原质量三次和，等价于[09 删除系数 (5)](../../20261211-ising-c4-09/diffuse/loss.md)的 $a=1$。不能把 $o(1)M_C$ 直接当作 $o(d_j^2)M_C$。将此下盖与 (12) 代入 (13)，得
$$
        p(i)T_j^Y+v_m^S+C E_m
                      \ge(\tfrac32 c p(i)+o(1))d_j^2 .            \tag{14}
$$

## 恢复完整层号

给定足够大的任意层 $k$，固定 $L$，从 $k+L$ 起取首个可用层 $j$。如[代表稿末节](representative.md#全层的逐点比值)，不可用意味着 $q_{j+2}\le q_{j-2}/2$，故在找到可用层之前 $\sum_{n=k-2}^{j-1}q_n^2=o_L(1)$，不要求 $j-k$ 有界。因而 $d_j/d_k\to1$，$T_k^Y-T_j^Y=o_L(d_k^2)$，后者按 (3) 折回 $u_n^2$ 求和。由 (9) 在 $[j-L,j]$ 取 $m$ 使 $E_m\le C d_j^2/L$。此时 $v_m^S\le v_k^S$，$T_j^Y\le T_k^Y$。代回 (14)，先送 $k$ 后送 $L$，得到 (10) 的反向，即 (1)。

由 (1) 和 (3)，$v_j^S-v_{j+1}^S=o(d_j^2)$，故按定比几何卷积 $E_j=o(d_j^2)$。在可用层令 (13) 的 $m=j$，结合 (1)、(12) 及 $D_C$ 的下盖，全部主项必须取等。得 (2)。


## 两张表外梯度比的实际极限

令 $Z_Y=d(\lambda_Y)_{\rm ac}/d\mu$，允许为零。上述选择还给出
$$
 \boxed{\quad
     \left(\frac{B_j^Y(i)}{B_j^X(i)}\right)^{1/3}
                   \longrightarrow \sqrt c\,\frac{Z_Y(i)}{Z(i)}
             \qquad(\mu\text{ 几乎处处}),\qquad
       v_j^S=o(d_j^2)\quad\text{在 }\{Z_Y>0\}\text{ 上}.
 \quad}                                                            \tag{15}
$$
最后一项也是 $\mu$ 几乎处处的说法。为证，先取 $i$ 同时为 $\lambda_Y$ 关于 $\mu$ 的测度微分好点，即
$|\lambda_Y-Z_Y(i)\mu|(U_j)=o(\mu(U_j))$，此处绝对值为测度的总变差。由奇异部分的微分定理，即使 $\lambda_Y$ 含奇异部分也可如此取。在 (11) 选择胞时，同时保留[两种分配 (4)](equilibrium.md)用于 $Y$ 的结论，它与 $X$ 版本一样依概率成立。于是沿可用层得到
$$
      \lambda_Y(C)=(B_j^Y(i))^{1/3}
                  \left[Q_Y(\infty\nu)+o(x_C)\right],
                 \qquad \lambda_Y(C)/M_C\to Z_Y(i).
$$
第二项用 $\mu(U_j)\le C M_C$。

由 (2)，[截断透视费用](compression.md#压缩不等式)的松量 $(M_C-F(x_C,y_C))_+=o(M_C d_j^2)$。按 09 端[真三点势 (9)–(10)](../../20261211-ising-c4-09/diffuse/potential.md#从极小方向回到原测度)的逐胞不等式及紧接其后的有号方向试验，有
$$
                        Q_Y(\infty\nu)/x_C\to 1/\sqrt c .
$$
此处只在该稿每层几乎每个平移的共同好集上选胞，允许的胞心分布对平移绝对连续。具体由该稿 (9) 先得 $2P_W(\nu)/(M_C^3/x_C^2)\to\chi_W$，再以两边的小有号乘子得其 $B_C/L_C\to0$，最后在 (10) 送剂量到无穷。不是对一列预选胞直接使用其依概率结论。结合 $M_C/x_C\sim d_j$ 得 (15) 首项在可用层成立。不可用的连续段上两张表的外梯度均只变 $1+o(1)$，由[代表 (3)](representative.md#外梯度与累积荷)及上段的几何下降，故首项在完整层号成立。

若 $Z_Y(i)>0$，按[逐点势稿末节](equilibrium.md#求和与原控制)，将其中的 $|Z-Z(i)|\,d\mu$ 换为 $d|\lambda_Y-Z_Y(i)\mu|$，其余一槽用 $\lambda_Y(U_m)\le C_i\mu(U_m)$。即有
$$
          Z_Y(i)^2 T_j^Y
                  =(\tfrac32+o(1))(B_j^Y(i))^{2/3}.
$$
代回 (15) 首项与 (1)，得 (15) 次项。若 $Z_Y=0$，首项只给出实际梯度比趋零，不能按这一步作除法。

本稿所得关系仍容许 $\lambda_Y$ 与 $\mu$ 奇异，也容许在 $\{Z_Y=0\}$ 上原质量四次费用的尾与三次势同阶。即使可以去掉该尾，还需把同一原控制上的等势信息传到足以检验场律的真实探针族。以上没有把所选两表的变分目标与其它价格的极大点作同一化。
