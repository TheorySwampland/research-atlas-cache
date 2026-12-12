# 任意非负实场的局部磁化与各环带磁荷

本端 ising-c4-09。临界三维最近邻、单位耦合、零场无限体积自由态。引用 [t13w 原格三次容量](../20261211-scale-rigidity/capacity/energy.md)、[全尺度滑动幂](../20261211-tangent-uniqueness/rigidity/upper.md) 和 [完整缓冲中转估计 (4)](../20261211-tangent-uniqueness/harnack/extension.md) 的候选输入。新增部分给全形状双向比较，常数不随剂量、支撑及场单位变。

## 原格公式

对非负有限支撑外场 $h$，以 $Q(h)$ 表远端磁荷、$m_h(x)$ 表近端磁化。设
$$
  B_j(x)=\{y:2^j\le 1\vee\|x-y\|_\infty<2^{j+1}\},\quad
  h_j=h{\bf1}_{B_j(x)},\quad q_j=G(2^j e_1),\quad g_j=\sqrt{q_j},
       \qquad j\ge0 .
$$
则
$$
           \boxed{\displaystyle m_h(x)\asymp
                           \sum_{j\ge0} q_j Q(h_j) .}              \tag{1}
$$
任意非负场的单调截断以及硬钉也可取极限。

由 GHS，$m_h\le\sum m_{h_j}$。当 $j\ge1$，将 $h_j$ 接到一枚自由鬼点 $a$，完整缓冲取中心 $x$ 附近半径 $c2^j$ 的盒，另取一枚极远的站 $z$。中转估计给
$$
            m_{h_j}(x)G(x-z)\le C q_j m_{h_j}(z).
$$
这里加鬼图的零场 $x,z$ 二点由 GKS 下盖为原二点。送 $z$ 到无穷远，得上盖。有限个小半径直接用 GKS，其中 $q_j$ 与一可比。这一单层步骤同 [t13w 合并稿 (4) 前](../20261211-scale-rigidity/capacity/loss.md)。

下盖用三点直径能量。由容量式，每层有 $0\le\nu_j\le h_j$ 使
$$
        a_j=|\nu_j|\asymp Q(h_j),\qquad
        \mathcal E(\nu_j)\le a_j,\qquad
        a_j\le C/g_j .
$$
末项由全层内三点直径至多 $2^{j+2}$。$\mathcal E$ 的核为直径处的轴向二点，三点重合时取一。置 $\nu=\sum\nu_j$，$L=\sum q_j a_j$。由正实部表示，$m_{t\nu}(x)$ 为 $t/(1+\lambda t^2)$ 的非负混合，故对 $t>0$
$$
  m_{t\nu}(x)\ge t\langle G(x,\cdot),\nu\rangle
                +\frac{t^3}{6}\kappa_4(\sigma_x,\sigma(\nu),
                                                \sigma(\nu),\sigma(\nu)).
                                                                    \tag{2}
$$
可先在有限图上用 [t13t 表示 (2)](../20261211-conformal-locality/choice/magnetic/odd.md) 的单站版本，再按自由耗尽传两系数及实磁化。首项系数与 $L$ 可比。

证明四阶绝对值至多 $CL$。四点换源给 $-\kappa_4(x,y,z,w)$ 不超过任何一组二点配对积的二倍。三枚源站分别在第 $i\le j\le k$ 层，按至多六种顺序计。

* 若 $k=i$，把直径对作为一对，剩余点与 $x$ 配对，故贡献至多 $C q_j\mathcal E(\nu_j)\le C q_j a_j$。
* 若 $k-i\ge2$，把最内和最外两点配对，代价至多 $C q_k$，另一点与 $x$ 配对，代价至多 $C q_j$。总贡献至多
  $$
       C\sum_j q_j a_j
               \left(\sum_{i\le j}a_i\right)
               \left(\sum_{k\ge j}q_k a_k\right)\le C L.            \tag{3}
  $$
  两括号分别至多 $C/g_j,Cg_j$，由滑动幂。
* 若 $k-i=1$，分隔带可能只差一步，须保留直径。三点的贡献先由 $C q_i\mathcal E(\nu_i+\nu_{i+1})$ 上盖。由 [三次能量的网格式 (2)](../20261211-scale-rigidity/capacity/dual.md)，对非负测度有 $\mathcal E(\mu+\omega)\le C(\mathcal E(\mu)+\mathcal E(\omega))$，因为每个盒上 $(a+b)^3\le4(a^3+b^3)$。格点从单站层开始，同样成立。故本项求和亦至多 $C L$。

在 (2) 中取固定小的 $0<t<1$，由 FKG 有 $m_h(x)\ge m_{t\nu}(x)\ge cL$，证毕。

## 实际切线

沿取得切线 $X$ 的原格列，以 $u_s$ 为格胞磁单位。令 $h$ 为非负光滑紧支实场，$m^X_h$ 表 $f\mapsto E_h X(f)$ 的密度，实场读数由指数倾斜定义。在连续最大范数环带
$$
       A_j(x)=\{y:2^j\le\|x-y\|_\infty<2^{j+1}\},\quad j\in\mathbb Z
$$
上，记 $Q_X$ 为同一单位的远端磁荷，$K_X(r)$ 为径向二点。则对几乎处处 $x$
$$
      \boxed{\displaystyle
         m^X_h(x)\asymp\sum_{j\in\mathbb Z} K_X(2^j)
                              Q_X(h{\bf1}_{A_j(x)}) .}             \tag{4}
$$
对 $x$ 在场支撑外也可用连续代表。此处只需 (4) 作为积分比较。

说明传递。对实际格胞源 $u_s\int_{\text{胞}} h$，将 (1) 的环带起点改为 $s2^j$，取降至 $[1,2)$ 时为最小一层并包括中心。两套网格中一层至多与另一套固定数目的相邻层相交。由磁荷单调及 GHS 次可加、二点倍增，和式双向可比。左边另乘 $u_s$ 后用光滑紧支非负 $f$ 积分，右边的核和磁荷因子分别为 $u_s^2 q$ 及 $Q/u_s$。每个固定层分别由分离二点收敛和 [连续传递](../20261211-scale-rigidity/capacity/continuum.md) 收敛，后者允许环带指示函数，由边界零体积、均方逼近、Wick 和局部磁泛函界即可。固定外盒上充分大的 $j$ 项为零，小半径项由 $Q(w)\le |w|$ 和滑动幂至多 $C_{h,X} (2^j)^{3-2b}$，$b<3/4$，最小层同样可略。故积分版成立。绝对连续性也可从 $m_h^X\le K_X*h$ 读出。

## 精确的尺度依赖，容许常数倍

对两个实际切线的任意正常数倍 $X,Y$，写 $g_Z(r)=\sqrt{K_Z(r)}$。令 $t>0$，记
$$
     A(t)=\sup_{h,f}\frac{E_h^X X(f)}{E_{t h}^Y Y(f)},\qquad
     H(t)=\sup_{r>0}\frac{K_X(r)}{K_Y(r)}
               \max\left\{\frac1t,\sup_{0<s\le r}\frac{g_Y(s)}{g_X(s)}\right\}.
$$
两窗均取非负非零光滑紧支，位置可独立选。则
$$
                         A(t)\asymp H(t).                          \tag{5}
$$

对 $A_j(x)$ 内的源，取 $r=2^j$。三点直径至多 $C r$。按 [连续三次容量 (1)](../20261211-scale-rigidity/capacity/continuum.md)，把 $X$ 上每个可行子测度除以 $\max(t^{-1},\sup_{s\le Cr}g_Y(s)/g_X(s))$ 后，在 $Y$ 上 $t$ 倍源处可行。再用 (4) 逐层比较，$C r$ 可由固定倍缩放吸收，得 $A(t)\le C H(t)$。正窗磁化严格正也可由 (4) 和容量下界直接得到。

反向，先用极弱小窗和距离 $r$ 的观测窗给出 $t^{-1}K_X(r)/K_Y(r)$。再给 $s\le r$，在距观测中心 $r$ 处取半径 $s/16$ 的固定形状正平台窗，观测窗半径也至多 $r/16$。所有距离与 $r$ 可比。按 (4) 和单调次可加，局部磁化与 $K_Z(r)$ 乘整枚输入的磁荷可比。将场强送到无穷，两边磁荷分别与 $1/g_Z(s)$ 可比，见[正平台 (4)](../20261211-scale-rigidity/capacity/continuum.md)。所以得到另一项下界。此证允许两边同为无穷。

与 [首根 (2)](limit.md) 相比，(5) 还保留内尺度 $s$ 与外尺度 $r$ 的先后顺序。没有给出常数一或正窗共同极值。
