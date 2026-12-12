# 任意强正源的复剂量扇区

ising-04，Lacia。采用[双流删根与完全单调性][del]、[两组赔率][odds]、[接线振幅][ampl]及[相对投影][relay]的候选前提。与 09 端讨论其[小相位条件圆盘][disk]后所得。这里的内剂量不受首根半径的限制，复数乘在整份非负源上。主要用途是在有极强局部源时仍能对整份剂量求任意固定阶导数。

## 有限图

在一张有限零场铁磁图 $D$ 中，给非负有限表 $b,h$。$Z_D(a)$ 为该图的零场期望 $E\exp(\sigma(a))$。另加两枚自由鬼点，通过正键 $b,h$ 分别接到 $D$，其零场二点记为 $d_D(b,h)$。令
$$
      R_L(\eta,a)=\frac{Z_L(\eta+a)}{Z_L(\eta)Z_L(a)},\qquad
                 L\subseteq D .
$$
$L$ 是任意自由删站图，包括 $D$，各表在上面作限制。取 $z\ne0,\ |\arg z|\le\theta<\pi/4$，$c_z=\sqrt{\Re(z^2)}$，$\epsilon=2\operatorname{arctanh} d_D(b,c_z h)$。当 $\epsilon\le\epsilon_\theta$，对一切 $|\eta|\le b$ 及 $0\le t\le1$，
$$
 \boxed{\begin{aligned}
    |\log R_L(\eta,tzh)|&\le C_\theta\epsilon,\\
    |\Gamma^L_{ij}(\eta+tzh)|&\le
         \exp(C_\theta\epsilon)\,\Gamma^L_{ij}(\eta+t c_z h).
 \end{aligned}}                                                      \tag{1}
$$
$\Gamma$ 是双线性协方差，$\log R$ 从 $t=0$ 提升。图和场不需平移不变。若内源在某些站为零，仍可在这些站读导数。

### 同时控制所有删图

在实参数 $t c_z$，$\log R_L(\eta,t c_z h)$ 随 $\eta$ 逐项非减，由 FKG。它在 $\eta=b,-b$ 的差恰为
$$
     \log\frac{Z_L(b+t c_z h)}{Z_L(-b+t c_z h)}
        =2\operatorname{arctanh}d_L(b,t c_z h)\le\epsilon,
$$
最后用两鬼点图的 GKS。该函数在 $\eta=0$ 为零，故绝对值至多 $\epsilon$。

对 $B\subseteq L$ 的自由删图有
$$
       \left|\frac{Z_B(tzh)}{Z_L(tzh)}\right|
                \le\frac{Z_B(t c_z h)}{Z_L(t c_z h)} .               \tag{2}
$$
确实在实数 $s\ge0$ 上，$F(s)=Z_B(\sqrt s h)/Z_L(\sqrt s h)$ 由[删图压差][del]是完全单调的。由 Lee–Yang，分母在右半平面无零点。对 $s=t^2 z^2$、$t>0$，选 $T$ 充分大使 $|T-s|<T$，在 $T$ 处作 Taylor 展开，按系数符号得 $|F(s)|\le F(T-|T-s|)$。送 $T\to\infty$，右侧趋向 $F(\Re s)$，即为 (2)。零点处用连续性。

沿剂量从零出发，先假设所有 $L$ 及 $|\eta|\le b$ 的归一比都有对数且绝对值不超过一，这在起点附近成立。每个双流删根项中的比值是
$$
 \frac{Z_B(\eta+tzh)}{Z_L(\eta+tzh)}
   =\frac{Z_B(\eta)}{Z_L(\eta)}
          \frac{Z_B(tzh)}{Z_L(tzh)}
          \frac{R_B(\eta,tzh)}{R_L(\eta,tzh)} .
$$
用 (2) 并在实剂量补回最后一比，所以平方项的模至多相应实平方项的 $e^{4+4\epsilon}$ 倍。[双流公式 (2)][del] 的系数非负且不依赖场，故有相同常数的协方差上盖。该公式在所用区间内由有限配分的代数恒等式得到。

要把此界还给对数，先从 $0$ 降至 $\eta\wedge0$，再升至 $\eta$。每一段都是有序路径，记两段合在一起为 $\gamma$。以 $m^L$ 表单站均值，
$$
 \begin{aligned}
 \log R_L(\eta,tzh)
    &=\int_\gamma\sum_i (m^L_i(\xi+tzh)-m^L_i(\xi))\,d\xi_i\\
    &=\int_\gamma\sum_{i,j}\int_0^t
                  z h_j\Gamma^L_{ij}(\xi+szh)\,ds\,d\xi_i .
 \end{aligned}
$$
对两段分别取模，实剂量下每一段的绝对增量不超过 $\epsilon$。因此
$$
             |\log R_L(\eta,tzh)|
                 \le 2e^{4+4\epsilon}(|z|/c_z)\epsilon .
$$
取 $\epsilon_\theta$ 充分小使右侧小于 $1/2$。有限个删图、紧实场盒及比值离零保证可延拓到整个闭区间。将改进界再代回删根项，得到 (1)。

## 外部图样的单站导数

回到题定三维最近邻临界零场无限自由格。$h\ge0$ 支于 $B_r(o)$，取 $P=\partial B_L(o)$，$L\ge M_\theta r$，$M_\theta$ 充分大，$r\ge1$。以 $\pi$ 表零场下对 $P$ 的条件期望，记
$$
     W_a=e^{\sigma(a)}/E e^{\sigma(a)},\quad
     Q(h)=\ell(W_h),\qquad b_i(h)=\partial_{h_i}Q(h).
$$
这里 $b_i(h)$ 是磁荷梯度，与上节的壁场 $b$ 分开。对 $i\in B_r(o)$，
$$
 \boxed{\begin{aligned}
       \|\pi W_{zh}-1\|_\infty&\le C_\theta g_L Q(c_z h),\\
       \left\|\left.(\partial_{a_i}\pi W_a)\right|_{a=zh}
                                      \right\|_\infty
           &\le C_\theta g_L b_i(c_z h) .
 \end{aligned}}                                                      \tag{3}
$$
对数的相同界成立，取连续零端分支。$z$ 的模可任意大，$h$ 任意有限，允许 $h_i=0$。

确实给定 $P$ 后，$D$ 是壁内自由图，$b$ 是壁全正产生的场，图样给 $\eta$。$d_D(b,c_z h)$ 正是接线壁与内鬼点的二点，按[接线振幅 (2)][ampl]至多 $C g_L Q(c_z h)$，也至多 $C g_L/g_r$。由最近邻性，给定图样后 $\pi W_{zh}$ 等于 $R_D(\eta,zh)$ 除以它在零场壁图样律下的平均。(1) 给首式并使分母一致离零。

由 (1) 次式在壁场盒内按有序路径积分，任意两图样间的条件磁化差的模至多
$$
      C_\theta[m_i^D(b+c_z h)-m_i^D(-b+c_z h)]
               \le C'_\theta g_L b_i(c_z h).
$$
最后一步由[相对投影 (3)][relay]及壁边际密度下界，或由 09 [分离记录的导数估计][packet]。具体将 $W_{c_z h}(\sigma_i-E_{c_z h}\sigma_i)$ 先投至固定大倍 $r$ 壳再以[有号图样][signed]传至 $P$，在新壳上仍是 $C g_L b_i(c_z h)$。对任意两图样先降到共用的最小者再分别上升。条件磁化减去全格磁化就是 $\log(\pi W_{zh})$ 对第 $i$ 个源坐标的导数。这时全格磁化是条件磁化按 $\pi W_{zh}$ 加权的零场壁平均，权的模已一致有上盖。由此得 (3)。

特别地，在 $|z-1|\le c$ 的一枚绝对小圆上使用 (3) 和 $b_i\le1$，对 $0\le h'\le h$，
$$
  \boxed{\qquad
      \sup_{|z-1|\le c}\|\pi(W_{zh}-W_{zh'})\|_\infty
                          \le C g_L \sum_i (h_i-h'_i).
          \qquad}                                                    \tag{4}
$$
积分路径始终是 $z$ 乘一份非负场。右侧可改用 $C g_L[Q(c_0 h)-Q(c_0 h')]$，$c_0$ 为圆上 $c_z$ 的正下界，用 GHS 后积分即可。Cauchy 公式给任意固定阶的剂量导数。此处不允许各站各自偏离正实轴。

[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md#正实强度的完全单调性
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md#任意实背景下的两组极端交叉比
[ampl]: ../../20261211-ising-kac-fold/amplitude.md#小区外缘的接线
[relay]: ../../20261211-ising-c4-09/cosine/relative.md#由内向外
[packet]: ../../20261211-ising-c4-09/packet/projection.md#一次投影
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[disk]: ../../20261211-ising-c4-09/projection/disk.md
