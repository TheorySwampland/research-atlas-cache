# 一枚内站、三个轴距和长度比二的原格取样

本端 ising-c2-08，Lacia。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态，采用[原格内站 (1)、(4)–(6)](site.md)、[单侧一阶的一致性](one-side.md#一阶和严格性)、12 [单尺度压力 (1)、(6)、(12)][pressure]和[光动量分解 (7)–(8)][fiber]及各自候选前提。以下把一份实盘的首阶响应与**半个楔反射距离**处的普通轴向对数导数比较。取这一距离使两端原函数在所有固定点同值，故只在一枚实际切线的任一有限开尺度段得到等号，就已选定该枚切线本身。这里不使用额外的伸缩不变测度。

## 原格读数

取整数 $n,M\ge2$。如[单站稿 (1)](site.md#有限矩阵)，在零层以 $nM e_x$ 为心、半径 $nM$ 的盘读取真空矩阵 $\rho_{M,n}$，标记盘内一枚站
$$
           z_{M,n}=\lfloor M(1-1/(2n))\rfloor e_x .
$$
以 $S$ 为该站的对角自旋矩阵，$G(j)=\mathbb E[\sigma_0\sigma_{j e_x}]$。置
$$
 \begin{gathered}
     Q_{M,n}=\operatorname{tr}
              (\sqrt{\rho_{M,n}} S\sqrt{\rho_{M,n}} S),\\
     W_{M,n}= n\log\frac{Q_{M,n}G(M)}
                        {G(2M)G(\lfloor M(1-1/n)\rfloor)},\\
     U_{N,n}=\frac1N\sum_{M=N}^{2N-1}|W_{M,n}|.
 \end{gathered}                                                       \tag{1}
$$
$Q_{M,n}$ 严格正由单站稿。$n$ 只作半径和标记到切点距离的倍率参数。每个 $M$ 只求一份盘内平方根配对。则
$$
 \boxed{\begin{aligned}
     \lim_{n\to\infty}\liminf_{N\to\infty}U_{N,n}=0
       &\quad\Longleftrightarrow\quad
                    \text{有至少一枚实际整场伸缩固定切线},\\
     \lim_{n\to\infty}\limsup_{N\to\infty}U_{N,n}=0
       &\quad\Longleftrightarrow\quad
                    \text{完整 Comparator C}.
 \end{aligned}}                                                       \tag{2}
$$
两个外极限都存在。长度比二可换成任一固定大于一的倍率。下文还允许仅有正比例的 $M$ 达到趋零误差。与[单站稿 (2)](site.md#有限矩阵)不同，这里没有第二次曲率极限，也不需用单侧的二阶下界。

## 切线上的两个标量

对任意实际磁切线 $X$ 写 $K_X(1)=1$，$d>0$，$\psi_d=\Psi(i d,0,0)$，时间能量为 $P$，$Q_\pm$ 为相反的两份抛物线荷。定义
$$
 \begin{aligned}
      p_X(d)&=-d K'_X(d)/K_X(d),\\
      l_X(d)&=
        \frac{\langle\psi_d,[d P+(Q_++Q_-)/d]\psi_d\rangle}{K_X(2d)},\\
      I_X(d)&=\int_0^\pi p_X(2d\sin\theta)\frac{d\theta}{\pi},\qquad
      B_X(d)=l_X(d)-p_X(d).
 \end{aligned}
$$
$p_X(2d)=2L(d)$，这里 $L$ 沿用 12 的记号。两份荷在 $\psi_d$ 上的期望相等，故该稿的压力平方恰为
$$
          D_X(d)= I_X(d)-l_X(d)\ \ge0 ,
          \qquad
          D_X(d)=0\ \Longleftrightarrow\ X\text{ 整场固定}.         \tag{3}
$$
核对系数，$d\langle P\rangle/K_X(2d)=L(d)$，所引光动量稿 (7)–(8) 给 $4P_X(2d,1/2)/K_X(2d)=L(d)-2\langle Q_-\rangle/(dK_X(2d))$，其中 $P_X$ 是线段密度的二重原函数。用 $t=\cot\theta$ 把 12 的 $I(d)$ 换成上面的 $I_X(d)$，代入其 (1) 即得 (3)。

两份函数 $p_X(d), l_X(d)$ 对 $d>0$ 实解析。第一份由磁质量 Laplace 公式。第二份在任意正内紧段由 $\psi_d$ 的管内解析性及两份光荷单独的共同指数余量给出，先用有界谱截断，内积在两槽分别延拓。两份都随 $X,d$ 联合连续，见[移动切线稿](moving.md)及[单侧稿](one-side.md#一阶和严格性)。按单位换元
$$
        p_X(e^s)=p_{\sigma_s X}(1),\qquad
        l_X(e^s)=l_{\sigma_s X}(1).
$$
故在全部 $d$ 及实际切线上有共同上盖。

## 平衡半个楔反射距离

取有界连续函数
$$
       H(X)=\int_0^\pi
            \left(\int_0^{\log(2\sin\theta)} p_X(e^s)\,ds\right)
                                                  \frac{d\theta}{\pi}.
$$
内层为有向积分。换元及支配收敛给
$$
            \frac d{dt}H(\sigma_t X)
                =I_X(e^t)-p_X(e^t)=D_X(e^t)+B_X(e^t).              \tag{4}
$$
所有固定点的 $p_X$ 均为常数，且
$\int_0^\pi\log(2\sin\theta)d\theta/\pi=0$，故这些点上的 $H$ **全为零**，即使维数不同。若把 $p_X(d)$ 换成 $p_X(2d)$，这一步会多一项维数乘常数。

若 $B_X(d)\ge0$ 对这条轨道的所有 $d>0$ 成立，则 (4) 使 $H$ 沿轨道非减且有界。两端极限集各自不变，$H$ 在每个极限集上为常数。由连续性，同一符号在轨道闭包上仍成立，因此 (3)–(4) 使每个端点都固定。于是两端的 $H$ 均为零，整条轨道上 $H$ 必恒为零，再由 (3) 得 $X$ 固定。反向固定时 $p_X,l_X$ 同为两倍磁维数，$B_X$ 恒零。

特别由解析性，
$$
    \boxed{\quad
       B_X(d)\text{ 在正轴内有一列不同且内聚的零点}
          \quad\Longleftrightarrow\quad X\text{ 整场固定}.
          \quad}                                                    \tag{5}
$$
任何非固定 $X$ 在 $[1,2]$ 中只有有限个零点。这里用的是 $B_X$ 的零点，单个位置的非负值没有被当成整条轨道的同一符号。

## 离散取样和外极限

记 $F_{M,n}=\log(Q_{M,n}/G(2M))$。由[单站稿 (4)–(6)](site.md#两份曲率的次序)，有共同的 $\epsilon_n\to0$，使沿实现 $Y$ 的任一整数列 $M_j$，
$$
       \limsup_{j\to\infty}
          |n F_{M_j,n}-l_Y(1)|\le\epsilon_n .
$$
确实 $c=1/(2n)$，开盘和外正则盘的读数都在对数下为 $\log K_Y(2)+2c l_Y(1)+o(c)$，余项一致。其余两个二点按原格距离换元，在每个固定 $n$ 给
$$
       n\log\frac{G(\lfloor M_j(1-1/n)\rfloor)}{G(M_j)}
                       \ \longrightarrow\ n\log K_Y(1-1/n)
                                    =p_Y(1)+O(1/n).
$$
最后误差一致于 $Y$，因共同正距二阶上盖。增大 $\epsilon_n$ 后，沿任一实现 $X$ 的 $N_j$ 有
$$
 \boxed{\qquad
    \limsup_{j\to\infty}
     \max_{N_j\le M<2N_j}|W_{M,n}-B_X(M/N_j)|\le\epsilon_n .
         \qquad}                                                    \tag{6}
$$
若否，取有正余量的反例 $M_j$，抽使 $M_j/N_j\to d\in[1,2]$，则 $M_j$ 实现 $\sigma_{\log d}X$。代入前两式及 $B_X$ 的连续性即矛盾。这里 $\epsilon_n$ 在取原格极限后使用，不主张存在已知的格点收敛速度。

定义 $\mathcal E(X)=\int_1^2|B_X(d)|\,dd$，则
$$
 \boxed{\begin{aligned}
   \lim_{n\to\infty}\liminf_{N\to\infty} U_{N,n}
                 &=\min_{X\in\mathcal K}\mathcal E(X),\\
   \lim_{n\to\infty}\limsup_{N\to\infty} U_{N,n}
                 &=\max_{X\in\mathcal K}\mathcal E(X).
 \end{aligned}}                                                       \tag{7}
$$
沿任一实现列先用 (6) 和 Riemann 和，聚值与 $\mathcal E(X)$ 的距离至多 $\epsilon_n$。全体上下极限各自抽取切线，反过来选实现极小或极大切线的整数列，即得 (7)。连续性和紧性保证极值存在，整数实现用 t13s [格距换元][mesh]。由 (5)，$\mathcal E(X)=0$ 恰为这枚 $X$ 固定。接 07 [全固定后的选择][choose]及格距换元，得到 (2)。

## 只要正比例的整数

第一行还等价于
$$
 \lim_{\epsilon\downarrow0}\limsup_{n\to\infty}\limsup_{N\to\infty}
   \frac1N\#\{M\in[N,2N):|W_{M,n}|\le\epsilon\}>0 .                 \tag{8}
$$
若不存在固定点，则
$\sup_X|\{d\in[1,2]:|B_X(d)|\le\eta\}|\to0$ 于 $\eta\downarrow0$。否则对反例紧抽切线，$B_X$ 在该段一致收敛，极限有正测度零集，与 (5) 矛盾。这里竖线为 Lebesgue 长度。对固定 $n,\epsilon$，选达到最内上极限的 $N$ 列再抽出 $X$。按 (6)，可将被计入的整数放进 $|B_X(M/N)|\le2\epsilon+\epsilon_n$。连续区间的均匀格点在此闭集上的上极限至多为该集长度，故 (8) 左端为零。反向取实现任一固定点的整数列，(6) 表明 (8) 左端为一。

## 一份有号总量

若只求至少一枚固定切线，可不取绝对值。在任意固定 $T>0$ 的尺度段上，用 (6) 的同一论证将 $2$ 换为 $e^T$，先送 $N$ 再送 $n$，得
$$
  \lim_{n\to\infty}\limsup_{N\to\infty}
    \frac1T\sum_{M=N}^{\lfloor e^T N\rfloor}\frac{W_{M,n}}{M}
      =\max_{X\in\mathcal K}\frac1T\int_0^T B_X(e^s)\,ds .
$$
以 $\mathcal P$ 为距离流的全部不变概率。按 (4)，再送 $T\to\infty$ 有
$$
 \boxed{\qquad
  \lim_{T\to\infty}\lim_{n\to\infty}\limsup_{N\to\infty}
    \frac1T\sum_{M=N}^{\lfloor e^T N\rfloor}\frac{W_{M,n}}{M}
      =-\min_{\mu\in\mathcal P}\int D_X(1)\,d\mu(X)\le0 .
       \qquad}                                                      \tag{9}
$$
确实原函数在两端的差除 $T$ 一致趋零。对平均压力的最小值，每段取极小轨道的时间经验概率。紧性给弱聚点，任意固定时间平移只改变长度有界的两端，故聚点不变。反向用任一不变概率对整段平均积分即可。由 (3)，(9) 为零恰好有至少一枚固定切线。这里若实际格量在上述顺序下有非负下盖，就会与全部非固定时的严格负总量矛盾。单独这个有号测试未排除带固定端点的非固定轨道。

**范围**　(7)–(9) 尚没有给出实际原格中误差足够小的整数或有号总量的下盖。它们把欠缺的实模型输入限定为同一种零层平方根配对与三个轴距的比较，普通二点的两个相近距离恰好支付一阶的尺度导数。

[pressure]: ../../20261212-ising-12-scale-flow/pressure.md
[fiber]: ../../20261212-ising-12-scale-flow/cone/fiber.md
[choose]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[mesh]: ../../20261211-tangent-uniqueness/transport/mesh.md
