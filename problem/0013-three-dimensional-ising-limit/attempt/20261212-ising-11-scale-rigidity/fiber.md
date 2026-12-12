# 只测一个推进频率和一个虚幂

Lacia，ising-11。三维最近邻、单位耦合、精确临界、零场、无限体积自由态，任一实际磁切线的增广网。沿用 [横移 (1)–(8)](phase.md) 的光轴、上游前提和单磁嵌入。另用 [07 正质量与静止轴][rest] 中的 Poincaré 表示及空间反射。去真空，在单磁空间取全部实横动量 $k$ 和全部正质量 $m$，不需质量测度绝对连续。

## 一枚纤维

令 $A=Q_n,\ B=Q_{-n}$，$\Pi$ 为外部单磁投影。取 $t\in\mathbb R$，$t\ne0$。有界算子
$$
                   C_t=\Pi[A^{it},B^{it}]\Pi
$$
与纵向实推进群对易。在单磁空间用通常的快度坐标
$$
     N=(k^2+m^2)/4,\qquad h=\log N,\qquad
      r=\log b-h/2,\qquad b=\sqrt N\,e^r,\quad a=\sqrt N\,e^{-r},
$$
对 $r$ 作相位 $e^{-ipr}$ 的酉 Fourier 变换。记 $C_t(p)$ 为 $C_t$ 在 $p$ 处的纤维，它在 $\mathcal H_\sigma=L^2(dk\,d\rho_X)$ 上有唯一强连续版本，见 (3)。则
$$
 \boxed{\quad
    t p\ne0,\quad C_t(p)=0
                \quad\Longrightarrow\quad P_X(r',w)=0
                      \quad(r'>0,\ 0<w<1).
         \quad}                                                      \tag{1}
$$
$P_X$ 是线段双原函数。实际上定义 $s_j(C)=\inf_{\operatorname{rank}R<j}\|C-R\|$，则
$$
 \boxed{\quad
    P_X\not\equiv0\quad\Longrightarrow\quad
         \liminf_{j\to\infty}j^2s_j(C_t(p))>0
                                   \quad\text{对每一对 }tp\ne0 .
       \quad}                                                       \tag{2}
$$
特别若完整 C 失败，有同一枚 07 斜率检验达标的实际切线对**所有**这些参数满足 (2)。反向在整场固定时所有纤维均为零，按[横移稿](phase.md)的单磁约化事实即可。$p=0$ 由反射自动给零，不能用这个参数。

## 具体乘积

在正向适配标架，$L=-\partial_k^2+\Lambda^2$，$A=bL$，$N$ 和 $h$ 中用全内部质量 $M$ 替代 $m$。用 $J$ 表内部单磁嵌入并在 $k$ 上延为恒等。轴反射在 $r$ 表中为 $V$ 乘 $r\mapsto-r$，$V$ 是 $k,M$ 的可分解酉，$V^*=V,\ VJ=J$。确实空间反射保 $k,M$，交换 $a,b$ 并反转纵推进参数。提去 $r\mapsto-r$ 后的酉既在 $r$ 上可分解又与 $r$ 平移交换，故不依赖 $r$。单磁是标量。$B$ 由此反射共轭 $A$ 得到。

置 $\alpha=it$。在 $p$ 表中 $A^{it}$ 把输入在 $p-t$ 的值乘
$$
                       N^{ip/2} L^\alpha N^{-i(p-t)/2}.
$$
这是先在 $\log b$ 表中作 $b^{it}$ 的频移，再把两端改为 $r$ 坐标。$B^{it}$ 用 $p\mapsto-p$ 及 $V$ 共轭。因而
$$
 \begin{gathered}
   \lambda=(ip-\alpha)/2,\qquad \mu=(-ip-\alpha)/2,\qquad
         U_\lambda=N^\lambda L^\alpha N^{-\lambda},\\
   \boxed{\quad
    C_t(p)= J^*N^{\alpha/2}
             (U_\lambda V U_{-\lambda}-U_\mu V U_{-\mu})
                                    N^{\alpha/2}J .
          \quad}                                                     \tag{3}
 \end{gathered}
$$
两侧相位都是 $N^{\alpha/2}$。强连续由每个有界酉族的强连续得到。$L$ 无零核，由 $k$ 的 Fourier 变量无原子即可。

## 二阶系数

取 $T_y=e^{-iyk}$，$D=i\partial_k$。用单磁测试 $v,w$，在 $k,m^2$ 光滑紧支且 $k$ 离零。可把 (3) 外面的两份相位分别吸入两槽。以 $G$ 表去掉外相位的压缩差，令 $K$ 表 $J^*\Lambda^2 J$ 在单磁内的型。对虚参数 $\lambda$ 记 $K_\lambda=N^\lambda K N^{-\lambda}$，这是按两槽乘子定义的型。则
$$
   \boxed{\quad
    \lim_{y\to\infty} y^{2-4it} T_y^* G T_y
       =\alpha\left(K_\lambda+K_{-\lambda}-K_\mu-K_{-\mu}
                        -8i\alpha p\,\frac{m^2}{(k^2+m^2)^2}\right)
                    \quad\text{在所给测试间}.
          \quad}                                                     \tag{4}
$$

具体核验。由[横移稿 (3)](phase.md)，
$$
 y^{-2it}T_y^* U_\lambda T_y
       =1+2\alpha D_\lambda/y+
            \alpha\big(N^\lambda\Lambda^2N^{-\lambda}
                       +(2\alpha-1)D_\lambda^2\big)/y^2
                     +O_{v,t,p}(y^{-3}),\qquad D_\lambda=D-i\lambda h'.
$$
在 $Jv$ 上读普通范数，伴随同样。为得到三阶上盖，在小参数区间用三阶余项，其余按 $h_y^2(D^2+\Lambda^2)>1/16,\ h_y=1/y$ 及任意固定正整数图支付，参见[横移稿的余弦分片](phase.md)。没有对 $V$ 求导。对第一份乘积，将左算子移到测试槽。零阶和一次系数在 $\lambda,\mu$ 两份中相同。二阶只有一端的 $\Lambda^2$ 项能进入非磁空间，此时另一端还是单磁波，故 $V$ 可以略去。其余微分的二阶系数为
$$
      \alpha(2\alpha-1)(D_\lambda^2+D_{-\lambda}^2)
                      +4\alpha^2 D_\lambda D_{-\lambda}.
$$
去掉不依赖 $\lambda$ 的项，等于
$2\alpha\lambda^2 (h')^2-4\alpha^2\lambda h''$。
用 $\lambda-\mu=ip$，$\lambda^2-\mu^2=-i\alpha p$ 和
$2(h')^2+4h''=8m^2/(k^2+m^2)^2$ 得 (4)。

若左边为零，右边按 $k$ 是连续的内部型，故对每个 $k\ne0$ 为零。令 $u=m^2$，在固定质量紧段上，
$$
  \lim_{k\to+\infty}
       k^4(K_\lambda+K_{-\lambda}-K_\mu-K_{-\mu})
                      =-i\alpha p\,[[K,u],u].
$$
确实共轭时 $\log(k^2/4)$ 的常数相消，$\log(1+u/k^2)=u/k^2+O(k^{-4})$。偶和消去全部一次项，二次项按两槽各自作乘法，任意固定阶导数下仍收敛。代回 (4)，除以 $-i\alpha^2 p$ 得 [横移稿 (7)](phase.md)，故有 (1)。

## 横移族的逼近数

假定 $P_X\not\equiv0$。按 (4) 的逆否，有固定 $v,w$ 使右端读数为非零常数 $d_0$。固定大间距 $q>1$，取 $R>q$，在 $[R,2R]$ 内选等距的 $y_j=R+jq$，$1\le j\le N_R=\lfloor R/q\rfloor$。压缩矩阵为
$$
              B_{ij}=\langle T_{y_i} v,G T_{y_j} w\rangle .
$$
两端的合成映射 $e_i\mapsto T_{y_i}v$ 和 $e_j\mapsto T_{y_j}w$ 的算子范数有与 $R,q$ 无关的上界，因为各 Gram 矩阵元关于 $|y_i-y_j|$ 充分次快降，按行列和即可。这里用 $k$ 是 Lebesgue 变量，质量只作紧段积分。

两端分别展开到二阶，每个条目共同提去模一因子 $(y_i y_j)^{2it}$。对角为 $d_0 y_i^{-2}+O(R^{-3})$，非对角满足
$$
           |B_{ij}|\le
               C R^{-2}(1+|y_i-y_j|)^{-2}+ C R^{-3}.
                                                                    \tag{5}
$$
说明为何一阶不损失 $R$。先按上节把左份 $U_\lambda$ 取伴随移槽，分别以 $y_i,y_j$ 展开，剩下 $k$ 上的相位 $e^{i(y_i-y_j)k}$。在一阶差中，$D$ 本身消去，只有 $\lambda-\mu$ 倍 $h'$ 的乘子，左右符号相反，故另有因子
$$
              |y_i^{-1}-y_j^{-1}|
                        \le |y_i-y_j|/R^2 .
$$
全部二阶项如 (4) 计算前一样可删去 $V$，包括含一份 $\Lambda^2$ 的项。删去后系数都是 $k$ 上的紧支光滑函数，因为外窗和 $N^\lambda$ 在质量紧段对 $k$ 的全部导数连续，内部长度型由固定半范数控制。分部积分三次即得 (5)。两端原有普通范数误差各为 $O(R^{-3})$，不需要此误差对横频差另有衰减。

非对角绝对行和及列和都至多 $C R^{-2}(q^{-2}+q^{-1})$。先取 $q$ 充分大，再取 $R$ 充分大，得最小奇异值至少 $|d_0|/(8R^2)$。因 $B$ 是 $G$ 经两个一致有界的合成映射压缩所得，$s_{N_R}(G)\ge c_{v,w}R^{-2}$。对每个大整数 $j$ 取 $R=qj$，并还原两端固定酉乘子，即得 (2)。因此即便只证明某个非零参数对上的压缩纤维在 Schatten 类 $\mathfrak S_{1/2}$ 中也足够，因为这时 $\sum_j s_j^{1/2}<\infty$。未证这份上盖。

以上手核快度与 $\log b$ 的两份相位、同一 $k$ 的两种标架、左右一阶系数的抵消及二阶低质量读数。反测所需测试在有限 $k$ 紧段，(4) 的 $k\to\infty$ 只用于选择该段，不与 $R\to\infty$ 交换。

[rest]: ../20261211-ising-c4-07-radial-comparison/global/angle.md
