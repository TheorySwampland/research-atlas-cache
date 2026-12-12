# 一对外置磁针给出的局部正场代价

本页研究[删盒压差](active.md)的另一种代价。使用[正钉二次界](deletion.md)、t13v [相邻环带三段 (5)][series]、t13s [四点热分离 (1)][heat]。本页的梯度归纳为候选推导。没有由这些界消去近点二阶热项。

## 几何和结论

沿用[活跃点稿](active.md)的 $R,u,p_i,h_i,A,\mu,r_j,K_j,J$。另假设全部允许施场的位置属于预先指定的点表 $E$，$A\subset E$。对每个 $0\le j\le J$ 和每个 $i\in E$，有一对选好的探针 $a,b$，满足
$$
   |a-i|_\infty,|b-i|_\infty, |a-b|_\infty\in[100r_j,1000r_j],
                      \qquad \operatorname{dist}(\{a,b\},E)\ge c_0 r_j .
                                                                    \tag{1}
$$
按 $i$ 可共用同一对，所有对组成 $\mathcal A_j$。这里只取距离和间隙为固定比例的一种写法。可在带间隙的[临界支撑](skeleton.md)上按足够粗的同胞父层选取，比例常数可放宽，需使[热分离式 (1)][heat]适用。记 $Q_{ab}(h)=E_h\sigma_a\sigma_b$，令
$$
   U=\sum_{j=0}^J w_j\sum_{(a,b)\in\mathcal A_j}
                   \frac{Q_{ab}(h)-G_{ab}}{q_{r_j}},
              \qquad w_j\ge c(1+j)^{-p},\qquad p>0 .
$$
GKS 给 $U$ 非负非减，且每项关于真实单站场满足[顶点稿 (1)](../vertex.md)的二阶等式。另要求以下两项中至少一项成立。

* 全部 $p_x$ 不超过充分小的固定正数，见 (5)。
* 任意不同活跃站的距离至少为充分大的固定常数，此时允许硬钉。

若
$$
                    u\partial_{p_i} U\le C_0\quad(i\in A),
$$
则仍有
$$
      \boxed{\quad
        \mu(B_{r_j}(i)\setminus\{i\})
                      \le C(1+j)^p/K_j \qquad (i\in A).
               \quad}                                             \tag{2}
$$
常数可依赖几何和权的常数，不依赖各站的剂量。若改用 $w_j\ge c K_j^{-\theta}$，$0<\theta<1/2$，则右边相应为 $C K_j^{\theta-1}$。

## 归纳

与[活跃点归纳 (4)–(5)](active.md)相同，令 $E_j(i)=B_{r_j}(i)\setminus B_{r_{j+1}}(i)$，从 $J$ 向较小下标归纳，假定对每个 $l>j$ 已有 $\mu(E_l(x))\le D d_l$，$d_l=(1+l)^p/K_l$ 或 $K_l^{\theta-1}$。由滑动幂可相加为
$$
     \mu(B_{r_l}(x)\setminus\{x\})\le C D d_l
                          \qquad (x\in A,\ l>j).
$$
设 $r=r_j$，$q=q_r$，固定 $i\in A$。本层只需证
$$
       \partial_{p_i}Q_{ab}(h)\ge c q^2
                                       \sum_{x\in E_j(i)}p_x .       \tag{3}
$$
的确这给 $C_0\ge c w_j K_j\mu(E_j(i))$。取 $D$ 足够大后只须从足够大的固定 $j_0$ 起证 (3)。较粗有限多层仍由覆盖控制。去掉 $i$ 的场后，$\partial_{p_i}$ 等于真实格剂量微分在去场处的值乘 $(1+p_i m_i(h^{\circ i}))^{-2}\ge1/4$，故以下假定本站场为零。

## 连接到外针的两点比

先证对 $z=a,b$ 和任意给定 $\xi>0$，可使
$$
                    1-\Gamma_h(i,z)/G_{iz}\le\xi                    \tag{4}
$$
对 $j\ge j_0$ 成立，$j_0$ 允许依赖 $\xi,D$。固定大 $L\gg1000$，将场按距 $i$ 的半径 $Lr,2Lr$ 分成内、中、外三组 $H,V,W$。由[三段压差 (5)][series]的第一步及 $1-e^{-(A+B)}\le(1-e^{-A})+(1-e^{-B})$ 对非负量的应用，
$$
 \begin{aligned}
     1-\Gamma_h(i,z)/G_{iz}
       &\le 1-\Gamma_{H+V}(i,z)/G_{iz}
           +1-\Gamma_{V+W}(i,z)/G_{iz} \\
       &\quad+2(P(H+W)-P(H)-P(W)).
 \end{aligned}
$$
这里 $P$ 为零场归一压强，$h$ 记撤去本站后的外场。外两层 $V+W$ 的损失至多 $C q_{Lr}/q$，由 GKS 和全正臂上盖。取 $L$ 固定充分大即可压到 $\xi/3$。交叉压差至多 $\sum_{x\in H}p_x m_W(x)$，逐站加入 $H$，先由 GHS 在该单站的每一剂量上将已加的其它场撤去，再用单站公式 $\log(1+p_x m_W(x))$ 上盖。

把 $B_{2Lr}(i)\cap A$ 以 $C_L$ 个半径 $r_{j+1}$ 的活跃中心球覆盖。故该盒总 $\mu$ 质量至多 $C_L(D d_j+1/u)$，交叉项至多 $C_L\sqrt{K_j}(D d_j+1/u)$。对于 $j=J$ 可直接用有限站。上式中的 $1/u$ 在最细尺度乘 $\sqrt{K_j}$ 可能不小，以下说明如何去掉。

先用第一种起步条件
$$
       \max_{x\in E}p_x\le\zeta,\qquad
                              \zeta>0\ \text{充分小}.               \tag{5}
$$
有此条件，上段的 $1/u$ 换成 $\zeta/u$，交叉项即可小于 $\xi/3$。第二种起步条件留待末段处理。

内两层 $H+V$ 用[二次界 (1)](deletion.md)和 [t13v 四点位置 (3)][weak]。近 $i$ 处本站已去，近 $z$ 处有空隙 (1)，故相对损失至多
$$
      C_L\left(K_j(D d_j+\zeta/u)^2+
                              D^2\sum_{l>j} K_l d_l^2\right).
$$
令 $\zeta$ 小，再令 $j_0$ 大，这一上盖小于 $\xi/3$。这里两种 $d_l$ 均满足 $\sum_{l\ge j} K_l d_l^2\to0$。于是 (4) 成立。

## 删图中再留一份局部磁化

令 $T=A\cap E_j(i)$，$M=\sum_{x\in T}p_x$。对任意自由删图 $D'$ 和 $y=a,b$，
$$
     m_{D'}(y;h|_T)\ge
          \sum_{x\in T}p_x G^{D'}_{xy}-\xi q M                       \tag{6}
$$
仍取足够小的 $\zeta$ 及足够大 $j_0$。逐站加场。加入 $x$ 的增量为 $p_x\Gamma_{xy}^{D'}/(1+p_x m_x^{D'})$，其中背景为已加的站。缺站两边都取零。分母中磁化由 GHS 上盖到 $\sum_{l\in T\setminus x} G_{xl} p_l$，这里只需用更简单的 $p_x m_x^{D'}\le\zeta$。对协方差的损失用[二次界 (1)](deletion.md)，删图的四点上盖只需 [t13v 四点位置 (3)][weak]中两配对积的证明，将其中的二点上盖为未删图的二点即可。因 $|x-y|\asymp r$，在 $x$ 处只用去自势，在 $y$ 处有空隙，绝对损失同样至多
$$
      C q\left(K_j(D d_j+\zeta/u)^2+
                                 D^2\sum_{l>j}K_l d_l^2\right).
$$
相加得 (6)。

由[双流删除 (2)][del]，对 $z,y$ 遍历 $a,b$ 的两种排列，令 $D'$ 为对应根 $iz$ 的删图，
$$
 \partial_{h_i}Q_{ab}(h)=
        \sum_{(z,y)} G_{iz} E_K
               [e^{-2(P_G(h)-P_{D'}(h))} m_{D'}(y;h)] .
$$
先按 FKG 将磁化降到只留 $T$。由 (6) 及 $\sum_{x\in T}p_x G_{xy}^{D'}\le C q M$，再用 (4) 控制指数因子平均损失，得到
$$
   \partial_{h_i}Q_{ab}(h)\ge
     \sum_{x\in T}p_x\operatorname{Cov}_0(\sigma_a\sigma_b,
                                         \sigma_i\sigma_x)
                         -C\xi q^2 M .
$$
配对系数由同一删除式在零处再求导。由[热分离式 (1)][heat]，这里每项协方差至少为 $c q^2$。取 $\xi$ 足够小即得 (3)，完成带 (5) 的证明。

## 硬端的有限起步

上面起步的困难发生于 $r$ 仍在有限格站量级时。若任意两枚不同的活跃站间距预先至少为某个固定大常数 $L_0$，则 (2) 对任意硬钉成立。确实 $r<L_0$ 的待证环带为空。其余各环 $K_j/u^2=q_{r_j}\le C L_0^{-2\alpha}$，所以 (4) 及 (6) 中的 $\zeta/u$ 仍可取 $1/u$。在 (6) 单站分母只需用二上盖，首项保留一半，最后统一减小 $\xi$。这就给出同一推导。应用时可把候选支撑的最近点距预先取得充分大，或从开始规定每站 $p_x$ 有充分小的共同上限。

[series]: ../../20261211-ising-kac-fold/series.md
[heat]: ../../20261211-tangent-uniqueness/thermal/separation.md
[weak]: ../../20261211-ising-kac-fold/weak.md
[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
