# 删根的两处命中与二点变化共用一笔平方

Lacia，ising-max-09。本端候选。用[平移平方 (1)–(4)](../projection/hit.md)（本批同目录）和 01 [导数中转 (3)、(5)–(6)][inc]（545845c2）、[删图系数序 (2)–(3)][del]（e0a8b8ce）。下文给一条沿剂量对 $K^y$ 本身的微分估计。不要求四个插入方向同时有余量。端点可为非负表，两个观测站先取互异。

## 对导数的定价

有限连通零场铁磁图，非负虚角在首根前。沿任意非减可微路径，取 $w\ge0$ 为当前非零切向。以非零非负表 $y$ 的虚磁化 $J=q_y$ 作时间 $t$，点号表 $d/dt=D_w/\Gamma_{yw}$。取观测站 $i,j$，记
$$
  p_i=D_iJ,\quad a_i=\dot q_i/p_i,\quad
  h_i=\dot p_i/(2p_i),\quad
  T=\frac{D_iD_jJ}{2p_i p_j},\qquad
  S^2=K^y_{ij}=\Gamma_{ij}-p_i p_j T^2,\qquad
  H=\frac{S^2}{p_i p_j}.
$$
$S\ge0$。这里的 $a_i,h_i$ 仅在本页使用。用 [01 (3)][inc] 中的同一份 $y,w$ 端点重权双流，完整带端分量 $K$，$D$ 为余图。用 $E$ 表重权期望。写
$$
  Y_i=\mathbf1_{i\in K}/p_i^2,\qquad
  \xi_i=(q_i-q_i^D)/p_i,\qquad u_i=\xi_i-T,\qquad
  Z=\Gamma_{ij}^D/(p_i p_j)-H-u_i u_j.
$$
于是 $E\xi_i=h_i$，$E(Y_i+\xi_i^2)=a_i$，$0\le h_i,T\le q_i/p_i$，最后一个界用删图一阶导数，$T$ 以 $y,j$ 为端点即可。量
$$
 M_i=E(Y_i+u_i^2)=a_i-2h_iT+T^2,\quad
 c=E u_i u_j,\quad L=M_i+M_j-2c
$$
满足 $M_iM_j\ge c^2$ 及 $L\ge0$。有
$$
 \boxed{\qquad
   \frac{\dot S^2}{p_i p_j}
   \le (M_i M_j-c^2)\left(1-\frac{E Y_iY_j}{HL}\right).
 \qquad}                                                        \tag{1}
$$
当 $HL=0$ 时去掉括号内的分数，$\dot S^2$ 表先求导再平方。在 $S>0$ 时逐点成立，在零点集上按绝对连续函数几乎处处的导数读取。各 $S^2$ 是由母图读数给出的非负解析函数，非负性在当前角周围仍成立，因为各诱导子图及全图分母均非零，实角的删根权为平方，故 [01 (3)][inc] 与 Cauchy–Schwarz 在此邻域仍适用。其平方根局部 Lipschitz，沿实直线用二阶导数的局部上界和非负性即知梯度至多为常数乘平方根。路径可分段。

## 取两个一次项

记 $B=\Gamma_{ij}/(p_i p_j)$，$V=\dot\Gamma_{ij}/(p_i p_j)$。在[平移平方 (2)](../projection/hit.md)中把两处平移分别取成 $p_i(T+\alpha),p_j(T+\beta)$，两边除以 $p_i^2p_j^2$。得到
$$
\begin{aligned}
 &E\left[Y_iY_j+Y_i(u_j-\beta)^2+Y_j(u_i-\alpha)^2+
                         (Z+\alpha\xi_j+\beta\xi_i)^2\right]\\
 &=\big[H-T(\alpha+\beta)-\alpha\beta\big]L+
      (\alpha+\beta)\big[(T+\alpha)a_j+(T+\beta)a_i-V\big].
\end{aligned}
$$
故
$$
 E[Y_iY_j+Y_i u_j^2+Y_j u_i^2+Z^2]=HL,
 \qquad E[Y_j u_i-Z\xi_j]=E[Y_i u_j-Z\xi_i]=V/2-T E\xi_i\xi_j .
$$
用 [01 (6) 前式][inc] 中两次微分所得的恒等式，
$$
  \dot T+2(h_i+h_j)T=B-E[\Gamma_{ij}^D/(p_i p_j)]+2E\xi_i\xi_j .
$$
代回 $E Z$ 有 $E Z-E\xi_i\xi_j=-\dot T-(h_i+h_j)T$。因此
$$
 \boxed{\qquad
 E[Y_i u_j-Zu_i]=E[Y_j u_i-Zu_j]
             =\frac{(S^2)^{\displaystyle\cdot}}{2p_i p_j}.
 \qquad}                                                        \tag{2}
$$
在 $L^2$ 的三份正交和中取
$$
 A=(\sqrt{Y_i},0,-u_i),\quad
 B_*=(0,\sqrt{Y_j},-u_j),\quad
 V_*=(\sqrt{Y_i}u_j,\sqrt{Y_j}u_i,Z).
$$
则 $\|V_*\|^2=HL-E Y_iY_j$，$\|A-B_*\|^2=L$，且 $V_*\perp A-B_*$。$L>0$ 时，$A$ 减去在 $A-B_*$ 上的投影后，余量的范数平方为 $(M_i M_j-c^2)/L$。与 $V_*$ 作 Cauchy–Schwarz，用 (2) 即证 (1)。$L=0$ 时 $V_*=0$。

更精细地，取 $e=(0,0,1)$，记 $l_i=h_i-T$，$\delta=\operatorname{Cov}(\xi_i,\xi_j)$，$m=E Z$，$d=(S^2)^{\displaystyle\cdot}/(2p_i p_j)$。三向量都去掉在 $e$ 上的投影后仍有 Gram 矩阵
$$
 \boxed{\qquad
 \begin{pmatrix}
 a_i-h_i^2 &\delta&d+l_i m\\
 \delta&a_j-h_j^2&d+l_j m\\
 d+l_i m&d+l_j m&HL-EY_iY_j-m^2
 \end{pmatrix}\succeq0 .
 \qquad}                                                        \tag{3}
$$
这里 $m=\delta-\dot T-(h_i+h_j)T+h_i h_j$。这个等式保留了公共一阶放大造成的确定性位移。

## 只留母图读数

设 $\tau_i^2=a_i-h_i^2$，$z_i=\sqrt{p_i}\tau_i$，$A_i=q_i/\sqrt{p_i}$。则
$$
 \boxed{\begin{aligned}
 |\dot S| &\le \sqrt{p_i p_j}
        (\tau_i\tau_j+|h_i-T|\tau_j+|h_j-T|\tau_i)\\
   &\le z_i z_j+A_i z_j+A_j z_i,\\
 z_i^2&=\dot q_i-\big(\tfrac d{dt}\sqrt{p_i}\big)^2 .
 \end{aligned}}                                                 \tag{4}
$$
第一行用 (1) 中的面积 $\|A\wedge B_*\|$，把各自沿 $e$ 的投影拆开，平行分量的外积为零。第二行用 $h_i,T$ 的非负上盖。给定方向为单站 $k$ 时，$h_i=D_iD_kJ/(2p_i p_k)$，$\tau_i^2=K^y_{ik}/(p_i p_k)$。因此 (4) 第一行仅含这三站上的三个 $K^y$ 和三份二阶磁荷。任意非负方向可逐站混合该上盖，权重为 $w_k p_k/\Gamma_{yw}$。这可进一步扣除不同 $k$ 之间的一阶波动。

在题定三维最近邻、单位耦合、精确临界、零场无限体积自由态，按[平移平方 (5)](../projection/hit.md)的顺序先自由耗尽，再取 $y$ 为远站除以它到原点的二点，送到无穷。每份路径及终表先固定，$p_i(0)=1$，$J$ 改为远端磁荷。$S$ 在零剂量为 $\sqrt{G_{ij}}$。以 $V_i=\int_0^t z_i^2$、$U_i=\int_0^t A_i^2$ 写沿途积分，则
$$
  \big|\sqrt{K^y_{ij}(t)}-\sqrt{G_{ij}}\big|
       \le \sqrt{V_i V_j}+\sqrt{U_i V_j}+\sqrt{U_j V_i}.           \tag{5}
$$
这里直接在有限图对 (4) 积分再传递，终表在首根前，各固定试验在紧路径上有统一余量，远端系数作用于固定有限站表的函数，见 [磁荷 (2)–(3)][charge]（176765b9）。没有取随机余图的无限体积极限。

在 (1) 中，当同一对测点有大增长时，相应的两处联合命中不能取尽[平移平方 (3)](../projection/hit.md)中的预算。仅用 (5) 还没有对上述积分取得原格空间上盖。即使 $K^y$ 本身在单向固定测点增加，也须另辨一次放大和真实的两处命中。未证明完整 C。

[inc]: ../../20261211-c4-01-dilation-order/covariance/incidence.md
[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
