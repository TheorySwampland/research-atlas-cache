# 用随机质量选择尺度，将相对梯度放入联合闭型

**同题独立推导。** c4-05 [联合入域](../../../20261211-ising-c4-05/evolution/domain.md)也已得到 (1)，采用共同平移的嵌套方片和 t16x [分离耗散](../../../20261211-ising-kac-fold/mirror/jump.md)。本稿采用确定的可细分 B 样条，按祖先概率传递系数。下文 (11) 利用凸截断直接给相邻导数费用，不需要估计不同级筛选函数微分的交叉内积。

**结论。** 沿用 c4-07 [标记方程 (1)–(2)](../../../20261211-ising-c4-07-radial-comparison/shell/mark.md)、[联合闭型 (1)–(5)](../../../20261211-ising-c4-07-radial-comparison/shell/form.md)、[全平面尾](../../../20261211-ising-c4-07-radial-comparison/shell/tail.md)，c4-03 [质量梯度 (1)–(6)](../../../20261211-ising-c4-03-even-channel/regular.md)及本组[奇异跳能 (1)](jump.md)、[质量控制 (1)–(5)](density.md)等候选输入。对于任一有界正高度紧支读数 $F$ 和固定正参考磁窗 $H$，令 $b=b_F$，$M=M^H$，$d\mu=\pi(d\xi)M_\xi(dy)$。则
$$
      \boxed{\quad b_F\in\mathscr V,\qquad
                K b_F=b_{AF},\qquad
                e^{-tK}D=D e^{-tA}.\quad}                              \tag{1}
$$
其中 $A$ 是真实平行面生成元，$D u_F=b_F$，$K$ 是该端加势联合闭型的非负生成元，$\mathscr V$ 是**指定测试代数的闭包**。后两句的定义域与该端[传递 (1)–(3)](../../../20261211-ising-c4-07-radial-comparison/shell/transfer.md)一致，由第一句推出。故可用该端的[严格熵恒等式](../../../20261211-ising-c4-07-radial-comparison/shell/entropy.md)。不同尺度的选择仍待证。

难点在于 $b_F$ 的位置 Hölder 指数未必过半。这里先用[普通热浴换位](jump.md)得到真实的跳能，再在一整段二幂尺度上分配平均权。质量小的方片不取商。每一层分给本层的权至多 $C/N$，分配比例的导数由同一祖先链中更细层的差来支付。

## 局部问题

在本页写 $M_y=M(dy)$、$M_z=M(dz)$，均取同一张面。对位置函数记
$$
   J_\xi(v)=\iint k(y,z)|v(y)-v(z)|^2 M_y M_z,\qquad
   \mathcal J(v)=E J_\xi(v).
$$
$\mathcal J(v,w)$ 表极化。对 $y\ne z$，写
$$
           d_z b(y)=c_F(y,z)-b(y)c_H(y,z).
$$
先固定光滑紧支位置权 $\theta$，记 $g=\theta b$、$d_z g(y)=\theta(y)d_z b(y)$。由[跳能 (1)](jump.md)、$b$ 的全局有界性和 c4-07 全平面尾，$\mathcal J(g)<\infty$。$d_z g$ 此时只按对角外公式，尚未用其平方可积性。标记方程给联合测试 $v$ 满足
$$
 E\iint D_z v(y) d_z g(y) M_y M_z
        =\langle \theta v,b_{AF}-b b_{AH}\rangle_{L^2(\mu)}
                      -\mathcal J(\theta v,b).                         \tag{2}
$$
这里 $D_z$ 是对面记录的梯度，位置 $y$ 不动。目标是构造一致有界、位置支在固定紧集的 $v_N$ 逼近 $g$，使 (2) 左侧控制 $v_N$ 的记录能量。

下文的所有网格只需在包含 $\operatorname{supp}\theta$ 的固定大方片内，另留固定宽缓冲。涉及贴近对角的上盖均在略大的固定紧集使用。取 $p>1$、$a=3-2p<1$、$a/2<q<1/2$ 如[质量控制](density.md)。用该稿的分割 $\chi_{j,i}$，尺度 $r_j=2^{-j}$。一枚节点简写为 $i$，其级数记 $j(i)$，$r_i$ 表所在级的尺度，中心 $x_i$，$w_i=w_{r_i}(x_i)$。令
$$
        m_i=M(\chi_i),\qquad Z_i=r_i m_i/w_i^2,\qquad
        Y_i=\frac{\int \chi_i(y)g(y)M_y}{m_i}.
$$
这些商在每个固定位置、固定尺度可由 c4-03 质量梯度稿 (1)、(6) 处理，分子只须将测试换成 $\chi_i\theta$。设
$$
              P_i=\varphi(Z_i),\quad 0\le\varphi\le1,
          \quad\varphi=0\ (Z_i\le\tau),\qquad
               \varphi=1\ (Z_i\ge2\tau),
$$
其中 $\varphi$ 光滑非减，$\tau>0$ 固定小。**好节点**指 $Z_i\ge\tau$，故只在好节点使用 $Y_i,D Y_i$ 或 $D P_i$。

## 单个节点

给每节点取大固定倍的闭方片 $Q_i$，使它包含支撑及其 $4r_i$ 邻域。记
$$
     e_i= w_i^{-2}\iint_{Q_i\times Q_i}|g(x)-g(y)|^2 M(dx)M_y .
$$
由[质量控制 (1)](density.md)，对 $x,y\in Q_i$ 有 $w_i^{-2}\le C (|x-y|/r_i)^{2p} k(x,y)$。在每级的重叠次数有界，先固定点对再按可用尺度求和，得逐记录
$$
             \sum_{j\ge j_0}\sum_{i:\, j(i)=j}e_i\le C J_\xi(g).
                                                                        \tag{3}
$$
对好节点，由 $m_i\ge\tau w_i^2/r_i$ 和 Jensen，
$$
              \int_{Q_i}|g(y)-Y_i|^2 M_y\le C_\tau r_i e_i.          \tag{4}
$$
写 $\|\cdot\|_M$ 为给定记录下关于 $M_z$ 的二次范数。由 c4-03 的商法则，
$$
 \begin{split}
     \int \chi_i(y)d_z g(y)M_y &=m_i(D_zY_i-E_i(z)),\\
     E_i(z)&=\frac{2}{m_i}\int\chi_i(y)(g(y)-Y_i)c_H(y,z)M_y.
 \end{split}                                                          \tag{5}
$$

给定 $N$，采用[质量控制 (3)、(5)](density.md)的高概率事件，所取级数 $N\le j\le2N$。同时要求所有 $k\ge j_0$ 级的归一化质量至多 $C(N+k)^q$，以及 $M(P)\le2^{N/2}$。前者由同稿 (2) 对每一网格应用，后者由全平面各有限阶矩。对任意给定的 $D_*>0$，可预先选 $\tau$ 足够小，使余事件概率至多 $C_{D_*}e^{-D_*N}$。在此事件上所有所用好节点满足
$$
          \boxed{\qquad
             m_i\|E_i\|_M^2\le C_\tau N^{2q} e_i,\qquad
             \|D P_i\|_M^2\le C_\tau N^{2q}/r_i .
          \qquad}                                                      \tag{6}
$$

证明 (6)。对于 $y$ 在固定紧集、$d=2^{-k}$ 充分小，(1) 型的距离比较和质量上盖给
$$
 \begin{split}
   \int_{|y-z|\asymp d} k(y,z)M_z&\le C(N+k)^q/d,\\
   \int_{|y-z|\asymp d}|c_H(y,z)|M_z&\le C(N+k)^q w_d(y)/d .
 \end{split}                                                          \tag{7}
$$
第二式也适用于 $c_F$。当 $|y-z|$ 有固定正下界时，$c_F,c_H$ 都有一致上盖，包括 $z$ 趋无穷，由 c4-03 质量梯度稿 (4) 先除以 $w(y,h)$ 再取分离极限。

对核 $c_H$ 取 $y\in\operatorname{supp}\chi_i$、$z\in Q_i$。两侧行和均至多 $C N^q w_i/r_i$。确实对 $d\le C r_i$ 用 $w_d(y)\lesssim (d/r_i)^p w_i$ 及 $p>1$ 求和，另一侧同理。Schur 估计遂给
$$
       \frac1{m_i}\int_{Q_i}\left|\int\chi_i u c_H M_y\right|^2M_z
          \le \frac{C N^{2q}w_i^2}{m_i r_i^2}\int\chi_i u^2 M_y
          \le \frac{C_\tau N^{2q}}{r_i}\int\chi_i u^2 M_y .
$$
在 $z\notin Q_i$ 的部分，用 Cauchy 消去 $m_i$，再用 $c_H^2\lesssim k$ 和 (7) 把 $d\gtrsim r_i$ 的局部费用求和得 $C N^q/r_i$，固定正距部分只付 $C M(P)$。取 $u=g-Y_i$ 和 (4) 得 (6) 首项。取 $u=1$ 给
$\|D m_i/m_i\|_M^2\le C_\tau N^{2q}/r_i$。另由 c4-03 质量梯度稿 (3)–(4)，$|D_z w_i|/w_i$ 在有界位置至多 $C/w_{r_i\vee|z-x_i|}(x_i)$，在固定正距外至多常数。将质量上盖逐档求和即得其平方积分至多 $C N^q/r_i$。用 $\varphi'(Z_i)Z_i$ 有界，证明 (6) 次项。

## 分配各级权重

对给定 $y$，按概率 $\chi_{2N,i}(y)$ 选末级节点，依[细分恒等式 (4)](density.md)的转移矩阵逐级反向选父节点。写 $i_j$ 为所得链，$\mathbb E_y$ **仅对这些确定的细分概率平均**，与 $\xi$ 的律分开。任一第 $j$ 级节点的概率恰为 $\chi_{j,i}$。在给定 $i_j$ 后的更粗祖先分布与 $y$ 无关。沿链简写 $P_j=P_{i_j}$、$Y_j=Y_{i_j}$ 等。令 $S_{N-1}=0$、$S_j=\sum_{l=N}^j P_l$，取
$$
  \zeta(s)=(1-4s)_+^4,\qquad
  A_j=\zeta(S_{j-1}/N)-\zeta(S_j/N),\qquad
  v_N(y)=\mathbb E_y\sum_{j=N}^{2N} A_j Y_j .                        \tag{8}
$$
只需在 $g$ 的固定邻域内使用分割。若一个节点的支撑不碰 $\operatorname{supp}\theta$，其 $Y_i=0$；故上式等于有限和，且支撑有固定紧上盖。

有 $0\le A_j\le C P_j/N$，各级和至多一。在高概率事件及对应位置附近的每条链上，$\zeta(S_{2N}/N)=\zeta'(S_{2N}/N)=0$，故各级和为一。由 $g$ 的位置连续性和 $M(P)$ 可积，$v_N\to g$ 于 $L^2(\mu)$，并有一致上确界。作为函数，
$$
     v_N(y)=\sum_{j=N}^{2N}\sum_{i:\,j(i)=j}
                       \chi_i(y)\,\overline A_i\,Y_i ,
     \qquad \overline A_i=\mathbb E[A_j\mid i_j=i],
                                                                        \tag{9}
$$
右边的条件平均只取祖先。故它在固定 $N$ 是有限个确定位置权与面函数的乘积和。

为说明 (2) 可在 $v_N$ 上用，$A_j$ 在 $P_j=0$ 时为零，可将 (8) 中每个 $Y_j$ 乘一枚在 $Z_j\ge\tau$ 恒一、在 $Z_j\le\tau/2$ 为零的光滑函数。于是定级后所有商都有确定正分母下盖。按 c4-03 质量梯度稿 (1)、(6)，$m_i$、分子、$w_i$ 及其梯度可分别以预测光滑函数及其梯度在任意固定有限阶范数逼近，值取 $L^n(\pi)$，梯度取 $L^n(\mu)$。普通链式法则及先对值作截断处理各有限乘积，$\zeta$ 可用 $C^1$ 一致逼近。$v_N$ 可取统一有界的同类逼近，逐个位置系数作截断即可。故 $v_N\in\mathscr V$。左侧 (2) 的传递只需 $\int_{K_0}|d_z g(y)|M_y$ 属于 $L^2(\mu)$，$K_0$ 为固定支撑，这由质量梯度稿 (1) 的绝对值高矩估计成立。位置权光滑化亦用同一估计。右侧由闭型连续性传递。

以下只在高概率事件估算。余事件在所需期望中皆给 $o(1)$。给出统一依据。令 $Z_*$ 为固定紧集及其缓冲内所有第 $k\ge j_0$ 级网格和扩大网格上 $Z(Q)/(1+k)^q$ 的上确界。由质量控制 (2) 它有全部固定正矩。把 (7) 中 $(N+k)^q$ 换成 $C Z_*(1+k)^q$，即为不需事件的上盖。故 $\sup_z\int_{K_0} (|c_H|+|c_F|)M_y\le C(Z_*+M(P))$，小尺度用 $p>1$。按 (1) 型的逐面多项式下盖，$w_i^{-1}$ 以及好节点 $m_i^{-1}$ 至多 $C_\tau 2^{C N}$。由 (5)、商法则、(8) 的有限求和，所有需要的 $D Y_i,D P_i,D v_N$ 绝对值在这些节点或相应乘权后都由 $C_\tau 2^{C N}(1+Z_*+M(P))^C$ 上盖，指数 $C$ 与 $\tau$ 无关。故记录微分平方及 (2) 左侧有同样型的可积上盖。位置跳能的局部近对角部分由 $v_N$ 位置 Lipschitz 常数 $O(2^{2N})$ 和 (7) 同样处理；固定正距离部分由有界性及全平面尾直接控制。取 $D_*$ 充分大，用 Cauchy 即可。后文涉及 $e_i$ 的精细估计只在好事件上使用，不要求 $J_\xi(g)$ 有更高阶矩。

## 空间跳项

在高概率事件，固定 $y,z$ 距离 $d\asymp2^{-k}$ 充分小且其中一点在 $v_N$ 的支撑内。在 (9) 中两处权和均为一，故可以从 $Y_i$ 减去 $g(y)$。对 $r_i\ge d$ 用
$|\chi_i(y)-\chi_i(z)|\le C(d/r_i)\mathbf1_{Q_i}(y)$。对 $r_i<d$ 分别以 $\chi_i(y),\chi_i(z)$ 上盖，并在后者把 $g(y)$ 换成 $g(z)$，多付 $|g(y)-g(z)|$。各层重叠有界，$\overline A_i\le C/N$ 且坏节点上为零。由 Cauchy，
$$
 \begin{split}
 |v_N(y)-v_N(z)|^2
 &\le C|g(y)-g(z)|^2\\
 &\quad+\frac C N\sum_{i\,\text{好}}\min(1,d^2/r_i^2)
              \sum_{x=y,z}\mathbf1_{Q_i}(x)|Y_i-g(x)|^2 .
 \end{split}
$$
固定 $i$ 后，按 (7) 对另一位置求和，系数至多 $C N^q/r_i$，因为
$\sum_{k\ge j_0}(N+k)^q 2^k\min(1,2^{-2k}/r_i^2)\le C N^q/r_i$。用 (4)、(3) 即得
$$
                     \sup_N\mathcal J(v_N)<\infty .                \tag{10}
$$
固定正距及余事件已在上节处理。因 $\theta$ 固定光滑，$\mathcal J(\theta v_N)$ 也一致有界。于是 (2) 右侧有固定上盖。

## 记录方向的强制估计

在每条可用的链上，$\zeta$ 的凸性和末端导数为零使
$$
 \begin{split}
  D v_N(y)
    &=\mathbb E_y\sum_j \big(A_j D Y_j+C_j\big),\\
  C_j&=\sum_{l<j} B_{lj}(Y_l-Y_j)D P_l,\\
  B_{lj}&=\frac1N[\zeta'(S_j/N)-\zeta'(S_{j-1}/N)]\ge0,\qquad
             B_{lj}^2\le C A_j/N^3 .
 \end{split}                                                         \tag{11}
$$
确实 $P_l$ 改变的本级权导数是 $-\zeta'(S_l/N)/N$，它正好是所有更细级 $B_{lj}$ 的和。末界可由 $|\zeta''|^2\le C(-\zeta')$ 后在长度 $P_j/N$ 的区间上 Cauchy 得到。$C_j=0$ 于 $A_j=0$，以下这种商作零。$A_j,C_j$ 只读至第 $j$ 级为止的祖先。这一顺序保证在对 $y$ 积分时可以用 (5)。

记下列量均为给定记录的非负数，
$$
 \begin{split}
  T_N&=\int M_y\,\mathbb E_y\sum_j A_j\|D Y_j\|_M^2,\\
  R_N&=\int M_y\,\mathbb E_y\sum_j A_j\|E_{i_j}\|_M^2,\\
  S_N^*&=\int M_y\,\mathbb E_y\sum_j\|C_j\|_M^2/A_j .
 \end{split}
$$
由 (6)、(3) 和 $A_j\le C/N$，
$$
          R_N+S_N^*\le C_\tau N^{2q-1}J_\xi(g).                     \tag{12}
$$
对 $S_N^*$ 详述。由 (11) 及 Cauchy，
$$
          \|C_j\|_M^2/A_j
                 \le C N^{-2}\sum_{l<j}|Y_l-Y_j|^2\|D P_l\|_M^2 .
$$
对固定祖先 $i_l=i$ 及固定后层 $j$，记 $P_{ik}^{(l,j)}$ 为从第 $j$ 级的 $k$ 回到该祖先的概率。由 (4) 型细分及 Jensen，
$$
   \sum_{k:\, j(k)=j}P_{ik}^{(l,j)}m_k |Y_i-Y_k|^2
              \le\int \chi_i(y)|Y_i-g(y)|^2 M_y\le C_\tau r_i e_i
$$
在 $D P_i\ne0$ 的好节点成立。这个和正是先对 $y$ 积分再平均祖先链的结果。用 (6) 的第二式，每个祖先再付至多 $N$ 个后层，得 (12)。

用 (11) 计算 (2) 左侧的逐记录积分。先按 $i_j$ 条件化再对 $y$ 积分，因更粗的祖先概率不依赖 $y$，(5) 把 $d_z g$ 精确换为 $D_zY_j-E_{i_j}(z)$，原来的 $M_y$ 积分留下同一 $m_{i_j}$。于是
$$
 \begin{split}
   \iint D_z v_N(y) d_z g(y) M_y M_z
      &\ge T_N-\sqrt{T_N R_N}-\sqrt{T_N S_N^*}-\sqrt{R_N S_N^*}\\
      &\ge \tfrac12 T_N-C(R_N+S_N^*),\\
   \iint |D_z v_N(y)|^2 M_y M_z &\le 2T_N+2 S_N^* .
 \end{split}                                                          \tag{13}
$$
第二行估计和末行仅用 Cauchy 与各级权和为一。没有预先要求 $d_z g(y)$ 在两位置下平方可积。由 (12)、$2q<1$ 和 (3)，误差期望趋零。结合 (2)、(10) 及余事件控制，先得 $E[\mathbf1_{\rm 好事件} T_N]$ 一致有界，再由末行得 $v_N$ 的联合型范数一致有界。取弱收敛子列，$L^2(\mu)$ 极限为 $g$，故 $g\in\mathscr V$。

## 显式逼近的强收敛

对固定 $\theta$，(8) 的原序列还满足 $v_N\to g$ 于联合型范数。事实上有界性和二次极限唯一性给整个序列的型弱收敛。按下一节的分离测试，闭型记录微分就是 $d_zg(y)$。因此 (13) 左首项的均值趋于记录梯度范数平方。按 (5)、(11)–(12)，它与 $E[\mathbf1_{\rm 好事件}T_N]$ 的差的绝对值至多
$$
           E[\mathbf1_{\rm 好事件}
                (\sqrt{T_N R_N}+\sqrt{T_N S_N^*}+\sqrt{R_N S_N^*})]+o(1)=o(1).
$$
在 (13) 末行使用更精确的 $(\sqrt{T_N}+\sqrt{S_N^*})^2$，故记录梯度范数也收敛，弱收敛加强为强收敛。跳部分在 $|y-z|$ 有正下界时由 (8) 及支配收敛传递。在 $|y-z|<d_0$ 的小区，(10) 的证明给 $v_N$ 的跳能上极限至多该区 $g$ 跳能的固定倍，误差 $O(N^{q-1})$ 趋零。送 $d_0\downarrow0$ 即得跳部分的强收敛。

## 从局部到全平面

对每个 $\theta$，刚得到的 $g=\theta b$ 的闭型梯度正是 $d_z g(y)$。可按 c4-07 [传递稿 (2) 后](../../../20261211-ising-c4-07-radial-comparison/shell/transfer.md)的分离支撑分部积分识别，加上确定的 $\theta(y)$ 不改变该论证。因 $M$ 无原子，对角质量为零。

取 $0\le\theta_R\le1$ 等于一于半径 $R$ 圆盘，支在两倍圆盘，斜率至多 $C/R$。由 (1) 型跳能和 c4-07 全平面尾，$\mathcal J(\theta_R b)$、$\mathcal J(\theta_R^2 b)$ 一致有界。对 $\theta=\theta_R$，(2) 现在可由连续性测试 $v=\theta_R b$。具体乘固定光滑位置权在联合型上对有界逼近可用有界压缩、逐点子列和 $\mathcal J(\theta_R)<\infty$，故 $\theta_R v$ 的跳部分也能传极限。由 (2) 得
$$
       E\iint\theta_R(y)^2 |d_z b(y)|^2 M_y M_z\le C,
$$
常数与 $R$ 无关。于是 $\theta_R b$ 在联合型域中有界，二次极限为 $b$，证明 (1)。

本稿依赖前述热浴标定、带权强极限及真面随机测度的候选证明。它补的是 [c4-07 传递稿](../../../20261211-ising-c4-07-radial-comparison/shell/transfer.md) 讨论的额外入域。真空伸缩响应是否消失，以及所有切线是否有尺度律，仍属不同问题。
