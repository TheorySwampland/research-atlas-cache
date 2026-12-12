# 只给一张内壁的全正相位就够

Lacia，ising-max-09。候选。接[有限站时钟 (1)](clock.md)、[内向实场屏 (1)–(4)](inner.md)、[短边相接 (1)–(7)](chain.md)（后二篇 5c530a63），另用 04 [正方向三角式 (2)](../../20261211-scale-information/gap/cone.md)（12ef8741）、01 [内向 (4)](../../20261211-c4-01-dilation-order/rank/inward.md)（c5b2b5a4）、05 [外壁一层 (1)](../../20261211-ising-c4-05/zero/drop.md)（3fe1f95b）与 t13s [有号投影 (1)](../../20261211-tangent-uniqueness/higher/signed.md)（176765b9）。本页消去[移动计数稿 (1)](linear.md)的内根条件，只用其证明中的一张分隔壁。

## 原格结论

取题定三维最近邻单位耦合、精确临界、零场、无限体积自由原格。设 $v\ge0$ 为支在 $Q_{R/8}$ 的有限表，严格在首根前。记 $S=\partial Q_{R/4}$，$P_b=\partial Q_{bR}$，各半宽向下取整，$g=g_R$。沿用时钟稿的 $\mathcal A,\mathcal A^+,q,H,N$，记
$$
   \mathcal E=\{i:3R/8\le |i|_\infty\le7R/8\},\quad
   \mathcal D=\{i:R/2\le |i|_\infty\le3R/4\},\qquad
   T=gJ(v)=g\,\ell(\sin\sigma(v))/M(v).
$$
$R$ 充分大。假设
$$
         \Phi_S(v)\le B,\qquad
         \max_{i\in\mathcal A^+} q_i(v)\le a_0 ,\qquad B\ge1,       \tag{1}
$$
其中 $a_0\le1$ 为时钟稿的小格常数。则
$$
 \boxed{\begin{aligned}
       1+q_i(v)/g &\asymp_B 1+T &&(i\in\mathcal E),\\
       0\le H_{ij}(v)&\le C_B\,g^2(1+T) &&(i,j\in\mathcal D),\\
       1+T&\asymp_B N(P_1) .
 \end{aligned}}                                                    \tag{2}
$$
对 $f=\mathbf1_{\mathcal D}/(R^3g)$，沿外窗方向 $M(v+z f)$ 的第二枚正根倒数 $c_2$ 有 $c_2\le C_B$。上述各式对 $0\le u\le v$ 的每张非负角表也成立，使用自己的 $T$。相位与 $q$ 均随表非减。无须计数内根或把 $T$ 限在有界区间。

## 亏量付磁化比的总变差

令 $u=\lambda v$，$v\ne0$，$\lambda>0$。先把每个量都读在 $u$。对 $w\ge0$ 写 $p_i=D_w q_i$，04 正方向三角式 (2) 给
$$
   D_w H_{ij}=p_iq_j+p_j q_i-D_w\Gamma_{ij}
                      \ \ge\ |p_i q_j-p_j q_i| .                  \tag{3}
$$
有限图结论在每个给定角表及其严格根前小邻域由自由耗尽传到原格。记 $d_{ij}=H_{ij}/(q_i q_j)$，由内向实场屏 (1)，$0\le d_{ij}\le1$，$\sqrt{d_{ij}}$ 满足三角不等式。沿 $\lambda$ 增加取 $w=v$，有
$$
      \left|d\log(q_i/q_j)\right|
              \le \frac{dH_{ij}}{q_i q_j}
               = d(d_{ij})+d_{ij}\,d\log(q_i q_j) .               \tag{4}
$$
右侧第一项保留符号。对此项只需每一段的端值，无须估计 $d_{ij}$ 的总变差。

## 环上高磁化时所有归一向量接近

记 $U=1+\max_{\mathcal A}q_i/g$。按时钟稿 (1)，存在固定 $\nu>0$，在 $U\ge U_*(B)$ 时
$$
                   q_i\ge c_B g U^\nu\qquad(i\in\mathcal A).
$$
可减小 $\nu$ 至多为一。以下对 $\mathcal E$ 有
$$
                 \max_{i,j\in\mathcal E} d_{ij}
                                     \le C_B U^{-\nu/2}.           \tag{5}
$$
证明如下。取固定 $\eta>0$ 使 $(2+\beta)\eta<\nu/2$，$\beta<1$ 是滑动上幂。以 $o\in\mathcal E$ 为心，取 $l=\lfloor R/512\rfloor$，$s=\lfloor l U^{-\eta}/16\rfloor$。$U\le1+a_0/g\le C R^\beta$ 保证 $s$ 一致趋于无穷。$Q_{4l}(o)$ 位于 $\mathcal A$，其内非负实场的相位以 $\Phi_S$ 上盖。内向实场屏 (2) 中 $q_f\le C U$、$H_{ff}\le q_f^2$，所以 $N(Q_l(o))\le C_B U^{1+k_B}$。用 01 内向 (4) 取固定 $p>(k_B+2)/\eta$，遂有
$$
           N(Q_s(o))\le C_B(1+q_o/g_s)\le C'_B q_o/g_s
$$
因 $g_s/g\lesssim U^{\beta\eta}$。

任取 $i,j\in\mathcal E$，$|i-j|_\infty\le s/10$。取 $a$ 与 $i$ 相隔约 $s/2$，到 $j$ 的距离亦在 $[s/4,3s/4]$ 内，$a\in\mathcal A$。对 $x=i,j$ 各用自己作中心，在 $Q_s(x)$ 内给定内壁，两个相互分离的小盒给站 $x,a$ 的预测各至多 $C g_s$。故
$$
     H_{xa}\le C g_s^2[1+N(Q_s(x))]\le C_B g_s q_x,\qquad
     d_{xa}\le C_B g_s/q_a \le C'_B U^{\beta\eta-\nu}.
$$
此处**未**预设 $q_i/q_j$ 有上盖。由平方根三角式得同样的 $d_{ij}$ 上盖。仿短边相接稿 (7)，在 $\mathcal E$ 中连 $O(R/s)$ 条短边，从而任意两站满足 $d_{ij}\le C_B U^{(2+\beta)\eta-\nu}$。即 (5)。

从 $U$ 首次达到足够大的固定二幂起，在 $2^k\le U\le 2^{k+1}$ 的一段积分 (4)。$q_i,q_j$ 单调，起点下盖 $c_B 2^{k\nu}g$，终点至多 $2^{k+1}g$。用 (5) 得
$$
        \int_{\text{该段}}\left|d\log(q_i/q_j)\right|
                            \le C_B(1+k)2^{-k\nu/2} .
$$
对最后不满一档亦成立。首档起点的比上下有界，故求和得到
$$
        1+\max_{\mathcal E}q_i/g\le C_B(1+\min_{\mathcal E}q_i/g).
                                                                    \tag{6}
$$
若 $U$ 未达到该门槛则 (6) 直接成立。零表同样成立。

## 通过一层壁把环读数换为远端读数

回到 $v$，写 $V=1+\max_{\mathcal E}q_i/g$。当 $V$ 大时，(6) 保证[短边相接 (1)](chain.md) 可用 $Q=\max_{\mathcal E}q_i$ 和 $K=C_B$。$V$ 有界时用 $H_{ij}\le q_iq_j$。两种情形都有
$$
        \max_{\mathcal D\times\mathcal D} H_{ij}\le C_B g^2 V,\qquad
             N(P_1)\le N(P_{0.78})\le C_B V.                      \tag{7}
$$
末式用内向实场屏 (2) 的外向版本，取 $W=\mathcal D$、外壁 $P_{0.78}$，保留固定比例的余宽。$q_f=O(V)$、$H_{ff}\le C_B V$，且 $1+q_f\asymp_B V$，故 (4) 后的扣首估计也给 $c_2\le C_B$。

取一站 $x$ 的半径约 $0.85R$，位于 $\mathcal E$。从 $P_{0.81}$ 给定的信息出发，$x$ 在外部的小盒内，单点预测至多 $C g$。故 $q_x/g\le C N(P_{0.81})$。用 (6)、05 外壁一层 (1) 和 (7)，对任意预定 $\epsilon>0$ 有
$$
       V\le C_B N(P_{0.81})
         \le C_B\epsilon N(P_{0.78})+C_{B,\epsilon}(1+T)
         \le C'_B\epsilon V+C_{B,\epsilon}(1+T).
$$
先固定使 $C'_B\epsilon<1/2$ 的 $\epsilon$，再取 $R$ 充分大。反向由 t13s 有号投影 (1) 的远端泛函上盖，先将 $\sin\sigma(v)$ 投到 $P_1$，得 $T\le C N(P_1)$。又 $N(P_1)\ge1$。合并即得 (2)。

## 实际切线上的口径

按[移动计数稿](linear.md)的记号固定一条实际切线、非负有界体窗 $v$ 和物理 $R$，支在 $Q_{R/8}$，$F(v)\le1$。将该稿 (1) **换成**
$$
           \sup_{0\le t<1}\limsup_{\rm 格}
                   \Phi_{S_{\rm 格}}(t v_{\rm 格})\le B .          \tag{8}
$$
只对所用实现格要求。则该稿 **(2)–(4)** 全部成立，常数只依赖 $B$ 与模型。另有 (2) 首行的点比较，严格根前在 $\mathcal E$ 内成立。每一行允许自己的归一化和自己的体窗密度上界。

确实固定 $t<1$ 后格上 $M(t v_{\rm 格})$ 最终有该行自己的正下界，$q_i\le Cg_{\rm 格}/M$ 在 $\mathcal A^+$ 一致，由站点小盒预测即得。故格截顶自动满足，(1) 可用 $B+1$。不需要在传格前把整行剂量统一到首根。按该稿末两节，远端泛函、分离磁插入和体窗都可传格，端点条件特征函数的共同连续模给 $t=1$ 及变动剂量版本，首根恰在一时 $c_2$ 的口径也相同。对 $F(v)<1$ 的行，若只在 $t=1$ 有相位的格上上盖，亦由单调性推出 (8)。

故[缩点磁标 (1)](../projection/mark.md)的列若在各自的 $R=8r_n$ 有一致的 (8)，则该稿 (2) 成立。这个充分条件对两条切线可各自验证，应用[夹逼](../projection/pin.md)仍须有同一列缩点窗和跨场截顶。这里没有证明 (8) 对所有实际切线、所有窗统一成立。
