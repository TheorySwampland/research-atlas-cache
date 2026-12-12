# 清洁环的收缩与全正相位

ising-05 · Lacia。条件证明。有限图部分接[复鞅差 (1)、(7)](martingale.md)和[正钉覆盖 (1)](cover.md)，格上接[清洁中转 (1)、(3)](../relay.md)及 t13s [有号投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[滑动幂 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)的候选输入。本稿处理完整原格上的无源缓冲，切面穿过虚源时需另作处理。

## 结论

取三维临界最近邻零场无限自由格，$G$ 为二点，$g_s^2=G(0,\lfloor s\rfloor e_1)$，$s\ge1$。$v\ge0$ 为有限支撑的站表，$W=\sigma(v)$，沿 $0\le t\le1$ 有 $M(t)=E e^{\mathrm i tW}>0$。定义
$$
 J(t)=\frac{\ell(\sin(tW))}{M(t)},\qquad
 \ell(f)=\lim_{|y|\to\infty}\frac{E[f\sigma_y]}{G(0,y)} .
$$
在与源分离的有限集 $P$ 上，$\Phi_P(t)$ 表给定 $P$ 全正的条件特征函数从零提升的相位，$D_P(t)=\Phi'_P(t)$。假设 $R\ge1$，且
$$
       \operatorname{supp}v\ \cap\
       \{x:R/2\le |x|_\infty\le3R/2\}=\varnothing .
$$
则存在模型常数 $c_*,C_*>0$，满足
$$
 \boxed{\begin{gathered}
   g_R J(1)\le c_*,\qquad P\subseteq
      \{x:3R/4\le |x|_\infty\le5R/4\}\\
   \Longrightarrow\qquad
       0\le D_P(t)\le C_*g_R J'(t),\qquad
       0\le\Phi_P(t)\le C_* g_R J(t)
                \quad(0\le t\le1).
 \end{gathered}}                                                    \tag{1}
$$
特别地，$v$ 支在 $Q_r$、$R>100r$，且 $g_RJ(1)\to0$，则 $Q_R$ 整壁全正相位一致趋零。此处 $R$ 可先取整格半径。没有对 $g_r|v|/(1-F(v))$ 作上盖假设。

由[复鞅差稿](martingale.md)对 $A_P=E[e^{\mathrm i tW}\mid\sigma_P]/M(t)$ 的同一振幅估计，减小 $c_*$ 后还有
$$
 \begin{aligned}
   \|\Im A_P\|_\infty+\|\Re A_P-1\|_\infty^{1/2}
            &\le Cg_R J(t),\\
   \|\partial_t\Im A_P\|_\infty&\le Cg_R J'(t),\\
   \|\partial_t\Re A_P\|_\infty&\le Cg_R^2 J(t)J'(t).
 \end{aligned}                                                      \tag{2}
$$
确实在该稿取 $B=\Phi_P(t)$，用 $\partial_t A_P=A_P(\mathrm i X_P-Y_P+Q)$ 及 $\|Y_P-Q\|_\infty\le C B D_P$。$B=0$ 时可先用任意小的正上盖。

## 远端与单站

全部有限图估计先作自由耗尽。固定 $v$ 和有限图样时，分母 $M(t)$ 在整段有正下界，故充分大有限图均在首根前。每一条件特征函数的模至少为 $M(t)$，由 09 端[正虚角 (1)](../../20261211-ising-c4-09/tube.md)在全图对实场施用，令实场趋向所需正负钉扎。相位提升与导数因而随耗尽传递。凡需小相位，预留严格余量，或以略大的上盖取极限。

写 $q_y(t)=E[\sigma_y\sin(tW)]/M(t)$。有
$$
       q_y'(t)=\Gamma_{y,v}(\mathrm i tv)\ge0,\qquad
       \lim_{|y|\to\infty}q_y'(t)/G(0,y)=J'(t).
$$
这里第一式的非负性用虚轴删图公式，第二式只对有限站表上函数的有限线性组合取极限。若 $v\ne0$，同一删图公式及删图压差非负给 $\Gamma_{y,v}(\mathrm i tv)\ge G(y,v)$，从而 $J'(t)\ge\sum_i v_i>0$。空源各式平凡。对无源单站 $x$，若 $\Phi_{\{x\}}(t)\le1/32$，用[复鞅差 (7)](martingale.md)只揭这一站。真实概率各半，条件均值差为 $2G(y,x)$，$X$ 之差为 $2D_{\{x\}}$，故
$$
       \Gamma_{y,v}(\mathrm i tv)
          \ge c G(y,x)\,D_{\{x\}}(t).
$$
令 $y$ 趋于无穷，固定 $x$ 时 $G(y,x)/G(0,y)\to1$，于是
$$
    \Phi_{\{x\}}(t)\le1/32\quad\Longrightarrow\quad
              D_{\{x\}}(t)\le C J'(t).
                                                                    \tag{3}
$$
因而 $J(1)$ 充分小时，每一无源单站全程满足 (3) 的前提。否则到首次等于 $1/32$ 时积分即矛盾。

## 小盒内部和外壁

省略 $t$。取一个足够小的固定 $\alpha>0$，只依赖清洁中转的参数。对足够大的二幂 $s$，以 $x$ 为心取小盒 $P=Q_{\lfloor\alpha s\rfloor}(x)$ 和壁 $S=\partial Q_{s/4}(x)$。假设壁及内部无源，且 $\Phi_S,\Phi_P\le B\le1/16$。则
$$
             D_P\le C_0 g_s J'+ C_0 B^2 D_S.                        \tag{4}
$$

先记一条实零场比较。对仅读 $S$ 的中心化递增实函数 $H$，
$$
   0\le E[H\mid P\text{ 全正}]
      \le C\,\operatorname{Cov}_0(H,\sigma_x)/g_s
      \le C g_s\ell(H).
                                                                    \tag{5}
$$
首界下侧用 FKG。上侧用[中转 (3)](../relay.md)，在其半径 $s/4$ 的完整盒内选给定的小比例内盒，使之包含 $P$，对满足 $P$ 全正的全部内图样求和后除以该事件概率。再对 $H,\sigma_y$ 用[中转 (1)](../relay.md)，除以 $G(0,y)$ 送远得末步。

对 $S$ 上的 $U_S,H_S$ 用[复鞅差 (1)](martingale.md)，远站 $y$ 不必与源分居壁的两侧。取远端得到
$$
       \ell(H_S)\le C J' + C B D_S \ell(U_S)
                    \le C J' + C B^2 D_S/g_s .
                                                                    \tag{6}
$$
末步用 $|\ell(U_S)|\le C E|U_S|/g_s$，这是有号投影对小盒位置 $x$ 的平移，$x$ 在送远前固定。给定 $S$ 后，$P$ 和读源的区域独立，故 $V_P(+)=E[V_S\mid P\text{ 全正}]$。由 FKG，$E[U_S\mid P\text{ 全正}]\ge0$。所以
$$
  cD_P\le V_P(+)\le E[H_S\mid P\text{ 全正}]
                              \le Cg_s \ell(H_S).
$$
与 (6) 合并即得 (4)。

## 随磁荷收缩的清环

选定 $\alpha$ 后，固定大的 $s_0$ 使 (4) 对二幂 $s\ge s_0$ 可用。对 $s<s_0$，$Q_{\lfloor\alpha s\rfloor}$ 站数有共同常数上盖。以下只用 $s=1,2,4,\ldots$。令
$$
     d_x(t)=R/2-\big||x|_\infty-R\big|-K R g_R J(t).
$$
常数 $K$ 稍后取大。称 $(x,s)$ 在时刻 $t$ 可用，若 $s\le d_x(t)$。可用盒只有有限枚，且随 $t$ 增大只能退出。记 $P_{x,s}=Q_{\lfloor\alpha s\rfloor}(x)$。本段暂设在某一时刻
$$
                   \Phi_{P_{x,s}}(t)\le\epsilon
                    \quad\text{对全部可用盒}.                       \tag{7}
$$

若 $s\ge s_0$，$S=\partial Q_{s/4}(x)$ 可由至多 $N=N(\alpha)$ 枚 $P_{x',s/2}$ 覆盖，中心 $x'$ 取在 $S$ 上。可增大 $s_0$ 保证小盒半径至少一。因为 $d_{x'}(t)\ge d_x(t)-s/4$，这些盒都可用。把 $S$ 分成落于相应盒中的片，由实场相位单调和[正钉覆盖 (1)](cover.md)得
$$
          \Phi_S\le 2N\epsilon,\qquad
          D_S\le C\sum_{x'}D_{P_{x',s/2}} .
$$
第一式也可逐片用[正虚角 (3)](../../20261211-ising-c4-09/tube.md)相位增量上盖。取 $\epsilon$ 充分小，使 $B=2N\epsilon<1/16$。令
$$
        T(t)=\max_{(x,s)\text{ 可用}}\frac{D_{P_{x,s}}(t)}{g_s}
$$
空集取零。由 (4) 及 $g_{s/2}\le C g_s$，各 $s\ge s_0$ 的商至多为 $C_0 J'+C_1 N B^2 T(t)$。$s<s_0$ 的盒只须分成单站，用 (3) 和正钉覆盖得 $C_{s_0} J'$。此处再要求 $\epsilon$ 乘微观盒的最大站数小于 $1/16$，由 (7) 单站相位至多 $\epsilon$。最后选 $\epsilon$ 使 $C_1 N B^2\le1/2$。因而
$$
             T(t)\le C_2 J'(t)\qquad\text{只要 (7) 成立}.             \tag{8}
$$
$C_2$ 与 $K,R,t,v$ 无关。

假设有可用盒首次在 $t_0$ 达到 $\epsilon$。因为可用时间为从零开始的闭区间、盒数有限，该时刻存在。取达到者 $(x,s)$。对 $0\le t\le t_0$，同心盒的最大可用二幂 $u(t)$ 满足
$$
                   s\le u(t)\le d_x(t)<2u(t).
$$
对导数用正钉包含单调性，再用 (8)，有
$$
       D_{P_{x,s}}(t)\le D_{P_{x,u(t)}}(t)
                     \le C_2g_{u(t)}J'(t)\le C_3 g_{d_x(t)}J'(t).
$$
这一步只替换导数上盖，积分左边始终是原来同一枚盒。故
$$
   \epsilon=\Phi_{P_{x,s}}(t_0)
      \le \frac{C_3}{K R g_R}
            \int_{d_x(t_0)}^{d_x(0)}g_u\,du\le C_4/K .
                                                                    \tag{9}
$$
最后用 $g_u\le C(R/u)^\beta g_R$，$1\le u\le R$，其中 $\beta<1$。预取 $K>2C_4/\epsilon$ 即矛盾。故所有时刻 (7) 和 (8) 成立。

## 固定清环

若 $g_R J(1)\le 1/(8K)$，则 $3R/4\le |x|_\infty\le5R/4$ 时 $d_x(t)\ge R/8$。$R\ge8$ 时用小于等于 $R/8$ 的最大二幂 $s$，该环可由固定数目 $N_*$ 的可用盒覆盖，每盒由 (8) 有 $D_{P_{x,s}}\le C g_R J'$，从零积分给 $\Phi_{P_{x,s}}\le C g_R J$。$1\le R<8$ 时 $g_R$ 有正下界，减小 $c_*$ 即可全程用单站 (3)。将 $c_*$ 再减小，使这些盒的相位上盖之和小于 $1/32$。分片并用正钉覆盖，得到 (1)。全程只在每个小盒或每份覆盖的相位已小时使用小相位论证。

在实际磁切线上，对逐枚固定有界紧支正窗、固定正距的清环，可先在充分晚的原格使用 (1)–(2)，按 01 端[消息的传递](../../20261211-c4-01-dilation-order/terminal/message.md)传 $M,J$ 及其固定阶导数。格上 $g_R J$ 与连续端相应读数在共同磁单位下换算，门槛可留一份严格余量。这里不主张切线上给定整张壁的条件律存在或具有 Markov 性。贴源切面另见[壁距加权版](wall.md)。Comparator C 仍待证。
