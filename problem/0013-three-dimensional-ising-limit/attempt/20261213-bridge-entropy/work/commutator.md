# 零双迹下的交换子谱与迹操作的不可消除误差

## 1　结果

固定一枚实际磁切线 $X$，假设 $\Theta\ne0,\ G_X\equiv0$。同[迹交换子的相对熵](subfactor.md)，在偶 Hilbert 空间记 $N_R\subset M_R$ 为半径 $R$ 菱形内的迹子网和满偶网。取任意固定 $0<r<R$，两菱形同心。对局域代数 $P$ 取闭实子空间
$$
      K(P)=\overline{\{A\Omega:A=A^*\in P\}}
$$
和实正交投影 $E(P)$。内积对第二元线性，作实空间时取实部。本稿沿用上稿第 1 节的光壳候选前提、[单应力的边界型](../../20261213-single-source-dynamics/work/wave.md)的局域性与能量前提，不用远端互信息或任何指数假设。

**真空交换子。** 从 $K(M_r)$ 到 $iK(N_R')$ 的实正交投影限制记作 $D$。对自伴 $A\in M_r,B\in N_R'$，它所代表的配对正是
$$
       \operatorname{Re}\langle iB\Omega,D A\Omega\rangle
        =\operatorname{Im}\langle B\Omega,A\Omega\rangle
        =\omega([B,A])/(2i).
$$
令 $a_j(D)$ 为 $D$ 与秩严格小于 $j$ 的有界实线性算子之间的距离下确界。则
$$
    \boxed{\quad
          a_j(D)\ge c_{r,R}j^{-1/8},\qquad j\ge1 .
           \quad}                                                   \tag{1}
$$
尤其不属 Schatten $8$ 类，连任意固定大的内外间隙也不行。这是无量纲真空二次范数归一的结论，未限制外部探针的算子范数。它既允许 $D$ 非紧，也没有给出 Jones 指数。

**操作形式。** 每个充分大的频率 $n$ 有 $d_n\asymp n^2$ 枚紧支在内菱形的实应力窗 $T_j$。对每组实系数 $z$，写 $T_z=\sum z_jT_j$，有
$$
              \|T_z\Omega\|\le C n^{1/4}\|z\|_2 .
$$
用外菱形的任意迹操作制备态，允许保留辅助系统。具体即取
$$
       V\psi=(A_i\psi)_i,\quad A_i\in N_R,\qquad
                         \sum_i A_i^*A_i=1 ,
$$
有限或可数列，和在强拓扑中取。若 $V\Omega$ 在 $\operatorname{Dom}(1+H\otimes1)^q$，$q$ 取足够大的固定数以使用应力能量界，则对任意自伴有界矩阵估计器 $B\in N_R\ \overline\otimes\ \mathcal B(\ell^2)$，
$$
 \boxed{\quad
       \|[(T_z\otimes1)-B]V\Omega\|\ge c_{r,R}\|z\|_2 .
         \quad}                                                     \tag{2}
$$
常数不依赖制备能量、分支数或估计器范数。特别任意分别选择的 $B_j$ 所得误差向量的实 Gram 阵都有同一个正下界。取 $B$ 为标量可知，单靠这些操作不能把任一上述方向的方差压到零。还可允许 $B$ 为从属于同一矩阵代数、定义域含 $V\Omega$ 的自伴算子，按谱截断即可。没有假设不对易的观测能同时作经典测量。

## 2　操作不改变单应力的光壳系数

用 02 [有界迹子网 (1)](../../20261211-ising-c4-02-entropy/beam/algebra.md)及[全物理动量 (1)](../../20261211-ising-c4-02-entropy/beam/shear.md)。记 $F$ 为正光壳首项，取普通动量 $p\in\mathbb R^2$，测度 $d\lambda(p)=d^2p/|p|$。对半径 $L$ 菱形内的两腿图元 $C$，
$$
            \|F_C\|_2\le C_0\sqrt L
                           \max(\|C\Omega\|,\|C^*\Omega\|).
$$
迹代数上 $F$ 为零，对有限迹酉词的线性组合 $A$ 及一枚实应力窗 $T$ 有
$$
                   F_{A^*TA}=\omega(A^*A)F_T.
$$
两腿图指局域有界算子的真空腿和伴随腿的共同闭包。用到的应力乘积可按[单应力稿第 2 节](../../20261213-single-source-dynamics/work/wave.md)的有界函数逼近。以下取 $L=2R$ 以留出磨光余量。

证明操作形式的一个更一般的恒等式。只要 $V$ 满足第 1 节条件，则 $V^*(T\otimes1)V\Omega$ 自配为两腿图元素，其 $F$ 仍为 $F_T$。先取一项 $A=A_i$。在 $N_R$ 强星逼近 $A$ 的有限迹酉词线性组合可取共同有界，由 Kaplansky 密度。为让 $T$ 可以作用，对近似及目标同时取实时间平移平均，核为支在 $(-\delta,\delta)$ 的光滑概率密度，$\delta<R$。在真空腿上这给 $H$ 的快降乘子，故固定 $\delta$ 时真空腿在任意固定能量图内收敛，算子仍强星收敛。每个磨光的近似又可用有限实平移和逼近，收敛包含所需的真空图范数，因为原有限迹酉词保光滑域。最后令 $\delta\downarrow0$，目标真空腿 $A\Omega$ 本身在所需图内，故 $A^*TA\Omega$ 连同相同的伴随腿均得到逼近。各步以两腿界传递上式。取有限部分和，再用 $V$ 等距及 $(T\otimes1)V\Omega$ 存在，得到所称恒等式。

另一方面 $V^*BV\in N_R$，因为它与 $N_R'$ 对易。因此
$$
   \|[(T\otimes1)-B]V\Omega\|
       \ge \|V^*[(T\otimes1)-B]V\Omega\|
       \ge (C_0\sqrt{2R})^{-1}\|F_T\|_2 .                           \tag{3}
$$
对固定 $T$ 这同时控制减任意常数后的误差。没有对未知的高能态应用真空光壳公式，所用向量在压回后是真空两腿。

## 3　在正光锥上放置一组波包

固定一根零方向 $v$，使用 $T_{vv}$。记 $b(E,p)$ 为相应的零动量分量，是 $E,p$ 的线性函数。用[单应力稿](../../20261213-single-source-dynamics/work/wave.md)的单窗公式及 02 [应力方向 (1)](../../20261211-ising-c4-02-entropy/track/quotient.md)的质量谱。对实光滑紧窗 $f$ 有
$$
 \begin{aligned}
    F_{T_{vv}(f)}(p)&=c_* b(|p|,p)^2\widehat f(|p|,p),\quad c_*\ne0,\\
    \|T_{vv}(f)\Omega\|^2
       &\le C\int d\rho(M)\int_{\mathbb R^2}
           \frac{d^2p}{E}\,b(E,p)^4|\widehat f(E,p)|^2,\\
    E&=(|p|^2+M^2)^{1/2},\qquad \rho([0,u])\le C u .
 \end{aligned}                                                       \tag{4}
$$
这里 $\rho=\rho_2+\rho_0/4$，第二式即真空腿 $b^2 U\widehat f$ 的普通动量范数，常数含 Fourier 规范。真空应力均值可扣除。

取一个实紧窗 $\chi$ 支在 $Q_r$ 内，$\widehat\chi(0)\ne0$。在 $n\le |p|\le2n$ 上取一块固定开角扇区，使 $|b(|p|,p)|\ge c n$，开角小于 $\pi/4$。在其内取间隔 $D$ 的方格点 $p_j$，$D$ 充分大后固定，点数 $d_n\asymp n^2$。置
$$
        f_j(\tau,x)=n^{-3/2}\chi(\tau,x)
                \cos(|p_j|\tau-p_j\cdot x),\qquad T_j=T_{vv}(f_j).
$$
将证明
$$
      \|F_{T_z}\|_2\ge c\|z\|_2,\qquad
                  \|T_z\Omega\|^2\le C\sqrt n\,\|z\|_2^2.          \tag{5}
$$

第一式只在每个 $p_j$ 附近半径 $\delta$ 的小圆上读。因 $||p|-|p_j||\le|p-p_j|$，$\delta$ 固定足够小时正频主项的绝对值有共同正下盖，$b^4 n^{-3}/|p|$ 有正上下界。其余正频项在该圆上至多 $C_k(1+|p_j-p_l|)^{-k}$，负频项至多 $C_k n^{-k}$，这里已提出共同振幅 $n^{-3/2}$。误差矩阵的行、列绝对和均至多 $C_k(D^{-k}+n^{2-k})$，取 $k>3$。对圆内同一相对坐标用 Schur 上盖，再积分，得到第一式。

第二式在质量壳上用 Cauchy 和空间中心的分离。对任意大 $k$，
$$
  |\textstyle\sum_j z_j \widehat f_j(E,p)|^2
   \le C_k n^{-3}\sum_{j,\pm}|z_j|^2
          (1+|p\mp p_j|+|E\mp |p_j||)^{-k}.
$$
确实右侧的移位权对 $j$ 之和一致有界。记 $d=|p\mp p_j|+|E\mp |p_j||$，则 $E\le 2n+d$，$M^2=(E-|p|)(E+|p|)\le C d(n+d)$。在 $1+d\asymp h$ 的二幂档，一项的空间面积至多 $Ch^2$，质量谱至多 $C\sqrt{h(n+h)}$，且 $b^4/E\le C(n+h)^3$。故该项积分乘 $n^{-3}$ 后至多
$$
       C n^{-3}\sum_{h\ge1\ {\rm dyadic}}
          h^{2-k}(n+h)^3\sqrt{h(n+h)}\le C'\sqrt n .
$$
这给 (5)。其与 (3) 合用便证明 (2)。

## 4　真空交换子的逼近数

取 $V=1$，(3) 允许减去 $N_R$ 的任一自伴元，再取实向量闭包。因此
$$
       \operatorname{dist}(T_z\Omega,K(N_R))\ge c\|z\|_2.
$$
由真空对 $N_R$ 循环分离和 Tomita 交换子定理，
$K(N_R)^\perp=iK(N_R')$，正交性取实部。具体地，$K(N_R)$ 为 Tomita 算子 $S$ 的不动实空间，原代数的自伴真空腿在其中稠密，由图逼近后取自伴部分即可。其辛正交补是 $S^*$ 的不动实空间，因为任一图向量可唯一写成两枚实不动向量的复组合。$S^*$ 是交换子的 Tomita 算子，故得所需实正交公式。

应力局域从属及自伴谱截断给 $T_z\Omega\in K(M_r)$。在这些向量张成的 $d_n$ 维实空间上，(5) 因而给出
$$
                   \|D\xi\|\ge c n^{-1/4}\|\xi\|.
$$
任何秩小于 $d_n$ 的算子在其中至少杀掉一个单位方向。取 $n\asymp\sqrt j$ 使 $d_n\ge j$ 即证 (1)。这一步所用估计不涉及缺陷向量的主动混合概率。与旧[缺陷谱](../../20261213-single-source-dynamics/work/wave.md)中的正迹类算子不同，$D$ 只由给定的两份代数及真空决定。

## 5　局域推进实验与未决处

令 $T$ 为一枚内应力窗，$U$ 为[局部推进](../../20261211-conformal-locality/ray/boost.md)在内平台实现固定小非零快度的酉，$P=U^*TU$ 仍为内区的几何变换窗。可选 $T$ 使 $F_P\ne F_T$。例如沿推进本征零方向取 $T_{vv}$，测试积分非零，则沿一条 $b\ne0$ 的光线把频率送至零，除以 $b^2$ 后两系数相差非平凡的二次推进因子，窗的几何推送保持积分。由连续性得到正测度的差。第 2 节于是还给
$$
    \|(V^*(T\otimes1)V-P-B_0)\Omega\|
       \ge \frac{\|F_T-F_P\|_2}{C_0\sqrt{2R}}
                 \qquad(B_0=B_0^*\in N_R).
$$
这允许任意多辅助分支和事后减去迹读数。平移也可用不同的自由波相位作同样检验。

剩下的问题是能否把题定 Ising 的时间片或薄层估计扩展到 $N_R'$。若对某个严格内区能证明上述实交换子属于 Schatten $8$，便排除这条零双迹分支。目前已知的空间分隔作用在 $M_R'$，对它相应的实交换子恰为零。真空对 $N_R$ 循环并不表明 $K(N_R)$ 在 $K(M_r)$ 中稠密，复线性张成的稠密性也不够。因此 (1) 给出了这个障碍必须具有的谱规模，仍未得矛盾，未证明 C。
