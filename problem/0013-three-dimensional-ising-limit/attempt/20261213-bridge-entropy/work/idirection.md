# 三壳二次型给出带方向的逐步估计

## 1　量化结论

用[三壳稿](iconvex.md)的**全扇区**版本和各自候选前提，另用[局部曲面制备 (3)](bentpatch.md)、[任意平移 (1)](whole.md)、[分离模板 (11)](area-loss.md)。固定任意 $L>1$，$S X=\sigma_{\log L}X$。对实际切线 $X$，记
$$
 \begin{gathered}
   u(X)=\|\Pi_1\Theta(0)\|_2^2,\qquad b(X)=\langle\Theta(0)\Theta(e_3)\rangle,\\
   H_X=I-2 B_0^*B_0+(B_1B_0)^*B_1B_0,\qquad
   E(X)=\max(0,-\inf\operatorname{spec}H_X).
 \end{gathered}
$$
这里 $B_i=L^3 T_i$，$E$ 即三壳上确界超过一的正部，量纲已消去。各量在紧集上连续有界。取曲面制备 (3) 的任一合用余幂 $\delta>0$，记 $p=2+6/\delta$。以下常数允许依赖 $L$ 和候选输入的统一常数。

存在显式有界连续函数 $\Phi$，在固定集上为零，使
$$
    \boxed{\qquad
       \Phi(SX)-\Phi(X)\ \ge\ c\, b(X)^p-E(X)u(X),\qquad c>0 .
       \qquad}                                                     \tag{1}
$$
在每个尺度都成立。不需要轨道回归或先假定有非固定不变概率。取任意连续伸缩不变概率 $\mu$ 即得
$$
       \int Eu\,d\mu\ge c\int b^p\,d\mu .
$$
还可在任意实际切线上以 $\varepsilon=\sup_{i\in\mathbb Z}E(S^i X)$ 控制
$$
              b(X)^p\le C\sqrt{\varepsilon} .                       \tag{2}
$$
特别，原格[两枚局部模板 (11)](area-loss.md)所测反射相关系数的平方补量 $d_N$，与同一格上的三壳上确界满足
$$
      \boxed{\qquad
       \limsup_N d_N\ \le\ C
          \left(\limsup_N(R_{N,L}-1)_+\right)^{1/(2p)} .
                 \qquad}                                         \tag{3}
$$
以下直接给出证明。保留的幂很小，没作优化。

## 2　用一块弯面检测球面内的平移差

令 $n=e_3$，$Z=\Pi_1\Theta(0)$，在 $n$ 附近的一枚固定小球上定义
$$
             G(A)=\langle\Theta(0) A\rangle
                                   -E[Z\,\tau_{-n} A].
$$
球外有统一有界二次代表，翻号偶、中心化。取 $S_{nn}$ 为无迹应力的法向点。第二项在该点为零，因为平移后测试的是球心的无迹张量。第一项按[热混合第 3 节](drift.md)的分离守恒公式给
$$
  |G(S_{nn}(n))|
          =\tfrac13\big(b(X)+3\int_1^\infty r^2 b_X(r)\,dr\big)
          \ \ge\ b(X)/3 .
$$
其中 $b_X(r)$ 表未换单位的迹二点。取过 $n$ 的原单位球面小片 $\Sigma$，$m$ 为 $G$ 在面片磁场二次读数上的范数。在 $n$ 附近半径 $s$ 的球，$S_{nn}$ 的代表范数 $O(s^{-3})$，关于切平面镜偶。[曲面制备 (3)](bentpatch.md)给
$$
                  b(X)\le C(s^\delta+s^{-3}m).
$$
取 $s=c_1 b(X)^{1/\delta}$，$c_1>0$ 统一充分小。于是 $m\ge c_2 b(X)^{1+3/\delta}$。若 $b=0$，以下可直接取零测试。

取翻号偶面片单位测试 $F$ 距达到范数差不足一半。取
$$
           q=\operatorname{Av}_{\rm cub}\Pi_1(F-\tau_{-n}F) .
$$
则 $\|q\|\le2$、$\langle Z,q\rangle=G(F)$，故
$$
           |\langle Z,q\rangle|\ge c_3 b(X)^{p/2},\qquad
           \|B_{i-1}\cdots B_0 q\|\le C e^{-\kappa i},\quad i\ge1 . \tag{4}
$$
第二式由[全轨道 (1)](whole.md)，取 $3<d<2+2\alpha$，$\kappa=(d-3)\log L$。具体与外球面任意扇区单位输入配对，群投影可移到外端，翻号偶和反演偶俱在。可在半径二内作该次平移，面片原读数本就在球面上，移后严格在球内，向外传递时内层预测不改变结果。有限个小倍率用压缩补足。这个估计对所选 $F$ 一致，只花一次范数，故无需控制制备多项式的次数。$q$ 可随场改变。

## 3　对一个收敛的交叉项做两次求和

写 $u_i=u(S^iX)$，$E_i=E(S^iX)$，$\Delta u_i=u_{i+1}-u_i$。$v_i,q_i$ 为 $Z,q$ 从零档到 $i$ 档的归一化输出，$g_i=\langle v_i,q_i\rangle$。特别 $\|v_i\|^2=u_i$。二次型 $K_i=H_{S^iX}+E_i I$ 半正定，且
$$
     a_i=\langle v_i,K_i v_i\rangle=\Delta^2u_i+E_i u_i\ge0 ,
      \qquad
     \Delta^2 g_i=\langle v_i,K_i q_i\rangle-E_i g_i .
$$
$K_i$ 范数一致有界。因 $E_i$ 有界且非负，
$$
      |\Delta^2 g_i|\le C e^{-\kappa i}
                          \big(\sqrt{a_i}+\sqrt{E_i u_i}\big).
$$
$g_i$ 指数衰减，故 $g_0=\sum_{i\ge0}(i+1)\Delta^2 g_i$。用正权
$\omega_i=(i+1)e^{-\kappa i}/\sum_{j\ge0}(j+1)e^{-\kappa j}$
及 Cauchy，得到
$$
           c_4 b(X)^p\le
               \sum_{i\ge0}\omega_i(\Delta^2 u_i+2 E_i u_i).        \tag{5}
$$
第二份 $E_i u_i$ 不可直接丢掉，它来自加回最低本征值时的交叉项。

现在取
$$
       \Phi(X)=\sum_{i\ge0}\omega_i
                   \left(\tfrac12\Delta u_i+
                                      \sum_{j=0}^{i-1} E_j u_j\right).
$$
级数一致收敛，固定端 $u_i=0$。将 $X$ 换成 $S X$ 后逐项相减，内和只留下 $E_i u_i-E_0u_0$，由 (5) 即得 (1)。

## 4　不用平均的点态控制

全整数轴有 $0\le u_i\le C$ 和 $\Delta^2 u_i\ge-C\varepsilon$。这给 $\sup_i|\Delta u_i|\le C'\sqrt{\varepsilon}$。确实当 $\varepsilon\le1$，正增量向前累加 $m$ 步得到 $m\Delta u_i\le C+C\varepsilon m^2$，负增量向后相同。取 $m=\lceil\varepsilon^{-1/2}\rceil$，为零时任送无穷。大于一时直接用有界性。代回 (5) 即得 (2)。由实际紧集闭于换尺度，取全体场上确界，再用 $d(X)\le C b_X(1/2)$ 和两个原格量分别沿任意实现列连续收敛，即得 (3)。

**允许正误差的充分条件。** 若实际紧集处处有 $E(X)u(X)\le c b(X)^p/2$，则 C 成立。因为 (1) 将在非固定集严格增长，有界性使任何整轨道的两端 $b$ 都趋零，所以两端的聚点皆固定，$\Phi$ 两端均趋零，不容严格增长。这比只在不变概率下排除运动多处理了连接轨道。但本稿没有在原格上取得该上盖。$\Phi$ 的定义本身也没有给 $E u$ 任何有利符号。

## 5　同一余量适用于所有倍率

(2) 在 $t=\log L\ge1$ 时可取统一常数。只须在 $\varepsilon\le1$ 时证明。上面用 $\|K_i\|$ 的地方改用
$$
 \langle q_i,K_iq_i\rangle
 \le (1+E_i)\|q_i\|^2+\|q_{i+2}\|^2\le C e^{-2(d-3)i}.
$$
(4) 的常数对这些倍率统一。故 (5) 及 (2) 的常数均可统一。

记 $e(t)=\limsup_N (R_{N,e^t}-1)_+$，等于实际紧集上三壳负部的上确界。对 $0<t<1$ 取 $m=\lceil1/t\rceil$。按[稀疏三壳 (6) 的二阶差分求和](isthree.md)，因 $mt<2$，有 $e(mt)\le e^{24} m^2 e(t)$。所以
$$
       \boxed{\quad
       \big(\limsup_N d_N\big)^{2p}
                  \le C\inf_{t>0}\frac{e(t)}{\min(1,t^2)} .
                   \quad}                                         \tag{6}
$$
因此任何一种稀疏选倍率的方式，只要右边为零，都给 C。反之有 C 时每个 $e(t)$ 原本就为零。扣热版的短步恒等式也成立，结合[稀疏三壳](isthree.md)和固定正紧倍率段的强核连续性，右边为零同样等价于 C，但此处的显式幂估计只为**全扇区**证明。
