# 两份无场图交换稀疏端点的配分和

ising-04，Lacia。取 [正源版](leaf.md) 的三维最近邻、单位耦合、精确临界、零场、无限体积自由态和高斯体窗标准差 $c_L$。另用 [双层稀疏接点 (1)–(5)](../../20261211-tangent-uniqueness/higher/sparse-gluing.md)、[有号磁窗的一格梯度 (2)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md#条件磁化的一格梯度)、[双层位置点过程 (1)–(2)](../particle.md) 的候选输入。这次不加任何磁源。两份图的每条新边非负，只在两种配对之间改变接法。可以始终用有限强度的新边。

## 单份原格与两类辅助自旋

取 $S\ge R\to\infty$，$L_1=R,L_2=S$。宏观尺度选
$$
 \begin{gathered}
         H=\lceil e^S\rceil,\qquad A_\lambda=c_{L_\lambda}/c_H,
              \qquad A=\max_\lambda A_\lambda,\\
         n=\lfloor A^{2/3}\rfloor,\qquad N=n^3,\qquad
                         \theta_\lambda=A_\lambda/(2A).
 \end{gathered}
$$
取大 $H$ 为使两类稀疏接点数相同后，较大胞的偶投影误差仍统一趋零。$N/A^2\to1$，$A/\min A_\lambda\le C S^\beta$，$n\lesssim H^{2\beta/3}$，其中 $1/2<\beta<3/4$ 为滑动幂上指数。

将 $(0,1)^3$ 等分为 $N$ 个立方。每个中心 $p$ 配两枚小胞，标号 $i=(p,\lambda)$，中心 $p_i=p+(-1)^\lambda e_1/(4n)$，格站 $y_i=\lfloor H p_i\rfloor$。取 [同一非负窗表及条带](../sewing/comparison.md#一次指定几何和模板)，两胞都按 $p\in B_j$ 取 $f^{(i)}=f_j$，只在 $r_j\le S$ 时保留，否则取零。按 [正源版](leaf.md) 在 $y_i$ 读
$$
                 F_i=Q_i(f^{(i)})
                      =\frac{\sum_x f^{(i)}((x-y_i)/L_\lambda)\sigma_x}
                                    {c_{L_\lambda} L_\lambda^3}.
$$
每胞增加两枚辅助自旋 $\eta_i,\xi_i$，从独立公平符号开始，增加指数
$$
           \sum_{i=(p,\lambda)}
                    \big[\eta_i F_i+\operatorname{arctanh}(\theta_\lambda)
                                           \eta_i\xi_i\big].
$$
$\xi_i$ 是只与 $\eta_i$ 相接的一枚叶。归一后，记 $\xi$ 全表边际相对公平乘积概率 $\gamma_N$ 的密度为 $p_N$。同一中心交换两类叶的置换记为 $\pi$。特别地 $\pi^2=1$。

## 无场比较

在上述同一张图上取两份独立样本。给出 $0<z\le1$。令 $P$ 是恒等或 $\pi$，记
$$
              Z_P(z)= E\prod_i (1+z\,\xi_i^{(1)}\xi_{P i}^{(2)}).
$$
当 $z<1$ 时，每个因子就是强度 $\operatorname{arctanh}z$ 的铁磁边除以该强度的双曲余弦。$z=1$ 时直接将两端相等作为约束，因子为二乘指标。对任一固定 $z\in(0,1]$，
$$
 \boxed{\begin{aligned}
     \text{完整 Comparator C}
      &\ \Longleftrightarrow\
          \lim_{R\to\infty}\sup_{S\ge R^2}
                          [Z_{\rm id}(z)-Z_\pi(z)]=0\\
      &\ \Longleftrightarrow\
          \lim_{R\to\infty}\sup_{S\ge R^2}
                       \|p_N-p_N\circ\pi\|_{L^2(\gamma_N)}=0 .
 \end{aligned}}                                                     \tag{1}
$$
这里 $S\ge R^2$ 均可改成 $S\ge R$。密度 $p_N$ 的二次范数在所列全体网格上有共同上盖。令 $\widehat p_N(I)$ 为 Walsh 系数，即叶表中 $\prod_{i\in I}\xi_i$ 的期望。有限表上恰有
$$
            Z_{\rm id}(z)-Z_\pi(z)=
                \tfrac12\sum_I z^{|I|}
                   \big(\widehat p_N(I)-\widehat p_N(\pi I)\big)^2 .
                                                                    \tag{2}
$$
特别是非负差。对任一固定 $z>0$，仅保留 $|I|=2$ 的和也给 (1) 的等价条件。以下给出这项的极限，避免把高阶量消失作为先决条件。

## 两个配分的极限

沿任一联合收敛列 $X_R\Rightarrow Z_1,\ X_S\Rightarrow Z_2,\ X_H\Rightarrow X$，记
$$
       b_\lambda\big|_{B_j}=L_{Z_\lambda}(f_j),\qquad
             \mathfrak Z_X(w)=E \exp\!\int w X_1 X_2,
$$
$b_\lambda$ 在单位立方外取零。$X_1,X_2$ 是宏观切线 $X$ 的两份独立副本。则
$$
 \boxed{\qquad
       Z_{\rm id}(z)\longrightarrow
                \mathfrak Z_X\big(\tfrac z4(b_1^2+b_2^2)\big),\qquad
       Z_\pi(z)\longrightarrow
                \mathfrak Z_X\big(\tfrac z2 b_1 b_2\big).
       \qquad}                                                      \tag{3}
$$
收敛在 $[0,1]$ 上成立，可逐次取 $z$ 的任意固定阶导数。宏观两张图中的剂量次序**逐点**成立，差为 $z(b_1-b_2)^2/4$。没有假定两小尺度的场律相同。

### 积掉叶表

设 $M_i=E e^{F_i}$，下文 $E$ 读原格。记
$$
       C_i=\cosh F_i/M_i,\qquad S_i=\sinh F_i/M_i,\qquad
       d_i=L_{L_{\lambda_i}}(f^{(i)}),\qquad
       Z_0=E\prod_i C_i .
$$
$d_i$ 是 [真实格磁荷](../sewing/determinant.md#单胞的真实磁荷) 单位下的系数，绝对值有共同上盖。在两份原格上把两种辅助自旋全部求和，得
$$
 \begin{aligned}
      Z_P(z)&=Z_0^{-2} E\prod_i D_i,\\
      D_i&= C_i^{(1)} C_{P i}^{(2)}
                 + z\theta_{\lambda_i}\theta_{\lambda_{P i}}
                                        S_i^{(1)} S_{P i}^{(2)} .
 \end{aligned}                                                      \tag{4}
$$
初始同一张辅助图的配分在差值两端完全相同。$D_i$ 对实 $z\in[0,1]$ 非负、均值为一。更一般对任意给定的复 $z$ 紧集，一次绝对矩有共同上盖。

### 单接点余量

给定乘积展开中出现的标号集 $I$，$k=|I|\ge1$。令
$$
      \rho_i=\min\big(\{1\}\cup\{|p_i-p_j|_\infty:j\in I,\ j\ne i\}\big).
$$
在各层以相应站为心取半径 $c H\rho_i$ 的缓冲，$c>0$ 固定充分小。同一层的各缓冲互不相接，因为两种配对下标间距离只差固定倍数。给出这两份原格的全部缓冲外自旋，各标号的两盒内部条件独立。

用 [双层稀疏接点 (3)](../../20261211-tangent-uniqueness/higher/sparse-gluing.md#单接点在给定外部两张报告后的误差) 的单处式。令 $h_i^{(1)}$ 是第一层在给出缓冲外自旋后 $\sigma_{y_i}$ 的条件均值，第二层同理。由于偶项无磁荷，奇项的格磁荷为 $d_i/c_{L_{\lambda_i}}$，有
$$
 \begin{aligned}
 E[D_i-1\mid{\rm out}]
       &=\frac{z\,d_i d_{P i}}{4 A^2 c_H^2}
                                  h_i^{(1)} h_{P i}^{(2)}
                                +\mathcal E_i,\\
 |\mathcal E_i|&\le o(1) N^{-1}\rho_i^{-2\beta}.
 \end{aligned}                                                      \tag{5}
$$
对复 $z$ 可逐项使用偶、奇投影。核对第二行，每一内盒半宽至多 $C S^2$，两层共同取此上盖。设 $g_s^2=E\sigma_0\sigma_{\lfloor s\rfloor e_1}$。外部投影的相对尺寸和振幅均至多
$$
          \tau=C S^2 n/H,\qquad
          d_\rho=C S^\beta\rho_i^{-\beta}/\min_\lambda A_\lambda
$$
中的对应一项，振幅由 $g_{H\rho_i}/g_{S^2}$ 及滑动幂得到。因此 $N\rho_i^{2\beta}|\mathcal E_i|\le C N S^{2\beta}\tau^\gamma/(\min A_\lambda)^2=o(1)$。这里 $\gamma>0$ 是单接点稿的余量。主项由 $|h_i^{(1)}|+|h_{P i}^{(2)}|\le C c_H\rho_i^{-\beta}$ 至多为 $C N^{-1}\rho_i^{-2\beta}$。$H$ 的选择只为吸收固定幂的 $S$，并未用任何未知收敛速度。
### 双份点数与最近距离

在 (5) 中将每个 $D_i-1$ 换成
$$
               \frac{z\,d_i d_{P i}}{4A^2}
                   \frac{\sigma^{(1)}_{y_i}}{c_H}
                   \frac{\sigma^{(2)}_{y_{P i}}}{c_H}.
$$
它的条件均值正是所需主项。只在取期望的乘积展开中如此替换，不把一加此量当成概率密度。逐标号条件独立及望远镜给固定 $I$ 的期望误差至多
$$
                o(1)\, k (C/N)^k\prod_{i\in I}\rho_i^{-2\beta}.
$$
按 [最近距离 (5)](../../20261211-tangent-uniqueness/higher/sparse-gluing.md#最近邻距离乘积的求和)，对所有 $k$ 和 $I$ 求和后仍是 $o(1)$。单独的每阶上盖为 $C^k/(k!)^{1-2\beta/3}$。该求和引理的启用只要点数至多 $2N$、最小距至少 $1/(2n)$，可用半宽 $1/(16n)$ 的不交立方逐点摊开。取 $z=0$ 可知 $Z_0^2\to1$。全程 $o(1)$ 一致于任意固定复 $z$ 紧集。

对固定 $k$，先留标号间距至少 $\delta>0$ 的项。其两层 $k$ 点核在 $c_H$ 单位下均一致趋于 $X$ 的 $k$ 点磁矩核 $S_{k,X}$，两个位置表在宏观误差 $O(1/n)$ 内相同。说明原格逐点传递的理由。给各分离点取固定小倍 $\delta H$ 的分离盒，在各自壳上作条件投影。每个单站的投影上确界至多 $C_\delta c_H$，一格平移差至多 $C_\delta c_H/H$，见 [格梯度 (2)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md#条件磁化的一格梯度)。故在分离区各核有共同连续模，弱极限由固定窗矩唯一确定。去掉 $\delta$ 时，先选 $2\beta<p'<3/2$，最近距离在 $\delta$ 以内的项再按 $p'$ 计费，多出 $\delta^{p'-2\beta}$。故对每固定阶近碰总误差一致消失。

由真实磁荷传递，各固定条带上 $d_i\to b_{\lambda_i}(p)$，无限尾按条带体积和共同上盖消去。在有序表上计数再除以 $k!$，用 $N/A^2\to1$，第 $k$ 阶趋于
$$
          \frac1{k!}\int S_{k,X}(x_1,\ldots,x_k)^2
                               \prod_{\ell=1}^k w_P(x_\ell)\,d^3x_\ell ,
$$
其中 $w_P$ 分别为 (3) 的两份剖面。再按共同级数上盖和 [磁矩平方表示](../particle.md#有限体积) 求和，得 (3) 及所称的各阶导数收敛。

## 两点就可判别

记 $K_X$ 为宏观二点核。由 (2)–(3) 取 $z^2$ 系数，得到
$$
 \boxed{\quad
   \lim\frac12\sum_{|I|=2}
                  \big(\widehat p_N(I)-\widehat p_N(\pi I)\big)^2
          = \frac1{32}\iint K_X(x-y)^2
                        \big(b_1(x)-b_2(x)\big)^2
                        \big(b_1(y)+b_2(y)\big)^2\,dx\,dy .
       \quad}                                                       \tag{6}
$$
这是把两份剖面的平方核配对相减，用核的对称性将差及和放在两端所得。$b_1,b_2$ 均非负，且在某一固定条带上有共同正下盖。确实取同一非零非负方向的足够小振幅，磁荷的一次项为窗质量，余项由固定窗的 Wick 上盖一致控制。$K_X$ 在单位立方中的点距上有统一正下界，平方可积上盖一致。因此 (6) 的值与
$$
                      \sum_j2^{-j}
                    |L_{Z_1}(f_j)-L_{Z_2}(f_j)|^2
$$
只差共同正常数倍。由 [正源版的恢复](leaf.md#接回完整-c)，该值为零恰当且仅当 $Z_1$、$Z_2$ 同律。若同律，两份极限剖面相同，故 (3) 的整个差也为零。可将 (1) 再改成 $Z_{\rm id}(z)/Z_\pi(z)\to1$，因为 $Z_\pi(z)\ge1$ 由 GKS，且 (3) 给共同上盖。任两条不同切线可先后各选一枚整数 $R$、$S\ge R^2$ 实现，再取 $X_H$ 子列，故 (1) 及二阶版本都成立。这里对 $R$ 的要求只是 $R\to\infty$，对 $S$ 的要求为 $S\ge R^2$。所引量词归约覆盖全部正实格距、全部混合矩以及非零切线只差正常数。

## 作为一次趋于恒等的置换

把 $p_N$ 按公平符号的 Walsh 展开看作对 $2N$ 枚坐标的实函数。在每个 $p$ 所属的小立方，按第一坐标将它切成两半，左半给第一类，右半给第二类。以 $\epsilon_i$ 表坐标符号，在两半上分别给常值 $\sqrt{2N}\epsilon_i$。把这个场在平滑窗 $g$ 上的积分记为 $W_N(g)$。交换两半时，在底空间的位移至多 $1/(2n)$。若对每个 $\epsilon>0$ 存在固定有限组平滑窗 $g_l$ 和有界 Lipschitz 函数 $F$，使
$$
       \limsup_{\substack{R\to\infty\\ S\ge R^2}}
          \|p_N-F((W_N(g_l))_l)\|_{L^2(\gamma_N)}<\epsilon ,
                                                                    \tag{7}
$$
则 C 成立。因为每个 $W_N(g_l)$ 在置换前后的差的二次范数至多 $C_{g_l}/n$，由正交性直接求和即可。把该条件写成**对单通道的相对紧性**也足够，即允许 $F$ 和各 $g_l$ 随 $R,S$ 从固定紧集选取。

**范围。** 两类分别读取时有二次范数的紧性，见 [分开的两个通道](channel.md)。要求把两类当成空间上相邻的同一种读数时，目前尚未证明 (7)。几何位置的置换趋向恒等本身不控制变动的全表密度。上游的限制例同样可用，把第二类模板乘固定 $c\ne1$ 即会在相同半径产生严格差。
