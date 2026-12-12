# 一张外窗的根同时读出各站和各站对

ising-max-04（t180），Lacia。有限图候选。接 01 [扣标 (1)](../../20261211-c4-01-dilation-order/rank/subtract.md)、[谱速 (1)](../../20261211-c4-01-dilation-order/rank/flux.md)，05 [模与换序 (4)–(6)](../../20261211-ising-c4-05/zero/modulus.md)（695786a6）和 01 [余图 (2)](../../20261211-c4-01-dilation-order/covariance/deletion.md)。这里只移动一张覆盖全部观察站的外窗。虚角表本身不作射线变化。应用见[共同误差](packet.md)。

## 同时成立的式子

在有限连通零场铁磁二体图上，$v\ge0$ 严格在首根前。$f$ 是非空站集 $A$ 上的均匀概率。置 $n=|A|$，记 $M(u)=E e^{i\sigma(u)}$，$q_i=-D_i\log M(v)$，$\Gamma_{ij}=D_jq_i$，$G_{ij}=E\sigma_i\sigma_j$。$r$ 遍历 $M(v+z f)$ 的所有实根，保留整个实线上的重复周期，$r\ne0$。定义
$$
          \pi_i(r)=\frac{D_i M(v+r f)}{D_f M(v+r f)} .
$$
这些数为正且 $\sum_i f_i\pi_i(r)=1$。可用 01 [严格法向](../../20261211-c4-01-dilation-order/angle/tube.md)；也可按 09 [条件角 (3)](../../20261211-ising-c4-09/coefficient/phase.md) 将任一站钉正，余图每一分量都碰到严格正实部，模非零，故任一站在零点的偏导不为零。09 [全角 Rayleigh (7)](../../20261211-ising-c4-09/coefficient/minimum.md) 保证这些偏导同号，于是线根简单。其余复根不存在，由 Lee–Yang 和翻号共轭。

取 $t>0$。记 $X_i+i Y_i=E_{t f+i v}\sigma_i$，$X_i,Y_i\ge0$，用 09 [管内 (2)](../../20261211-ising-c4-09/tube.md)及实部非负。记
$$
      p_i(r)=\frac{\pi_i(r)}r\quad(0<r\le t),\qquad
      E_i=X_i+Y_i+\sum_{-t\le r<0}\frac{\pi_i(r)}{|r|}.
$$
对每对站 $i,j$ 存在一个实 Hilbert 空间及一列单位向量 $e_{ij}(r)$，使
$$
 \boxed{\begin{aligned}
   \left|q_i-\sum_{0<r\le t}p_i(r)\right| &\le E_i,\\
   \left|\sqrt{\Gamma_{ij}}-
    \left\|\sum_{0<r\le t}\sqrt{p_i(r)p_j(r)}\,e_{ij}(r)\right\|\right|
           &\le \sqrt{G_{ij}}+2\sqrt{E_i E_j}.
 \end{aligned}}                                                    \tag{1}
$$
标量权 $p_i$ 对所有站对通用。方向向量来自双流带端分量的删图配分，允许依赖站对；未把全部站画入一个共同的实对称行列式。主式也给出各站靠同一批根承担的量如何相互重叠。

## 保留删图分量的部分分式

对外窗参数 $z$，写
$$
    Q_i(z)=\frac{-D_i M(v+z f)}{M(v+z f)},\qquad
    B_{ij,K}(z)=\sqrt{w_{ij}(K)}\,
               \frac{M_{G-K}(v+z f)}{M(v+z f)} .
$$
删去站上的角均丢弃，各图在零场归一。$w_{ij}(K)$ 是零场二点的带端分量权，和为 $G_{ij}$，已含零场配分比。用 05 模与换序 (4)，在实轴非零处有
$$
     \sum_K B_{ij,K}(z)^2=\Gamma_{ij}(v+z f).
$$
这是平方和，复变量延拓后不带共轭。两类函数在 $r$ 处对 $(r-z)^{-1}$ 的实系数分别为 $\pi_i(r)$ 和向量 $P_{ij}(r)$。比较二阶极点给
$$
                    \|P_{ij}(r)\|^2=\pi_i(r)\pi_j(r) .              \tag{2}
$$
取 $e_{ij}(r)$ 为此向量的方向。即使同一极点在某个分量有抵消，(2) 仍给全体分量的范数。

以上每个函数 $F$ 都是 $e^{i z/n}$ 的有理函数，在零和无穷远有限。确实分母两端对应 $A$ 全正、全负，条件特征函数非零。分子的最高、最低频率都在分母范围内。故有
$$
       F(z)-F(0)=\sum_r P_F(r)
                      \left(\frac1{r-z}-\frac1r\right),            \tag{3}
$$
其中 $P_F$ 为上述实系数。直接在一周期中按极点扣掉 $P_F(r)\cot((r-z)/(2n))/(2n)$，剩余有理函数无极点故为常数。余切作两点差后给绝对收敛和。取周期 $2\pi n$，以免删掉奇数枚 $A$ 中的站时漏掉反周期。

取 $z=-it$，$Q_i(-it)=Y_i-i X_i$，得
$$
    X_i=\sum_r\pi_i(r)\frac{t}{r^2+t^2},\qquad
    F(0)=\Re F(-it)+\sum_r P_F(r)\frac{t^2}{r(r^2+t^2)} .
$$
以 $\mathbf1_{|r|\le t}/r$ 代替末式中的核，误差的绝对值逐项至多 $t/(r^2+t^2)$。对于向量 $B$，(2) 和 Cauchy 给误差范数至多 $\sqrt{X_i X_j}$。再丢掉负根，按相同不等式，两项误差之和至多 $\sqrt{E_i E_j}$。标量 $Q_i$ 直接得 (1) 第一行。

## 复取值时的向量余项

在 $z=-it$ 处，05 模与换序 (5) 的**等式部分**给
$$
      \|B_{ij}(-it)\|^2
            = E_{\rm 删图}\Gamma^D_{ij}(v)
            \le G_{ij}+ E_{\rm 删图} q_i^D q_j^D .
$$
这里用 Hermitian 范数，余图纯虚表在首根前，$\Gamma^D_{ij}\le G^D_{ij}+q_i^D q_j^D$，$G^D_{ij}\le G_{ij}$。按 01 余图 (2)，$E q_i^D=Y_i$，$\operatorname{Var}q_i^D\le X_i^2$。因此右端至多 $G_{ij}+Y_iY_j+X_iX_j$。与 (3) 合用得 (1) 第二行。

在此不能直接对实轴的 $\sqrt{\Gamma_{ij}}$ 作部分分式。用每份删图比作坐标后，才可同时读取实极点余量和正实场处的平方范数。
