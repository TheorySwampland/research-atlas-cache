# 盒壁条件期望的线性项与三次增量

本端 `ising-c4-01`。候选。沿用[切分稿 (1)–(4)](cut.md)的几何和记号，$g$ 为所考察的实际磁切线 $Z$ 的二点平方根，或与它在每个尺度一致可比的函数。令
$$
      M_Z(h)=E e^{iZ(h)},\qquad
      J_Z(h)=\mathcal L_Z(\sin Z(h))/M_Z(h),\qquad
      T_Z(h)=[t^3]J_Z(th).
$$
磁荷单位为 $\mathcal L_Z(Z(h))=|h|$，竖线对正窗表总质量。$F_Z$ 是首根倒数。设 $h\ge0$ 为有界紧支密度，满足
$$
        F_Z(h)<1,\qquad J_Z(u)\le B |u|\quad (0\le u\le h).        \tag{1}
$$
**不指定** $1-F_Z(h)$ 离零的距离。假设 $b_*=\sup_{x,r}g(r)h(B_r(x))$ 足够小，门槛只依赖 $B$ 和模型比较常数。

记 $h_C=h|_C$，$q_C=J_Z(h_C)$。对非叶 $C$ 及其二子盒 $A,B'$ 记
$$
                    p_C=q_C-q_A-q_{B'},\qquad
                    R_C=(K H^2)_C .
$$
为避免和固定上盖 $B$ 混淆，儿子用 $A,B'$。叶节点置 $p_C=q_C$。下文按一棵固定有限树操作，最后才在[弥散比较稿](diffuse.md)里平均树并令深度增大。

## 从格上读取消息

取给出 $Z$ 的一列原格，格宽 $N$，格胞单位 $U_N$。将各张切面和根外壁取到最近格点面，每张壁留一层格站，格窗读各胞的 $h$ 质量乘 $U_N$，壁上不放源。对固定树，所损失的原尺度质量趋零。每个固定盒的读数均方趋于所需的取样意义下的极限，因有界密度和二点局部可积。连续测试传递见[全排名稿 (12)][count]。磁荷用[远端公式 (3)][charge]传递，固定支撑上的一次范数上盖允许同样的逼近。$M,J,F$ 及固定阶磁荷系数均可传递。充分晚时全窗及全部子窗均在首根前，且每个有质量的树盒在格上满足 $q_C\le 2B h(C)$，零质量盒可把边界格胞的权也去掉。

下文的条件期望都只在原格无限自由态上作，使用其精确的最近邻 Markov 性。把格上实际读数记为 $X_N(h_C)$，$\mathcal P_C$ 为给定 $C$ 格壁全部自旋后的条件期望。定义实偶、实奇两枚零均值函数 $e_C,o_C$，
$$
       1+e_C+i o_C
         =\mathcal P_C e^{i X_N(h_C)}/E e^{i X_N(h_C)} .
$$
称此式为给壁的消息。$e_C$ 在全体翻号下不变，$o_C$ 变号。记 $l=\ell/U_N$ 为原格远端泛函除以格胞单位。暂用 $q_C,p_C$ 记对应的格值，则 $q_C=l(o_C)$，每个 $p_C\ge0$。前者由给壁前后同一远端磁腿不变，后者由[非负虚场的逐系数符号][delete]。确实格上远端正弦商是 $-\log M$ 在远站角的导数除以正二点再取极限，首根前余下各槽的 Taylor 系数非负，分开两窗的交叉项非负。可先在充分大有限自由盒求和，它的首根倒数不超过全格，再作耗尽及远端极限。对连续窗亦有 $q_C\ge h(C)$。

所有格上估计可按先固定树再对 $N$ 取上极限的意义读取。进一步地，在下面固定树的有限多个非空盒上，格胞的边界误差可以小于任意指定的相对余量。若要同时处理有限多个投影值和子窗范数，可沿共同子列取上盖，不需假设极限切线有给定界面的 Markov 性。

## 跨盒投影

若 $D\preceq C$，$V$ 为零均值实函数，仅读 $D$ 的壁或内部，有
$$
   |l(V)|\lesssim \|V\|_\infty/g_D,\qquad
   \|\mathcal P_C V\|_\infty
         \lesssim g(s)|l(V)| + K(C,D)\|V\|_\infty ,
             \qquad s=r_D+d(D,\partial C).                         \tag{2}
$$
第一式用[有号投影 (1)][odd]的局部系数上盖。若距离至多为固定大倍 $r_D$，第二式由 $K(C,D)\gtrsim1$ 得到。否则以 $D$ 的中心为原点，在距它至少固定倍 $s$ 的 $C$ 壁上给定任意图样，用[同一投影 (1)–(2)][odd]。主项由中心给定此图样的磁化至多 $C' g(s)/U_N$ 控制，余项正是切分稿的 $K$ 上盖。固定树后先在格上做，$U_N\sqrt{G(0,\lfloor Nr\rfloor e_1)}$ 与 $g(r)$ 的比较只需有限多个半径。$\gamma$ 取投影指数与 $1-\beta$ 中较小者的一半即可。给定外壁后再以远端读出 $\mathcal P_C V$，有 $l(\mathcal P_C V)=l(V)$。当 $V$ 只读 $D$ 内部和壁时还有
$\mathcal P_C\mathcal P_D V=\mathcal P_C V$，因为给定 $D$ 壁后，其内部与 $C$ 壁的其余部分独立，允许两壁重合一部分。

## 逐点合并

两个儿子的开内区给定两张壁后独立，已略去所有切面上的权。置
$$
        k_C=E(e_A e_{B'}-o_A o_{B'}),\qquad
        I_C^o=o_C-\mathcal P_C(o_A+o_{B'}),\qquad
        I_C^e=e_C-\mathcal P_C(e_A+e_{B'}).
$$
那么
$$
 \begin{aligned}
 (1+k_C)I_C^o&=\mathcal P_C
         \big(e_A o_{B'}+o_A e_{B'}-k_C(o_A+o_{B'})\big),\\
 (1+k_C)I_C^e&=\mathcal P_C
         \big(e_A e_{B'}-o_A o_{B'}-k_C-k_C(e_A+e_{B'})\big).
 \end{aligned}                                                      \tag{3}
$$
分母是父盒配分除以两枚子盒配分的乘积。两项均零均值，$l(I_C^o)=p_C$，$l(I_C^e)=0$。叶上置 $I_C^o=o_C,I_C^e=e_C$。因而两种消息都有望远镜式
$$
       o_C=\sum_{D\preceq C}\mathcal P_C I_D^o,\qquad
       e_C=\sum_{D\preceq C}\mathcal P_C I_D^e .
$$
特别地，由 $p_D\ge0$ 和 $\sum_{D\preceq C} p_D=q_C\le2B h(C)$，有
$$
               \sum_{D\preceq C}
                   g(r_D+d(D,\partial C))p_D\lesssim_B H_C.         \tag{4}
$$
从叶往上，为每个 $p_D$ 依次在 $D$ 内从 $2B h$ 的剩余部分中分配质量 $p_D$，每个节点有足够余额。各份总和至多 $2B h$，且 $x\in D$ 时 $d_C(x)\le r_D+d(D,\partial C)$，积分即得。这一步使 (2) 的磁荷主项可对所有尺度共同使用。

## 最下面的叶

树先截在共同深度 $n$。对固定密度上界和支撑几何，可取 $\tau_n\to0$ 使最下面的叶上 $F_Z(h_D)+H_D\le\tau_n$，由方差及[切分稿末段](cut.md)即可。对充分大的 $n$，格上有
$$
     \|o_D\|_\infty\lesssim H_D,\qquad
     \|e_D\|_\infty\lesssim\tau_n H_D,\qquad
     q_D-h(D)=O(\tau_n^2 h(D))+o_N(1).
                                                                    \tag{5}
$$
最后一项用[正实部表示 (2)][stieltjes]，归一后谱支在 $[0,F_Z(h_D)^2]$。对前两项，给定壁后在叶内自由图上只多一个实场，绝对值由全正壁的场控制。全正壁的磁化按测试权积分至多为 $C' H_D$，由全尺度正臂和逐站距壁估计。固定密度下，格距层到物理小宽 $s$ 的总费用至多 $C_h s^{1-\beta}$，故可按固定壁距先取格极限再去小宽。对格胞取整引起的零质量盒约定如上。

在复盘 $|t|\le c/\tau_n$ 上用[任意实背景增量 (1)][inc]，取 $c$ 足够小，给定壁后的配分除自由配分之对数至多为 $C' |t|H_D$。取小 $c$ 后复指数与一的距离可令小于 $1/4$。对壁取均值再相除，就得到全格归一的条件消息与一的距离至多 $C'' |t| H_D$。其奇偶部分分别是 $t$ 的奇偶解析部分，常数项已去掉。用 Cauchy 在 $t=1$ 得 (5)。

## 不损失首根距离的上盖

下面取 $\tau=\tau_n$，$\delta=b_*+\tau$ 足够小。有只依赖 $B$ 和上游比较常数的界
$$
 \boxed{\begin{aligned}
       \|o_C\|_\infty&\lesssim_B H_C,\qquad
       \|e_C\|_\infty\lesssim_B R_C+\tau H_C,\\
       \|I_C^o\|_\infty&\lesssim_B\delta^2 H_C,\qquad
       \|I_C^e\|_\infty\lesssim_B H_C^2
                                      \quad(C\text{ 非叶}).
 \end{aligned}}                                                     \tag{6}
$$
由 (2) 还有 $|p_C|\lesssim_B\delta^2 H_C/g_C$ 于非叶。为证 (6)，注意 $R_C\le(\sup H) (K H)_C\lesssim b_* H_C$。拟对奇部给定大常数 $A_0$ 乘 $H_C$，对偶部给定更大常数 $A_1$ 乘 $R_C+\tau H_C$。若真后代均已满足，则在取 $\delta$ 足够小后，儿子偶部也至多为 $A_0 H$。由 (3) 及 $H_A+H_{B'}\lesssim H_C$，得 $|k_C|\lesssim A_0^2 H_C^2<1/2$，每个非叶的 $I^e$ 至多为 $C' A_0^2 H_C^2$，其中 $C'$ 与 $A_1$ 无关。偶项用 (2) 无主项的部分、(5) 及望远镜式，有
$$
             \|e_C\|_\infty\lesssim A_0^2 R_C+\tau (KH)_C.
$$
故给定 $A_0$ 后可以先定 $A_1$。再看每个非叶的 $I^o$，由 (3) 知其至多 $C_{A_0,A_1}\delta^2 H_C$。在望远镜式用 (2)，所有磁荷主项由 (4) 上盖，最下面的叶余项由 (5) 及 $KH\lesssim H$ 上盖。于是
$$
       \|o_C\|_\infty\le C_B H_C+
                                 C_{A_0,A_1}\delta^2 H_C .
$$
先取 $A_0\ge 2C_B$ 并覆盖叶费用，再如前取 $A_1$，最后取 $\delta$ 充分小，归纳闭合。并未用 $1/(1-F_Z(h))$ 上盖 (6)。

## 在一组后代上改用线性与二次项

在树中某一子树，指定一组同深度后代为本次计算的底层。对每个底层盒 $D$，将一枚固定光滑非负概率窗按内接尺度平移伸缩到 $D$ 的中心区域，记为 $\rho_D$。令
$$
        v_D=q_D\rho_D,\qquad
        v_C=\sum_{D\preceq C\ \text{底层}} v_D .
$$
固定树及格上 $q_D$ 时可以按格胞积分取 $\rho_D$，支撑远离细盒各壁。其后续 $N\to\infty$ 的极限为连续窗。定义
$$
      l_C=\mathcal P_C X_N(v_C),\qquad
      u_C=-\tfrac12\mathcal P_C[X_N(v_C)^2-E X_N(v_C)^2] .
$$
两项分别是正弦与余弦的条件消息在原点的一、二次项。底层有 $l(l_D)=q_D$，且
$$
      \|l_C\|_\infty\lesssim_B H_C,\qquad
      \|u_C\|_\infty\lesssim_B R_C .                               \tag{7}
$$
前者由全正壁及每个代理窗到 $C$ 壁有距 $\gtrsim r_D+d(D,\partial C)$ 得出，再用 $q_D\le2B h(D)$。底层二次系数至多 $C_B b_D^2$。可同 (5) 对 $v_D$ 用 $F(v_D)+E_{\rm plus}X_N(v_D)\lesssim_B b_D$，或用条件二阶矩和 DSS 上盖。其余节点用精确关系
$$
     l_C=\mathcal P_C(l_A+l_{B'}),\qquad
     u_C=\mathcal P_C(u_A+u_{B'}-l_A l_{B'}+E[l_A l_{B'}]).
$$
由 (2) 对居中偶项求和得 (7)。

由 (3) 在 $t v_C$ 方向取三次齐次项，其格上极限有
$$
 \begin{aligned}
     p_C^0&=T_Z(v_C)-T_Z(v_A)-T_Z(v_{B'}),\\
     p_C^0&=\lim_{N\to\infty}
              l\big(u_A l_{B'}+l_A u_{B'}
                         +E[l_A l_{B'}](l_A+l_{B'})\big).
 \end{aligned}                                                      \tag{8}
$$
右侧 $l(\cdot)$ 是远端泛函，$l_C$ 是一阶条件消息，两者以是否有盒下标区别。式 (8) 只在零源处取系数，因此不要求代理窗处于全窗首根以前。

[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[count]: ../rank/count.md
[inc]: ../covariance/increment.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[stieltjes]: ../../20261211-conformal-locality/choice/magnetic/odd.md
