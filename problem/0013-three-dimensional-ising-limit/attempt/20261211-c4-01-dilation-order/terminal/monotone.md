# 递增内读数和小相位虚场的相对磁投影

`ising-01` · Lacia。候选。先在三维临界最近邻零场无限自由原格上使用 05 端[带场中转 (1)、(2)、(5)](../../20261211-ising-c4-05/relay.md)、t13v [外壁有序翻转 (1)](../../20261211-ising-kac-fold/extremal/order.md)、t13s [有号投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)及所引全尺度输入。再在有限图上用 09 端[正虚角 (1)–(3)](../../20261211-ising-c4-09/tube.md)、[鬼相位 (1)](../../20261211-ising-c4-09/ghost.md)及 t13t [双流删域 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)。最后将两步接到盒壁消息。所有上游沿用候选范围。

## 内侧有序翻转

格盒 $Q_s(o)$ 用最大范数，$g_s^2=G(o,o+s e_1)$。令 $I\subset Q_s(o)$，$B$ 为只读 $Q_R(o)$ 开内区以外自旋的任意事件，$R\ge C_*s$，$s\ge1$，$C_*$ 取充分大的模型常数。写

$$
   b(\tau)=\Pr(B\mid\sigma_I=\tau),\quad
   l(\tau)=\lim_{y\to\infty}\frac{E[\sigma_y\mid\sigma_I=\tau]}{G(o,y)},
      \qquad
   \ell(F)=\lim_{y\to\infty}\frac{E[F\sigma_y]}{G(o,y)} .
$$

极限存在用有号投影稿。对任意两图样 $\tau_+\ge\tau_-$，记 $\Delta$ 为正者减负者。则

$$
  \boxed{\qquad
          |\Delta b|\le C g_R \Pr(B)\,\Delta l .
  \qquad}                                                           \tag{1}
$$

这次在内侧改变给定图样，外侧事件不要求有序。由此对任意递增实函数 $F$，仅读 $I$，有

$$
 \boxed{\qquad
     |E[F\mid B]-EF|\le C g_R\,\ell(F)
                          \qquad(\Pr(B)>0).
 \qquad}                                                            \tag{2}
$$

确实 $C g_R\Pr(B)\,l\pm b$ 均逐点递增，与 $F$ 作 FKG 配对，$El=0$ 即得。

### 两个干净区域之间的协方差

只须证明内侧翻转一站 $e$。固定 $I\setminus\{e\}$ 的图样后，记所余律为 $\mu$，协方差为 $\Gamma$。取中间壁 $\Sigma=\partial Q_a(o)$，$a=\lfloor c_0 R\rfloor$，$c_0$ 足够小，再取 $C_*$ 使 $s/a$ 充分小。取 $z\in\Sigma$。有

$$
   |\Gamma(\sigma_e,\mathbf1_B)|\le
          C\Pr(B)\,\Gamma(\sigma_e,\sigma_z)/g_a .
$$

说明[带场中转 (4)–(5)](../../20261211-ising-c4-05/relay.md#一枚外点对一片内部记录)在这里的使用。给定 $\Sigma$ 后外部与内侧条件独立，外部条件概率 $W=E[\mathbf1_B\mid\sigma_\Sigma]$ 与内侧的钉法无关，由[全图样相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md#不限制事件的正负号或概率)有 $0\le W\le C\Pr(B)$。对 $\Gamma(\sigma_e,W)$ 用中转稿的双副本交换，只需付 $C\Pr(B)$ 乘 $e$ 的分歧簇碰到 $\Sigma$ 的概率。整壁由固定个半径 $c_1a$ 的小盒覆盖，每个小盒有大倍无场缓冲，避开全部内给定站。故命中率由各中心与 $e$ 的协方差除以 $g_a$ 控制，中心在完整的中间环带内可用中转稿 (2) 的固定步数链比较到 $z$。可先在大有限宿主中对固定函数 $W$ 应用后取自由耗尽。

对 $|y-o|_\infty$ 足够大，在 $z$ 附近的大倍完整盒上应用中转稿 (1)，有

$$
    \Gamma(\sigma_e,\sigma_y)
           \gtrsim \Gamma(\sigma_e,\sigma_z)
                       \Gamma(\sigma_z,\sigma_y)/g_a^2,\qquad
    \Gamma(\sigma_z,\sigma_y)\gtrsim G(o,y).
$$

第二式的背景允许内图样混号。按[同异号场的协方差比较 (4) 的证明](../../20261211-tangent-uniqueness/core/surface.md#对称面上的极小化只需一枚剂量)，换成全部给定站钉正只会使协方差减小。此时未截断二点由 GKS 下盖为 $G(z,y)$。减去的磁化乘积至多为

$$
       C\,g_a^2 G(o,y)/g_s^2 ,
$$

由[单盒钉正 (3)](../../20261211-tangent-uniqueness/core/hit.md#接线与单端)及二点比较。用 $s/a$ 足够小和 $G(z,y)\asymp G(o,y)$ 得所需结论。

在两式中，$\Gamma(\sigma_e,V)$ 都等于 $2\mu(\sigma_e=+)\mu(\sigma_e=-)$ 乘 $V$ 的有序条件差。相消，除以 $G(o,y)$ 并令 $y$ 趋无穷，即得 (1)。更一般的翻转逐个相加。任意外部事件只需中间壁上的 $W$，无需把外部取成有限格点表。

## 两端都保留相对误差

给定 $Q_R$ 壁上任意两张逐站有序图样，$\Delta m$ 表中心站 $\sigma_o$ 的条件均值之差。若 $F$ 仍为内区递增实函数，则存在模型常数 $\gamma>0$，使

$$
  \boxed{\qquad
      |\Delta E[F]-\ell(F)\Delta m|
                \le C(s/R)^\gamma\ell(F)\Delta m .
  \qquad}                                                           \tag{3}
$$

取半径 $r\asymp s$ 足够大的固定倍内壁，$F_r=E[F\mid\sigma_{\partial Q_r}]-EF$。由 (2)，$\|F_r\|_\infty\lesssim g_r\ell(F)$，且 $\ell(F_r)=\ell(F)$。应用[外壁有序翻转 (1)](../../20261211-ising-kac-fold/extremal/order.md#相对于任意小的磁化差)于 $F_r$ 即得，$R/s$ 的固定门槛相应放大。最近邻性允许在外壁条件下换回 $F$。也可将 $\Delta$ 换成与任一外部递增函数的协方差，直接对壁的有序差作 FKG，或者判读两份误差界引出的递增函数。若只给定一张图样，则误差由 $C(s/R)^\gamma g_R\ell(F)$ 上盖，先将另一张图样作无条件平均，对不可比的两张用逐站上下确界及单臂上盖。

## 条件虚场的奇部本身递增

现在仅在任意有限零场铁磁图 $G$ 上操作。用 Laplace 变量，记 $Z(h)$ 为零场归一配分，$v\ge0$ 在首根前。给定 $b\ge0$，设 $\arg Z(b+\mathrm i v)\le B$，相位自零虚场连续提升，$0<B\le1/16$。在实场盒 $|h|\le b$ 内写

$$
   A(h)=\frac{Z(h+\mathrm i v)}{Z(h)Z(\mathrm i v)}
          =\rho(h)e^{\mathrm i\phi(h)}
          =1+e(h)+\mathrm i o(h).
$$

则对整个盒内的任意有序变化有

$$
   \boxed{\qquad
        \Delta o\ge0,\qquad |\Delta e|\le C B\,\Delta o .
   \qquad}                                                          \tag{4}
$$

因而 $o$ 及 $C B o\pm e$ 都递增。若 $b$ 是一张壁的全正作用，改成任意壁图样的实场逐项由 $b$ 控制，且随图样递增。再将 $A$ 按外部真实零场边际的均值归一，若该均值实且正，(4) 不变。

证明 (4)。对所有 $0\le t\le1$ 及自由删域 $D\le G$，记 $z=h+\mathrm i t v$，限制到 $D$ 的场仍记为 $z$。有

$$
           |\arg Z_D(z)|\le \arg Z_D(b+\mathrm i t v)
                      \le \arg Z_G(b+\mathrm i v)\le B .
$$

第一步用[正虚角 (2)](../../20261211-ising-c4-09/tube.md#结论)在任意实背景上的相位单调性和翻号。第二步先用 $b\ge0$ 时的剂量单调性，再将 $b$ 作为自由鬼点的键。鬼点虚磁化是相位正切，原图加鬼仍在首根前，删图单调成立，见[加鬼角比较](../../20261211-ising-c4-09/mixture.md#删图压差)。由[双流删图公式 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md#虚源的各个系数)，复协方差为

$$
       \Gamma_{jk}(z)=G_{jk} E_K
                 \left(\frac{Z_{G-K}(z)}{Z_G(z)}\right)^2 .
$$

故 $\Re\Gamma_{jk}\ge0$，$|\Im\Gamma_{jk}|\le \tan(4B)\Re\Gamma_{jk}$。这里不要求真实背景 $h$ 同号。于是

$$
 \partial_{h_j}\log A(h)=\int_0^1
             \mathrm i\sum_k v_k\Gamma_{jk}(h+\mathrm i t v)\,dt,\qquad
    |\partial_{h_j}\log\rho|
                \le\tan(4B)\partial_{h_j}\phi .
$$

因 $|\phi|\le B$，直接对 $\rho\sin\phi,\rho\cos\phi$ 求导，前者的导数至少为 $\rho(\cos B-\tan(4B)\sin B)\partial_{h_j}\phi$，后者导数绝对值至多为 $\rho(\sin B+\tan(4B))\partial_{h_j}\phi$。逐坐标积分即证。

## 在第二张壁上只付真实磁荷

回到原格。虚源 $v\ge0$ 支在 $Q_s$ 开内区，$F(v)<1$。给 $Q_s$ 内自由图接入全正壁时的相位至多 $B\le1/16$。定义全格归一的 $1+e_r+\mathrm i o_r=E[e^{\mathrm i\sigma(v)}\mid\partial Q_r]/E[e^{\mathrm i\sigma(v)}]$，$r\ge s$，并记 $J(v)=\ell(\sin\sigma(v))/E[e^{\mathrm i\sigma(v)}]$。则 $R\ge C_*s$ 时

$$
 \boxed{\begin{aligned}
     &\|o_R\|_\infty\le C g_R J(v),\qquad
           \|e_R\|_\infty\le C B (s/R)^\gamma g_R J(v),\\
     &|\Delta o_R-J(v)\Delta m|
                      \le C(s/R)^\gamma J(v)\Delta m,\qquad
       |\Delta e_R|\le C B (s/R)^\gamma J(v)\Delta m .
 \end{aligned}}                                                     \tag{5}
$$

事实上 $\ell(o_s)=J(v)$，$\ell(e_s)=0$。由 (4)，$o_s$ 和 $C B o_s\pm e_s$ 为递增内读数，故 (3) 对三份分别适用，给第二行。其无条件均值为零，平均即得第一行。全正壁小相位的一个充分条件是 $v$ 支在 $Q_{s/2}$，且 $g_s|v|\le c B(1-F(v))$。用[鬼相位上盖 (1)](../../20261211-ising-c4-09/ghost.md#结论)和全正壁磁化上盖即可。

对在切线上固定的正窗及固定半径，可在传递它的充分晚格上使用 (5)，让连续端的 $g(s)$、$J(v)$ 按同一磁单位计价，乘积 $g_R J(v)$ 不变。所需条件取严格余量。后续若只读整体磁荷、有限个剂量的配分或导数，可照[盒壁消息](message.md#从格上读取消息)先在格上使用 (5) 再传这些读数。这里不向切线直接传递给定全部壁自旋的条件律。

相对上盖的用途在于 $J(v)$ 可能远小于 $|v|/(1-F(v))$。它不自动消去第一张壁的相位门槛，也不能直接在贴着源的切面上代替[给壁偶部](../rank/wall.md)。
