# 折叠无源电流附面集的磁容量

取三维临界最近邻、零场无限自由态，$G(x,y)=G(y-x)$，$q(r)=G(re_1)$，$\chi_r=\sum_{\lVert x\rVert_\infty\le r}G(x)$，$J_r=r^3q(r)^2$。本稿使用两项尺度界

$$
 \chi_r\asymp r^3q(r),\qquad
 \frac{q(t)}{q(r)}\le C\frac rt\quad(1\le r\le t).                 \tag{1}
$$

它们由[平面删键尺度界](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)与滑动红外界给出。首式及 $\chi$ 单调还给 $q(t)/q(r)\ge c(r/t)^3$。MMS 给 $q(\lVert x\rVert_1)\le G(x)\le q(\lVert x\rVert_\infty)$。距离未标时一概取最大范数。

在关于格面 $\Pi=\{x_1=0\}$ 对称的有限自由盒 $\Gamma$ 上，记 $\theta$ 为反射，$H=\Gamma\cap\{x_1>0\}$。把一份无源整数电流两半的正占据边折到同一半；$B\subset H$ 为在折后能沿这些边接到 $\Pi$ 的**全部**顶点。取对称盒耗尽，允许 $B$ 取任一局部弱聚点。下文只用它在有限窗中的分布。

设 $C_*$ 是一个非负平移不变的瞬态对称 Markov Green 核，$C_*(x,y)\ge c_* G(x,y)$。对有限 $F$ 记其平衡荷为 $e_F$，$\operatorname{cap}_*(F)=\sum e_F$。以下仅用 $e_F\ge0$，它支撑于 $F$，且 $C_*e_F\le1$ 于全格。

**结论。** 设 $R\to\infty$ 取二幂尺度，$\epsilon_R\downarrow0$，满足

$$
     J_R=R^{o(1)},\qquad
     J_R/J_r\le (R/r)^{\epsilon_R}
                  \quad(1\le r\le R,\ r\text{ 为二幂}).             \tag{2}
$$

则任一固定 $0<c<C<\infty$、$F_R=B\cap\{x_1\ge cR,\ |x|\le CR\}$ 都满足

$$
                      q(R) E\operatorname{cap}_*(F_R)\to0.        \tag{3}
$$

若全尾 $J_r=r^{o(1)}$，给定正数 $\epsilon$，$J_r r^{-\epsilon}\to0$，故可取任意晚的二幂前缀新低。逐个对 $\epsilon=1/j$ 取严格递增的尺度即得 (2)。不需要实际振幅在连续尺度上慢变。

核心是先把附面集的局部少访概率上盖成普通带源磁根的少访概率，代价是普通双真空从标点接到镜面的概率。然后只在内半段壳作检验，代价便随壳数指数下降。各壳独立按其实际磁量归一。证明接续[折叠真空恒等式](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/folded-vacuum-dirichlet.md)、[镜面估计](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md)和[逐层删簇的磁势平移](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/ordered-shell-magnetic-charge.md)。

## 1. 同一批标点下的折叠电流与普通双真空

记 $Z_T$ 为图 $T$ 的无源整数电流配分，等价地以每站公平先验归一的自旋配分。对 $M\subset H$，在折后电流中只保留 $M$ 不碰 $B$ 的记录，揭尽从 $M$ 可达的顶点并 $U$ 和内部两色整数。则 $U\subset H$，给定 $U$ 的内部整数均无源，每个并图分量至少有一个标点，每条外接键的整数为零。孤立标点也算一枚分量。记这批合法内部整数的总权为 $a_M(U)$。同样揭法有三种外围权

$$
 h(U)=\frac{Z_{\Gamma-U-\theta U}}{Z_\Gamma},\qquad
 v(U)=\left(\frac{Z_{\Gamma-U}}{Z_\Gamma}\right)^2,\qquad
 w(U)=\left(\frac{Z_{H-U}}{Z_H}\right)^2 .
$$

$\sum_U a_M(U)h(U)$ 是折后不碰 $B$ 的概率；$\sum_U a_M(U)v(U)$ 是两份**独立全图无源电流**中 $M$ 的整套可达集不碰面的概率；$\sum_U a_M(U)w(U)=1$ 是两份自由半盒无源电流的总概率。以下求和一律限 $U\subset H$。对触 $A$ 的键全部从零增回，用 GKS 比较两图对数配分导数，得 $Z_{T-A}/Z_T$ 在 $A\subset T$ 固定时随 $T$ 增大而不增。对 $A=\theta U$ 用 $\theta H\subset\Gamma-U\subset\Gamma$，再用对称性，得到

$$
                       v(U)\le h(U)\le\sqrt{v(U)w(U)}.              \tag{4}
$$

若 $x\in H$，在余图 $\Gamma-U-\theta U$ 中以同样方式折叠，原 $x$ 接面的条件概率是 $G_{\Gamma-U-\theta U}(x,\theta x)$，删点行列补零。事实上在给定折后整数中，对从 $x$ 到面的固定一条折路逐键取一个可辨单位并改换半侧，得到镜像两源的等权记录。反向的镜像两源必触面。此为 [Duminil-Copin–Panis 引理 2.3](https://arxiv.org/html/2404.05700v2#S2.SS2) 的镜像对换源。特别有 $\Pr(x\in B)=G_\Gamma(x,\theta x)$。取 $M=\{x\}$，由 (4) 及 Cauchy–Schwarz 得

$$
 1-G_\Gamma(x,\theta x)\le\sqrt{\Pr_{00,\Gamma}(x\not\leftrightarrow\Pi)},
 \qquad
 \Pr_{00,\Gamma}(M\leftrightarrow\Pi)\le2\sum_{w\in M}G_\Gamma(w,\theta w). \tag{5}
$$

第二式对任意 $M$ 由并合界成立。$00$ 表示两份独立无源电流的正整数并图。

取 $b=\theta x$，$K$ 为一份 $xb$ 源和一份独立无源的并图中从 $x$ 可达的完整分量。将 $h$ 拆为 $v+(h-v)$，用 $G_{\Gamma-U-\theta U}(x,b)\le G_{\Gamma-U}(x,b)\le G_\Gamma(x,b)$，得

$$
\begin{aligned}
 \Pr(x\in B,\ B\cap M=\varnothing)
 &=\sum_U a_M(U)h(U)G_{\Gamma-U-\theta U}(x,b)\\
 &\le\sum_U a_M(U)v(U)G_{\Gamma-U}(x,b)
       +G_\Gamma(x,b)\Pr_{00,\Gamma}(M\leftrightarrow\Pi)\\
 &\le G_\Gamma(x,b)\left[\Pr^{xb,0}_\Gamma(K\cap M=\varnothing)
                      +2\sum_{w\in M}G_\Gamma(w,\theta w)\right].    \tag{6}
\end{aligned}
$$

中行用了 $\sum a_M(h-v)\le1-\sum a_M v$。末行中第一笔是把避面限制撤下。给定 $M$ 所及分量在普通并图中未碰 $x,b$，剩余两色的配分恰给那条磁腿。这个比较不要求把一份无源的折叠分量与另两份无源的并图作逐边耦合。

## 2. 远端平移的统一误差

对 $M\subset H$ 及 $v_0\in\theta H$，记 $U(M)$ 为全图普通双真空中从 $M$ 可达的所有站，$T=\Gamma-U(M)$。设

$$
 L_M(x,v_0)=E_{00,\Gamma}G_T(x,v_0),\qquad
 L_M^+(x,v_0)=E_{00,\Gamma}\big[\mathbf1_{\{U(M)\subset H\}}G_T(x,v_0)\big].
$$

$(5)$ 给 $0\le L_M-L_M^+\le 2G_\Gamma(x,v_0)\sum_{w\in M}G_\Gamma(w,\theta w)$。与 (6) 末步同理，$L_M^+(x,v_0)$ 是 $xv_0+0$ 双电流中从 $M$ 出发既不触面、也不触 $x$ 的未归一质量，总分母为 $Z_\Gamma^2$。这一事件只看正半边及正半边与面的连边。沿 $\Pi$ 切开，对每色记录这半边在面上产生的源奇偶。面内键可拆成两侧各一条平行的半耦合键，整数权卷积不变。切开的两半在每色奇偶匹配下相乘，每侧权除以 $Z_\Gamma$。于是

$$
 L_M^+(x,v_0)=\langle A_{x,M},A_{\theta v_0}\rangle,\qquad
 0\le A_{x,M}\le A_x\ \text{逐坐标},\qquad
 \langle A_a,A_c\rangle=G_\Gamma(a,\theta c).
$$

$A_x$ 只在第一色放 $x$ 源，不查事件。由 Cauchy–Schwarz，对任意负侧 $v_0,v_1$，

$$
 |L_M^+(x,v_0)-L_M^+(x,v_1)|
 \le \sqrt{G_\Gamma(x,\theta x)}
   \left[G_\Gamma(v_0,\theta v_0)+G_\Gamma(v_1,\theta v_1)
                       -2G_\Gamma(v_0,\theta v_1)\right]^{1/2}.      \tag{7}
$$

现取热力学极限。普通双真空每个固定站的分量在无限格几乎必有限。事实上对任一远格面先在关于该面的对称盒取极限，有限路事件用 (5) 上盖，再并合六面并令距离趋于无穷。这里用固定源电流的局部自由极限与耗尽序列无关，见 [Aizenman–Duminil-Copin，附录 A](https://arxiv.org/html/1912.07973v4#A1)。于是有限标点的 $U(M)$ 以概率趋一可在大固定盒内揭尽，涉及有限删点图的剩余二点由自由极限给出。若用带源分量的固定站访问，其避开任一有限 $M$ 的概率恰由 $E_{00}G_T(x,v_0)/G(x,v_0)$ 取极限。这些概率也足以定义下文一切有限窗的访问指示联合律。原折叠 $B$ 只需在固定 $M\cup\{x\}$ 上取局部弱极限。

令 $d\le x_1<2d$，$b=\theta x$，$|z|\le d/8$。取 (7) 的 $v_0=b$、$v_1=b-z$。沿轴 $q$ 递减且凸，后者由反射正性对相邻两自旋之差取反射平方得出。MMS 把方括号内各个两点夹在 $q(2x_1+6|z|)$ 与 $q(2x_1-6|z|)$ 之间，由 (1) 及凸性其差至多 $Cq(d)|z|/d$。由 (5) 和 (7)，若所有标点距 $x$ 至多 $d/2$，则

$$
 |L_M(x,b)-L_M(x,b-z)|
 \le C q(d)\left[\sqrt{|z|/d}+q(d)|M|\right].                     \tag{8}
$$

特别地，这个界对固定镜像端成立，无须把 $b$ 当作独立、可平移的外窗。式 (7) 使用的条件只是正侧分量事件；未经限制的全格避标事件不能直接放进正侧向量。

## 3. 同一磁根的等间隔壳

取光滑 $0\le\phi\le1$，支撑在 $1\le|u|\le2$，在一枚固定小立方上有正下盖。取固定 $0\le\psi\le1$，在 $3/4\le |u|\le 9/4$ 等于一，支撑在 $1/2\le |u|\le3$。以下 $d$ 为大二幂，允许 $d/2\le x_1\le3d$；(8) 相应将位移和标点离 $x$ 的上限缩到 $d/16$ 和 $d/4$。置

$$
 D=2^L,\qquad r_i=dD^{-i},\qquad N=\max\{i:r_i\ge r_0\},
 \qquad W_i(z)=\phi((z-x)/r_i)/\chi_{r_i},
$$

其中 $r_0$ 为足够大的固定二幂，$L$ 为稍后选的固定大整数。对格点集 $S$ 写 $X_i(S,x)=\sum_{z\in S}W_i(z)$，用 $\psi$ 代替 $\phi$ 得 $\widetilde X_i(S,x)$。我们证明，存在与 $d,x,k$ 无关的 $\delta>0,\ 0<\rho<1$，对 $1\le k\le N$ 有

$$
 \Pr\left(\sum_{i=1}^k X_i(B,x)<\delta k\ \middle|\ x\in B\right)
                              \le C\rho^k .                         \tag{9}
$$

### 只在内半段加钟

令 $m=\lceil k/2\rceil$，只用 $i=m,\ldots,k$。每个站按速率 $W_i$ 开独立的单位时间 Poisson 钟，全部与电流独立。$M_i$ 记从 $m$ 到 $i$ 响过的点，$T_i$ 记在**同一普通双真空**里删去 $U(M_i)$ 后的余图，$i=m-1$ 时为空标、全图。以 $g=G(x,b)\asymp q(d)$ 记实际镜腿，固定 $xb+0$ 磁根 $K$ 的律，置

$$
 F_i=\exp\left[-\sum_{j=m}^i X_j(K,x)\right],\qquad
 p_i=E^{xb,0}F_i,\qquad L_i(y)=E_{00,M}G_{T_i}(y,b).
$$

由整分量分解，$L_i(x)=g p_i$。若 $a\le i$，$a\ge m$，则

$$
 q(d) E|M_a|\ \le\ C q(d)\sum_{j=m}^a \frac{r_j^3}{\chi_{r_j}}
                    \ \le\ C D^{-m}.                               \tag{10}
$$

第二步用 (1)。这是后半段起步的用途，特别是末个 $i=k$ 时费用仍指数小。

需要的两个磁根访问式如下。任一余图 $T$，一访的未归一质量为 $G_T(x,z)G_T(z,b)$，两访的未归一质量至多

$$
           G_T(x,z)G_T(z,w)G_T(w,b)
             +G_T(x,w)G_T(w,z)G_T(z,b).                            \tag{11}
$$

两访包括重复站，见 [Aizenman–Duminil-Copin，命题 A.3](https://arxiv.org/html/1912.07973v4#A1.SS2)。对 $K$ 用 $F_i$ 加权并乘 $g$，访问式恰在 $T_i$ 上取期望。给定标点，要求不与源分量相交，揭尽从标点可达的分量，其余域中源和真空的未归一质量就是 $G_{T_i}(x,b)$。所有访问式均可先在有限自由图应用，再按第 2 节取极限。

### 旧标点下的远磁腿

存在固定 $a\in(0,1)$，当 $D$ 足够大时，对 $i=m,\ldots,k$ 有

$$
 p_i\ge a p_{i-1},\qquad
 |L_i(x+z)-g p_i|\le \tfrac12 g p_i\quad (|z|\le4r_{i+1}).         \tag{12}
$$

后一式也对 $i=m-1$ 成立，由 (1)、MMS 及轴向凸性。对 $i$ 归纳。上一步的势上界与一访式给

$$
 g E^{xb,0}[F_{i-1} X_i(K,x)]\le
         \sum_w W_i(w)G(x,w)L_{i-1}(w)\le C g p_{i-1}.              \tag{13}
$$

末项只用了 $\sum W_i(w)G(x,w)\asymp1$，下盖用 $\phi$ 的小立方与 (1)。常数与 $D$ 无关。用 $F_{i-1}/p_{i-1}$ 作概率密度，Jensen 给 (12) 首式，$a=e^{-C}$ 可先于 $D$ 固定。

考察 $L_i(x+z)$，平移回 $x$，标点集变为 $M_i-z$，末端变为 $b-z$。按 (8)、(10) 把末端换回 $b$，误差至多 $C g(\sqrt{|z|/d}+D^{-m})$。现在只需比较同一 $xb+0$ 磁根上各个 $W_j(w+z)$ 与 $W_j(w)$ 的指数。逐项望远镜相减，在改变 $j$ 时保留先前 $m,\ldots,j-1$ 的未平移钟，其余较内指数均以一上盖。第 $j$ 笔误差除以 $g$ 至多

$$
 E^{xb,0}\left[F_{j-1}\sum_{w\in K}|W_j(w+z)-W_j(w)|\right]
                 \le C p_{j-1}|z|/r_j .
$$

这里用一访与归纳步的势上界，差分支撑于 $|w-x|\le3r_j$，逐点至多 $C|z|/(r_j\chi_{r_j})$。故总误差除以 $g p_i$ 至多

$$
 C a^{-(i-m+1)}\bigl[D^{-(i+1)/2}+D^{-m}\bigr]
                +C\sum_{j=m}^i(aD)^{-(i-j+1)} .
$$

因 $i\le k\le2m$，充分大固定 $D$ 使上式一致小于 $1/2$。这就完成 (12) 的归纳。末步若不再使用 $r_{k+1}$，可省去它的势界。

### 旧标点下的短磁腿

在 $r_i\le|y-x|\le2r_i$，有

$$
 E[G_{T_{i-1}}(x,y)G_{T_{i-1}}(y,b)]
           \ge \tfrac12 G(x,y)L_{i-1}(y).                          \tag{14}
$$

证明时按从外到内的次序运行钟。写当前余图为 $T$，$U=G_T(x,y)$、$V=G_T(y,b)$。一次删簇使 $U,V$ 分别下降 $A_1,A_2\ge0$，乘积 $(G(x,y)-U)V$ 的增量至多 $V A_1$。在站 $w$ 揭一簇，给定以往的全部揭露后，剩余部分仍是该余图的普通双真空，故

$$
                  E[A_1\mid T,w]=G_T(x,w)G_T(w,y).
$$

这是在一个确定格点开钟的一访式，若 $w$ 已删则右边为零。第 $j<i$ 批钟导致的期望乘积亏损至多 $L_{j-1}(y)\sum_w W_j(w)G(x,w)G(w,y)$，因 $V$ 在该批内不增。对 $W_j(w)>0$，有 $G(w,y)/G(x,y)\le C r_i/r_j$，由 (1) 得出。用 (12) 将亏损和除以 $G(x,y)L_{i-1}(y)$，所得至多 $C\sum_{j=m}^{i-1}(aD)^{-(i-j)}$，增大固定 $D$ 即得 (14)。

### 单壳收缩与折叠回传

在 $F_{i-1}/p_{i-1}$ 加权的真磁根上，(12)、(14) 和一访给 $E_i X_i\ge c>0$。两访式 (11) 给

$$
 E_i X_i^2
 \le\frac{2}{g p_{i-1}}\sum_{z,w}W_i(z)W_i(w)G(x,z)G(z,w)L_{i-1}(w)
 \le C ,
$$

因为 $\sup_z\sum_w W_i(w)G(z,w)\le C$。Paley–Zygmund 给 $E_i e^{-X_i}\le \rho_0<1$，故 $p_k\le\rho_0^{k-m+1}$。在 (6) 对 $M_k$ 的标点随机性取平均，撤掉缺少的前半段钟只使指数增大，从而

$$
 E\left[\exp\left(-\sum_{i=1}^k X_i(B,x)\right)\ \middle|\ x\in B\right]
       \le p_k+C D^{-m}
       \le \rho_0^{k-m+1}+C D^{-m}.
$$

固定足够小的 $\delta>0$，以指数作 Markov 即得 (9)。此时全程只用了 (1) 的固定倍数比较及跨尺度一侧比率。

## 4. 把平衡荷交给较早诸壳仍有少访记录的站

令 $e=e_{F_R}$，在一块固定的二幂深度 $d\le x_1<2d$ 上求其总和。$F_R$ 所需的这类 $d$ 只有依 $c,C$ 的固定数目，均有 $d\asymp R$。所有 $x$ 共用上述 $r_i$。先把 $D$ 再选大到 $3r_i\le r_j/4$ 对 $j<i$ 成立。若 $|w-x|\le3r_i$，则

$$
 X_j(B,w)\le\widetilde X_j(B,x)\qquad(j<i).
$$

这是单纯的支撑包含，$\widetilde X_j$ 用较宽的 $\psi$。对每个 $w$ 亦有确定性上界

$$
 \sum_x e(x)\frac{\psi((w-x)/r_i)}{\chi_{r_i}}
       \le\frac{C}{\chi_{r_i}q(r_i)}(C_*e)(w)
       \le \frac{C'}{J_{r_i}}.                                    \tag{15}
$$

只有付荷站 $x$ 须在 $F_R$ 内。收荷站 $w\in B$ 可在 $F_R$ 外，所有可能的 $w$ 仍在 $d/2\le w_1\le3d$，个数为 $O_{c,C}(R^3)$。由镜像换源，每个 $w$ 属于 $B$ 的概率至多 $Cq(d)$。

固定正整数 $n<N$，分三类估计。

* 若 $\sum_{j=1}^n\widetilde X_j(B,x)\ge\delta n$，用该和除以 $\delta n$ 乘 $e(x)$。交换正和，将 (15) 的各尺度合并估计。令 $J_{\min}=\min_{j\le n}J_{r_j}$。对每个 $w$，$\psi((w-x)/r_j)$ 的支撑关于 $j$ 两两不交，故

    $$
           \sum_{j=1}^n\sum_x e(x)\frac{\psi((w-x)/r_j)}{\chi_{r_j}}
              \le \frac{C}{J_{\min}}(C_*e)(w)\le C/J_{\min}.
    $$

    于是这一类期望至多 $C R^3 q(d)/(n J_{\min})$。
* 其余点若首次在某个 $i>n$ 有 $\widetilde X_i(B,x)\ge\delta$，用该量除以 $\delta$ 乘 $e(x)$。每个收荷站 $w\in B$ 都满足 $\sum_{j<i}X_j(B,w)<\delta(i-1)$。故 (15) 以及对 **$w$** 用 (9)，给这一类在第 $i$ 级的期望上盖 $C R^3 q(d)\rho^{i-1}/J_{r_i}$。
* 对所有未达标的点，$\sum_{j=1}^N X_j(B,x)<\delta N$。用 $e(x)\le1/C_*(0,0)$ 与 (9)，其总期望至多 $C R^3 q(d)\rho^N$。

乘回 $q(R)$，由 (1)、(2) 及 $d\asymp R$，有 $J_R/J_{r_i}\le C_{c,C}D^{i\epsilon_R}$，包括 $r_i>R$ 时的固定倍数比较。合计并对所有深度块求和，

$$
 q(R)E\operatorname{cap}_*(F_R)
 \le C_{c,C}\left[
 \frac{D^{n\epsilon_R}}{n}
   +\sum_{i>n} D^{i\epsilon_R}\rho^{i-1}
   +J_R\,\max_{d\asymp R}\rho^{N(d)}\right].                        \tag{16}
$$

末项趋零是因为 $N(d)=\log R/\log D+O_{c,C}(1)$，而 $J_R=R^{o(1)}$。第二项在充分大 $R$ 时有统一可和的几何上盖。先令 $R\to\infty$，再令 $n\to\infty$，即证 (3)。这里没有对 $e$ 依赖整张折叠图作任何独立性假设。
