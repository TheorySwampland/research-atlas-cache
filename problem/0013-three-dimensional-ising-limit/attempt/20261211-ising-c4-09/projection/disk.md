# 小相位钉集的整盘条件导数

Lacia，ising-09。有限图候选。采用[有号虚场 (1)–(2)](../signed.md)、[正虚角 (7)](../tube.md)、[自由删图 (2)–(3)][delete]与 05 端[复鞅差 (2)][martingale]、[方向导数][direction]。将零虚场和纯虚场之间的逐点估计扩到有号复圆盘。[奇投影](odd.md)只需支撑与钉集相隔的情形。

## 命题

有限零场铁磁 Ising 图 $G$。$P$ 为任意站集，$v\ge0$ 在整图首根前。写
$$
 \begin{aligned}
    Z(a)&=E_0 e^{\sigma(a)},&
    A_\xi(a)&=\frac{E_0[e^{\sigma(a)}\mid\sigma_P=\xi]}{Z(a)},\\
    \Phi_P(v)&=\arg A_+(\mathrm i v),&
    D_{P,i}(v)&=\partial_{v_i}\Phi_P(v).
 \end{aligned}
$$
相位从零提升。若 $\Phi_P(v)\le B$，$B>0$ 小于绝对常数，则对任意逐点满足 $|a_j|\le v_j/2$ 的复场、任意图样及任意单站 $i$ 有
$$
 \boxed{\qquad
       |A_\xi(a)-1|\le C\Phi_P(v),\qquad
            |\partial_{a_i} A_\xi(a)|\le C D_{P,i}(v).
 \qquad}                                                           \tag{1}
$$
导数为对完整归一化比值的导数。允许 $v_i=0$。$D_{P,i}$ 取在原来 $v$，无需首根余量的统一下盖。

## 去掉实条件场的归一比

令 $D=G-P$，$b_j=\sum_{k\in P}J_{jk}$，$\eta^\xi_j=\sum_{k\in P}J_{jk}\xi_k$，$j\in D$。下标 $L$ 代表 $D$ 或任一自由删图，场均取限制。令 $\alpha=\Phi_P(v)$。给定全正后，直接落在 $P$ 上的剂量与余图相位之和为
$$
              \sum_{i\in P}v_i+\arg Z_D(b+\mathrm i v)=\alpha .
$$
两项非负。对于 $0\le w\le v$，有 $\arg Z_L(b+\mathrm i w)\le\alpha$。确实对 $D$ 先用多变量 Lee–Yang 的实部符号给出相位对非负虚剂量的单调性，再给 $b$ 作一枚自由鬼站，鬼站虚磁化即相位的正切，删图后不增。整个区间保持首根前，见[复鞅差部分条件段][martingale]。

给定 $|\eta|\le b$ 的实场，定义
$$
        R_L(\eta,a)
           =\frac{Z_L(\eta+a)}{Z_L(\eta)Z_L(a)} .
$$
有
$$
        |\log R_L(\eta,a)|\le C\alpha
                 \qquad (|a|\le v/2).                              \tag{2}
$$
此处及以下向量不等式逐点取。取复标量 $t$，$|t|\le2$。[有号虚场 (1)](../signed.md)使 $R_L(\eta,t a)$ 非零，故可取在 $t=0$ 为零的解析对数。对 $w=\Im(t a)$，写 $\Psi(u)=\arg Z_L(u+\mathrm i w)$，按实部从零提升。则
$$
 |\Im\log R_L(\eta,t a)|
    =|\Psi(\Re(t a)+\eta)-\Psi(\Re(t a))|
       \le 2\arg Z_L(b/2+\mathrm i v)\le2\alpha .
$$
中间应用[有号实增量 (2)](../signed.md)，增量为 $\eta/2$，实中心为 $\Re(t a)+\eta/2$，比较虚部逐点取 $v$。两种提升一致，由在实背景全空间与虚部盒上的无零性和零剂量归一。[正虚角](../tube.md)保证比较相位对正实增量非减。由圆盘上有界调和函数在半径一内的梯度界及 Cauchy–Riemann 方程，沿 $[0,1]$ 积分得到 (2)。

条件配分按零场图样概率作平均等于总配分，故
$$
 A_\xi(a)=\frac{e^{\sigma_P(a)(\xi)} R_D(\eta^\xi,a)}
                  {E_{\xi'}e^{\sigma_P(a)(\xi')}R_D(\eta^{\xi'},a)}.
$$
这里 $\sigma_P(a)(\xi)=\sum_{i\in P}a_i\xi_i$，$E_{\xi'}$ 用零场的 $P$ 边际。每个分子距一至多 $C\alpha$，由 (2) 和直接剂量上盖。取 $B$ 足够小即得 (1) 首式。

## 逐根比较

以 $\Gamma_{ij}^D$ 记余图协方差，取 $i,j\in D$。对任意 $|\eta|\le b$，
$$
   \boxed{\qquad
       |\Gamma^D_{ij}(\eta+a)|
                       \le C\,\Re\Gamma^D_{ij}(\eta+\mathrm i v).
   \qquad}                                                         \tag{3}
$$
对双流公式中的每个自由删图 $L=D-K$，要控制的项为
$$
       \left[\frac{Z_L(\eta+a)}{Z_D(\eta+a)}\right]^2
       =\left[\frac{Z_L(\eta)}{Z_D(\eta)}
               \frac{Z_L(a)}{Z_D(a)}
               \frac{R_L(\eta,a)}{R_D(\eta,a)}\right]^2 .
$$
最后一比按 (2) 有常数上盖。中间一比的模至多为 $Z_L(\mathrm i v)/Z_D(\mathrm i v)$，由[删图压差的非负系数][delete]，可先沿 $v$ 的正射线在首根内作绝对收敛比较。第一比是正实数。对 $a=\mathrm i v$，同图上的 $\log |R_L(\eta,\mathrm i v)|=O(\alpha^2)$，按 05 [复鞅差扇形证明][martingale]，在 $[-b,b]$ 盒内对实场积分即可。此处不在半盘外使用 (2)。而余图和删图的相位都在 $[-\alpha,\alpha]$，故纯虚剂量下的该平方项的实部至少为模的 $\cos(4\alpha)$ 倍。双流的系数与场无关且非负，逐项比较求和即得 (3)。

写 $m_i^\xi(a)$ 为图样条件化后再倾斜的均值。若 $i\in D$，在余图的实场盒内连接任意两份 $\eta^\xi,\eta^{\xi'}$，可先降到坐标最小值再升到另一端。用 (3) 积分，得
$$
 \begin{aligned}
     |m_i^\xi(a)-m_i^{\xi'}(a)|
       &\le 2C\,[\,\Re m_i^D(b+\mathrm i v)
                             -\Re m_i^D(-b+\mathrm i v)\,]\\
       &=4C D_{P,i}(v).
 \end{aligned}                                                     \tag{4}
$$
每一有序段可延长到 $[-b,b]$ 的两端，因为右侧各导数实部非负。若 $i\in P$，左端至多二，$D_{P,i}=1$，仍成立。最后用
$$
       \partial_{a_i} A_\xi(a)
         =A_\xi(a)E_{\xi'}\!
             \left[A_{\xi'}(a)(m_i^\xi(a)-m_i^{\xi'}(a))\right].
$$
由 (1) 首式与 (4) 得第二式。对原格固定有限支撑及有限钉集，可先在首根和相位门槛留余量后自由耗尽。这里的针位 $i$ 不要求在加场站中。

[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[martingale]: ../../20261211-ising-c4-05/zero/martingale.md#部分条件下的扇形与导数
[direction]: ../../20261211-ising-c4-05/zero/direction.md
