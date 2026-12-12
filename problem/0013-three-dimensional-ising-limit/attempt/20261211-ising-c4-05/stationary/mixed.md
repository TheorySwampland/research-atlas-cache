# 两个孤立尖端的混差与周期求和

**条件证明，ising-05。** 使用[孤立尖端 (1)–(3)](tip.md)、[严格次模 (3)–(6)](strict.md)、[重叠投影 (3)–(7)](../third.md)、[深层指数屏蔽 (1)](tail.md)、[全正壁全记录 (2)](../oscillation.md)和[实场赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)及其上游。$P,\rho,H,K$ 如尖端稿，当前共同背景为具有周期锚柱的相互分离的正竖线及足够低的完整底面，允许其它柱已补任意部分尖端。全部尖端高度至多 $(H+1)P$。

取两根不同柱，允许来自不同的周期胞。分别补顶端竖段 $I,J$，长度 $sP,tP$ 取正整数，$s,t$ 都小于只依赖 $\rho,H$ 的固定常数。令 $D$ 为未补这两段时的正钉集，$d$ 为两列水平格距除以 $P$，$d\ge10\rho$。记
$$
 M_D(I,J)=H_D(I)+H_D(J)-H_D(I\cup J).
$$
则有
$$
 \boxed{\qquad
    0\le M_D(I,J)\le C s t P^3
                   \frac{\log^6(2+d)}{(1+d)^3}.
    \qquad}                                                       \tag{1}
$$
若 $d\le2$，则固定 $P$ 后对充分大的 $K$ 还有
$$
               \boxed{\quad M_D(I,J)\ge c s t P^3 .\quad}          \tag{2}
$$
常数 $c,C$ 允许依赖 $\rho,H$，不依赖 $P,K,s,t$。$K$ 的充分大门槛可以依赖 $P,s,t$，在该门槛以上对所有其它柱的补钉选择统一。最终先在固定格送 $K\to\infty$。

## 远水平距离的上盖

用 $T_n,L_n$ 表远点和标准配对，$\chi_D$ 如[严格次模稿](strict.md)。令 $W_I,W_J$ 为在 $D$ 处归一的全正指标，令 $V_I,V_J$ 为 $W_I-1,W_J-1$ 在各自柱尖附近半宽 $\rho P$ 立方壁上的预测。由[尖端 (1)](tip.md)有
$$
             E_D V_I=E_D V_J=0,\qquad
         \|V_I\|_\infty\le C s,\quad \|V_J\|_\infty\le C t.
$$
两盒分离，故计算两份的均值、乘积及与 $T_n$ 的配对可同时替换成这些预测。写 $e=E_D V_I V_J\ge0$，用 FKG。精确有
$$
     M_D(I,J)=
         \frac{e(\chi_D(V_I)+\chi_D(V_J))-\chi_D(V_I V_J)}{1+e}.     \tag{3}
$$
单值 $\chi_D(V_I)\le C s P^3$ 及 $J$ 的同类上盖用[严格次模 (3)](strict.md)。对有界的 $d$，同一上盖直接用于乘积即得 (1)。

现设 $d$ 足够大。令 $\Sigma_I$ 是以 $I$ 的旧尖端为心、半宽 $\lfloor dP/8\rfloor$ 的整立方壁，略去已钉站。置 $X=E_D[V_I\mid\Sigma_I]$，$Y$ 同理。以下证明
$$
      E_D|X|\le C s [\log(2+d)/d]^3,\qquad
      E_D|Y|\le C t [\log(2+d)/d]^3 .                              \tag{4}
$$

只看 $I$。令 $L=C_*\log(2+d)$，$C_*$ 充分大，$L\gg H+1$，$L<d/1000$，最后一项可增加 $d$ 的起始门槛。临时补一张高度 $-\lceil L P\rceil$ 的水平全正板，水平半宽 $\lfloor dP/32\rfloor$，正中对齐第一根柱。若该处已在底面内，无须补。$V_I$ 仍视为原先的固定局部函数。它的支撑和 $\Sigma_I$ 两处记录的**联合律**在补板前后对数密度差至多 $C d^{-10}$。

确实，将待补板切成边长至多 $P$ 的方片，数量 $O(d^2)$。每份周围取尺度可比于 $LP/8$ 的整盒环带，既避开 $V_I$ 支撑又避开 $\Sigma_I$。该环带的每一个位置距一根贯穿相应高度的周期锚柱至多 $2P$，向下有长 $P$ 的既有正段，已补其它板片仍保留这点。故按[指数屏蔽 (1)](tail.md)，对每次补钉事件外部记录的对数密度振幅至多 $C e^{-cL}$。乘积相加，取 $C_*$ 足够大即得。若完整底面横穿环带，同一线段条件仍成立。

在补板图中，对外壁记录预测 $V_I$，振幅至多 $C s(L/d)^3$。以所补高度为全正壁，看水平半宽 $dP/64$ 的侧顶壁。因板在其下足够长，给出此侧顶壁后内核和完整正壁加内部共同正钉的模型相同。$V_I$ 所读位置在宽高 $O(LP)$ 内，由[全记录 (2)](../oscillation.md)及[任意正钉扩展](../hull.md)反向比较内外的联合密度，得所需振幅。再条件到更远的整盒壁不放大振幅。原图的两处联合律与补板图相近，且原均值零，故可用
$$
     E_D|X|=\sup_{|F(\Sigma_I)|\le1} E_D[V_I F]
$$
比较，额外代价为 $C s d^{-10}$。这就证明 (4)。这里补板只用于分离记录的联合律，不需要在任意已固定的有号外壁下重新证明指数屏蔽。

再取以第一根柱尖为心、半宽 $4dP$ 的共同大壁 $\Sigma$。记 $Z=E_D[T_n\mid\Sigma]-E_D T_n$。有
$$
              \limsup_{n\to\infty} E_D|Z|/L_n\le C(dP)^3 .
$$
仍用预测的最大值减均值。按[严格次模稿 (3)](strict.md)将周期锚柱稀释，只保留每轴隔 $\lceil d\rceil$ 个周期的一根，并把它们的顶端截到共同高度 $-HP$。新的周期为 $P\lceil d\rceil$，故 (3) 在此尺度适用。$\Sigma_I,\Sigma_J,\Sigma$ 两两距离是 $dP$ 的固定倍，按[实场赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)的有限分片，各自两份或三份的联合密度相对边际乘积有统一常数上盖。由分隔性先用 $X,Y$ 代替两个小壁读数，再将远端换为 $Z$。因此
$$
      |e|\le C E_D|X| E_D|Y|,\qquad
      |\chi_D(V_I V_J)|\le C(dP)^3 E_D|X| E_D|Y|.
$$
代入 (3) 即得 (1)。

## 近处下盖

取 $d\le2$，令 $z$ 在两柱上方高度 $(H+3)P$，水平位置距两柱均至多 $2P$。在 $I$ 上各加共同实场 $\lambda\ge0$，以 $\nu=\nu_\lambda$ 表该背景，$J$ 暂未补。记 $a_{i,\lambda}$ 为给定 $I$ 周围原来半宽 $\rho P$ 壁时 $\sigma_i$ 的预测振幅。由[尖端 (1)、(2)](tip.md)，
$$
  \int_0^\infty\sum_{i\in I}a_{i,\lambda}\,d\lambda\le C s,
  \qquad
  \int_0^\infty\sum_{i\in I}\Gamma_\nu(i,z)\,d\lambda
                         \ge c s g_P .                            \tag{5}
$$
第二式是 $z$ 磁化差的场积分。称 $(i,\lambda)$ 合适，若
$$
                  \Gamma_\nu(i,z)\ge c_1 g_P a_{i,\lambda}
$$
其中 $c_1$ 足够小。由 (5) 在合适对上仍至少保留第二个积分下盖的一半。这回避了逐个稀有预扫背景的下盖。

在任一合适对，取 $\nu$ 下双副本，按[严格次模 (5)–(6)](strict.md)以 $A=U_i U_{(0,0,n)}$，$B=W_J(\sigma) W_J(\tau)$，$W_J$ 在 $\nu$ 下重新归一。以 $Q_z=\sigma_z\tau_z$。由[尖端 (2)–(3)](tip.md)对于每个 $\lambda$，当 $n$ 充分大，
$$
   -\operatorname{Cov}(A,Q_z)
             \ge c\,\Gamma_\nu(i,z)g_P P^3 L_n,
       \qquad \operatorname{Cov}(B,Q_z)\ge c t q_P .
                                                                    \tag{6}
$$
后者是补 $J$ 后 $z$ 点磁化的平方增量，使用原磁化 $\ge c g_P$。前者用 GHS 与远配对。$z$ 周围有尺度 $cP$ 的完整清洁盒。$B-1$ 的替身先预测到 $J$ 小壁，由[尖端 (1)](tip.md)的两份乘积与一相差至多 $Ct$。$A$ 的替身按[严格次模 (5)](strict.md)将 $U_i$ 和远点分别预测到 $I$ 小壁和共同大壁，中心化乘积的一阶绝对矩至多
$$
                 C a_{i,\lambda}P^3 L_n
                  \le C\Gamma_\nu(i,z) P^3 L_n/g_P .
$$
这些替身分别保留与清洁盒内重叠的全部配对。因此[重叠稿 (7)](../third.md)两项均满足。和[竖段抑制 (3)](../obstacle/disk.md)一样，用分域条件均值的相反单调性，再投影到 $z$ 的小重叠盒，得
$$
 \liminf_{n\to\infty}
   \frac{\Gamma_\nu(i,T_n)-\Gamma_{\nu,J}(i,T_n)}{L_n}
         \ge c t P^3\Gamma_\nu(i,z)/g_P .
$$
对其它 $(i,\lambda)$，同一左端非负。将补入 $I$ 写成 $\lambda$ 从零至无穷的积分。在固定 $P,K$ 下，远端先固定时该磁化增量为通常的有限支撑场导数，差额非负。对 $n$ 用 Fatou，再用 (5) 在合适对的下盖，得到 (2)。整个证明中 $s,t$ 是位移长度，$n$ 为远点高度。

## 周期传递

取固定有限个相异水平点 $x_1,\ldots,x_m$，令 $u_h$ 在这些点分别取 $h_1,\ldots,h_m$，其它处取 $-\infty$。记 $F_Z(h)=\mathcal C_Z(u_h)$。对有界高度和 $i\ne j$，存在 $0<c<C<\infty$ 使
$$
  \boxed{\quad
   c s t\le F_Z(h+s e_i)+F_Z(h+t e_j)-F_Z(h)-F_Z(h+s e_i+t e_j)
                        \le C s t .
     \quad}                                                        \tag{7}
$$
常数对切线统一，依赖位置分离及高度上盖。先取 $s,t$ 足够小。用周期 $P$ 内每个 $x_i$ 仅一根格柱，端高 $\lfloor Ph_i\rfloor$，其余柱高 $-KP$。两项抬高按完整的 $i,j$ 周期族，在 $n\times n$ 周期胞中分别作望远镜，将混差精确展开成有共同背景的所有单对混差。背景只增添其余已处理的尖端，各对符合上述条件。由 (1) 每根柱与另一族全部副本的混差上盖可和。由 (2) 只保留同胞的两根柱，给出下盖。除以 $n^2P^3$，先按[周期值](period.md)令 $n\to\infty$。再对固定 $P$ 送 $K\to\infty$，此步正允许 (2) 的门槛依赖 $P$。最后取 $P\to Z$，由[闭柱稿 (4)](weak.md)及统一[指数尾](tail.md)得到 (7)。任意仍在有界高度内的较大 $s,t>0$ 用矩形细分相加即可。
