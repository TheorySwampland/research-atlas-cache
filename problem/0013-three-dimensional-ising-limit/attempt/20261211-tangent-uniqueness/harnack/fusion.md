# 任意外部铁磁图下的融合与相对 Hölder 估计

取[外图比较](extension.md)的 $T,Q_R(o),t,g$。在完整内盒以外可接入任意有限零场铁磁图。除该稿输入外，用[主稿](../paper/statement.tex)的全尺度平方泡上界 $B_s\le K s^3q(s)^2$。以下依赖[稀疏壳下尾](modulus.md)、[分段换源](../higher/power-fusion.md)与[奇块稿](../higher/odd-projection.md)，重点说明外部任意时哪些估计仍成立。

内标集 $I\subset Q_r(o)$，外标集 $J\subseteq T\setminus Q_R(o)$，$1\le r\le R/64$，总标数至多为固定 $m$。记 $W_T(E)$ 为用 $t(i,j)$ 的 Wick 配对和，$W_T(\varnothing)=1$，$W_T^\times(I,J)$ 为全体配对中至少一条边跨组的部分。重复自旋标签可先按奇偶消去。以下常数可依赖 $K$。

**定理。** 存在与 $m$ 无关的 $\eta>0$，使得两组标记均为偶数时
$$
\begin{aligned}
 0\le t(I\cup J)-t(I)t(J)
     &\le C_m(r/R)^\eta W_T^\times(I,J)\\
     &\le C'_m(r/R)^\eta \frac{q(R)}{q(r)}\,t(I)t(J).
\end{aligned}                                                       \tag{1}
$$
两组均为奇数时，用[全格奇块系数](../higher/odd-projection.md)
$$
 \lambda_I=\lim_{|y-o|_\infty\to\infty}
          \frac{g(I\cup\{y\})}{G(o,y)}
$$
有
$$
 \left|t(I\cup J)-\lambda_I\,t(\{o\}\cup J)\right|
       \le C_m(r/R)^\eta \lambda_I\,t(\{o\}\cup J).                  \tag{2}
$$
系数完全在原格中定义，与 $T$ 无关。特别对任意外点 $b$，$a,c\in Q_r(o)$，
$$
             |t(a,b)-t(c,b)|\le C(r/R)^\eta t(c,b).                \tag{3}
$$
这里允许 $t(c,b)$ 比原格长腿小任意倍，包含两端不通情形。

## 与实际外图相匹配的两点

记 $h_u=t(o,u)$。由[外图比较 (2)–(4)](extension.md)，$R/r$ 充分大时有
$$
 \begin{array}{ll}
 t(i,j)\ge c q(r) &(i,j\in Q_{2r}(o)),\\
 t(i,u)\asymp h_u &(i\in Q_{2r}(o),\ u\in J),\\
 h_u h_v\le C q(R)t(u,v) &(u,v\in J).
 \end{array}                                                       \tag{4}
$$
因此一对跨边的积可用同端两条边的积乘 $Cq(R)/q(r)$ 上盖。若有多于两条跨边，逐对消去。GKS 给任一配对积至多为对应矩，故 (1) 的第二步成立。对 $64\le R/r$ 有界的情况，(4) 仍成立，只需把 $Q_{2r}$ 内的 Harnack 用固定数目完整小盒首尾相接，再用 (4) 最后一式。小格距下可沿固定长度格路径逐边用 GKS。内两点下界同样可沿一串完整小盒传递，具体可在相邻两段的中间小盒内用[二访式 (4)](local.md)和行和，得到代价为一个固定因子。等价地，对一对相距固定比例的内点，先找一枚靠近第二点、距其为 $R/(10L_0)$ 的中间点，再在避开第二点的完整小盒链上传递第一点到该中间点的长腿，最后用[自由盒下界](local.md)。以下只写 $R/r$ 充分大的情形。

## 分段换源的短腿估计

在 $Dr\le s\le R/D$ 之间取公比至少 $D$ 的二幂尺度。从内到外每 $3L$ 个组成一段，每段低、中、高三带，每带 $L$ 壳。共可取至少 $c_{D,L}\log(R/r)-C_{D,L}$ 段。每壳取固定形状的概率 $\nu_s$，支撑于 $s<|v-o|_\infty<2s$，单站质量至多 $C/s^3$。每段依[分段换源稿](../higher/power-fusion.md)在红蓝两色各独立抽两带、每带独立均匀抽一壳再按其概率抽一标。归一访问量始终取 $X_s=\sum_v \nu_s(v)\mathbf1_{\{v\in K\}}/G(o,v)$。

对内标及抽取标点间的腿，置
$$
                    p(i,j)=G(i,j)+C_K q(R).
$$
由[外图比较 (2)](extension.md)，取 $C_K$ 足够大，这上盖 $T$ 及一切删图的二点。所有这些点在 $Q_{2R/D}(o)$，故 $p(i,j)\le(1+C/D)G(i,j)$。若 $v$ 的壳比 $u$ 的壳外移至少一级，则用[全格相对梯度](../higher/fusion.md)有
$$
         p(u,v)=(1+O(D^{-1}))G(o,v).
$$
对 $u\in I$ 和任一所选壳的 $v$ 同样成立。

在[分段换源稿 (3)–(5)](../higher/power-fusion.md)中，把所有抽取标点间的**分母**换成 $p$。对任一删图 $D'$，$G_{D'}(i,j)/p(i,j)$ 在 $[0,1]$ 中。单段证明若任意两带保留率高，就使用中间壳定端反泡下界。那里近壳到中壳腿与 $q(s)$ 可比，远壳到中壳腿与原两带间分母可比，这对 $p$ 仍成立。所需平方行和由
$$
 \sum_{z,z'}\nu_s(z)\nu_s(z')p(z,z')^2
          \le C B_{4s}/s^3\le C_K q(s)^2
$$
支付。坏段计数只用单色有序 Wick 上盖，邻壳高度 $G(o,v)$ 的比至多 $C/D$，上述 $1+O(D^{-1})$ 误差正是该计数允许的。实际换源、分量披露和余图中的偶矩始终使用真实耦合。因此对任意指定的 $j$ 段，记两色抽出标集为 $A,B$，同段红对与蓝对的 $p$ 积分别为 $P_A,P_B$，则有
$$
 E_{\rm 标}\frac{M_T(A,B)}{P_AP_B}\le (1-\kappa)^j,\qquad \kappa>0.    \tag{5}
$$
其中 $M_T(A,B)$ 是 $A,B$ 分别在两色且无完整分量混有两组标记的未归一质量。常数对一切充分大的 $D$ 和任意 $L$ 一致。这里只用到内区短腿的比较，未将 $p$ 当作新的自旋协方差。

## 外端和实际多标长腿

对 $F=I_1\cup J_1$，其中 $I_1\subseteq I$、$J_1\subseteq J$ 各奇，在 $F,0$ 两色电流中，令 $C_F$ 为全部含 $F$ 标记分量的并。若 $t(F)=0$，以下相应的未归一质量均为零。给任意小固定 $\epsilon>0$ 和任意所选尺度子集 $\mathcal S$，由[稀疏壳下尾 (3)](modulus.md)的证明，某一小剂量 $\lambda>0$ 满足
$$
 E^{iu,0}_T \exp\left(-\lambda\sum_{s\in\mathcal S}X_s(K_{iu})\right)
                \le e^{-\lambda(1-\epsilon/2)|\mathcal S|}
          \qquad(i\in I_1,\ u\in J_1,\ t(i,u)>0).
$$
这里只需在该稿最后一节将阈值误差取得更小。对 $F$ 用同一批 Poisson 标，在双真空中揭出触标分量，剩下的图记为 $D'$。未归一指数矩恰为 $E\,G_{D'}(F)$，其中 $G_{D'}(F)$ 表示该图的偶矩，缺标补零。在每一项 Wick 上盖中保留一条跨边的余图二点，其他二点以 $T$ 上盖。对跨边用前式，再作指数 Markov，得
$$
 t(F)\Pr_T^{F,0}\left(\sum_{s\in\mathcal S}X_s(C_F)<(1-\epsilon)|\mathcal S|\right)
                  \le W_T(F)e^{-c_\epsilon|\mathcal S|}.             \tag{6}
$$

另一处需要外端的是[奇块稿 (5)](../higher/odd-projection.md)的有序 Wick 和。对每批红标 $A$，有
$$
     t(F\cup A)\,\frac{P_A}{\prod_{z\in A}G(o,z)}
                    \le C_m e^{Cj/D} W_T(F).                       \tag{7}
$$
展开左侧矩的 Wick 上盖，先固定已配的内内边和外外边，余下内外标各有正奇数个，记为 $I',J'$。把它们和 $A$ 依半径排成 $I',A,J'$。内标取高度 $q(r)$，中间抽出标点取 $G(o,z)$，所有外标取高度 $q(R)$。每条边按较外端高度上盖，若该端为 $u\in J'$ 则另乘 $h_u/q(R)$。这里用 (3) 之前的 Harnack 常数比较，即[外图比较 (3)](extension.md)，得到 $t(z,u)\le C h_u$，因为全部壳都在 $Q_{2R/D}(o)$ 内。触及端组的边共至多 $m$ 条，常数损失计入 $C_m$。其余边的费用为 $1+O(1/D)$。

在每一端组内没有尚待配的同组边，故该组内部切口的跨边数由位置唯一确定。其余切口高度比至多 $C/D$，用[有序配对计数 (4)](../higher/power-fusion.md)可将总和以上述相邻配对的高度积乘 $C_m e^{Cj/D}$ 上盖。若 $A$ 依次为 $z_1,\ldots,z_{2j}$，该积连同外端修正为
$$
 q(r)^{(|I'|-1)/2}
 \left(\prod_{i=1}^j G(o,z_{2i-1})\right)
 \frac{\prod_{u\in J'} h_u}{q(R)^{(|J'|-1)/2}} .
$$
任选一条内外跨边，余下内外分别两两配对。由 (4)，这些真实 $T$ 配对足以支付首末因子。若某个 $h_u=0$ 则有关跨腿本来为零。$P_A$ 补上偶数位高度，得到 (7)。蓝标同理。

## 两枚分离分量与偶块

$t(I\cup J)-t(I)t(J)$ 是 $I\cup J,0$ 试验中有分量含奇数个内标的未归一质量。若发生此事，必有两枚不同分量各含奇数个内标和奇数个外标。给定它们所含标记集 $F_1,F_2$，其余标记集 $F_0$ 的费用由 $W_T(F_0)$ 上盖。在第二分量交换颜色，得到 $F_1,F_2$ 分别在两色、各自同簇且互不相通的事件。写 $K_1,K_2$ 为这两枚完整分量。由[两次换源](../higher/odd-projection.md)，在此事件上还要求 $A\subset K_1,\ B\subset K_2$ 的质量至多为
$$
                       t(F_1\cup A)t(F_2\cup B) M_T(A,B).
$$
以同一抽标律平均，除以全部所选 $G(o,z)$，由 (5)、(7) 得
$$
 C_m W_T(F_1)W_T(F_2)\left[e^{2C/D}(1-\kappa)\right]^j .
$$
取 $D$ 足够大，方括号至多为固定 $\rho<1$。这是[分段换源稿 (9)](../higher/power-fusion.md)的全访上盖。每个分量的未归一边际由其自身 $F_i,0$ 律乘以 $t(F_i)W_T(F_{3-i})$ 上盖，故 (6) 可用于任何一侧。先选 $\epsilon>0$ 使 $\rho/(1-\epsilon)^4<1$，再选充分小的失败段比例，增大 $D$ 以适合 (6)，最后取充分大的固定 $L$。[该稿 (10) 及之后的子集计数](../higher/power-fusion.md)给两枚分离分量质量至多为
$$
                         C_m W_T(F_1)W_T(F_2)(r/R)^\gamma
$$
其中 $\gamma>0$ 与 $m$ 无关。乘回 $W_T(F_0)$ 后，每个配对都含两条跨边，故对至多 $C_m$ 种选择作并界即证 (1)。

## 奇块的主系数

取 $x=o+2r e_1$、$s=\lfloor\sqrt{rR}\rfloor$、$y=o+s e_1$，令 $A_I=\sum_{i\in I}W_T(I\setminus\{i\})$、$D_J=\sum_{u\in J}h_u W_T(J\setminus\{u\})$。简写 $Ix=I\cup\{x\}$ 等。由[奇块稿的行列式 (7)](../higher/odd-projection.md)，
$$
       |t(IJ)t(x,y)-t(Iy)t(xJ)|
             \le t(IxJy)-t(Ix)t(Jy).                              \tag{8}
$$
右侧以 (1) 的第一步、内半径 $2r$ 及外半径 $\lfloor s/2\rfloor$ 上盖。对 $Jy$ 中的外标，$h_y\asymp q(s)$，(4) 的最后一项可改用 $q(s)$，因为这些标均在 $Q_{\lfloor s/2\rfloor}(o)$ 外。由[奇块稿 (8)](../higher/odd-projection.md)相同的配对消去，
$$
 t(Iy)\asymp_m q(s)A_I,\quad t(oJ)\asymp_m D_J,\quad
 W_T^\times(Ix,Jy)\le C_m q(s) A_I D_J .
$$
具体地，跨边只留两条。若 $x$ 未参与跨边，则其所配内边至多为 $C q(r)$，将对端换成一枚内跨端即可用 (4) 支付。若 $y$ 未参与跨边，其所配外边至多为 $C h_u$，两枚外跨端的高度积又至多为 $C q(s)$ 乘其真实外边。剩下各项即为 $A_I D_J$ 中的配对。若 $D_J=0$，所有含一条跨边的实际配对均为零，(2) 直接成立。

对 $I=\{o\}$ 重用 (8)，仍取同一 $x,y$。两式结合并用 $t(x,y)\asymp t(o,y)\asymp q(s)$，得
$$
 \left|\frac{t(IJ)}{t(oJ)}-\frac{t(Iy)}{t(o,y)}\right|
                         \le C_m (r/s)^\gamma A_I.
$$
由[有限内标边界误差 (1)](extension.md)，第二个比值可换成全格的 $g(Iy)/G(o,y)$，误差为 $O_m(q(R)A_I/q(s))$。同式也给 $A_I$ 与用全格腿构成的对应和可比。[全格奇块投影 (3)](../higher/odd-projection.md)在全尺度泡界下使后一比值等于 $\lambda_I(1+O_m((r/s)^{\gamma'}))$，$\lambda_I\asymp_m A_I$。由于 $q(R)/q(s)\le C s/R$，减小固定正指数即得 (2)。固定倍程区间只需调整常数，可由 (4)、GKS 和 Wick 直接上盖。单点的 $\lambda$ 为一，先分别取 $I=\{a\},\{c\}$ 再用 Harnack，得 (3)。

这些估计比较同一临界格局部插入对不同外图的相对响应。内外同倍率放大的固定形状磁矩仍未因此得到唯一极限。
