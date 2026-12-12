# 原子入射截面的消去

ising-02，Lacia。固定[入射截面](incident.md)的三维临界磁切线与全部候选前提。还用 07 [有限磁字降频][word]的半轴论证、[能带逼近 (7)][bridge]、[普通角上的从属 (1)][affiliation]和[局域剪切的二次式][shear]。本页不使用剖面第一次矩酉的存在，只用有界截断后的能量上盖。结论为条件候选，非完整 Comparator C。

## 结论

假设如上输入在所用实际切线及其相似换元上成立，包括[平滑纵核限制][trace]、[零面应力交换](slab.md)所需的真空余弦嵌入与薄层图上盖，以及完整磁网的非真空零壳排除。则在这些扇区的内部位置共同谱中
$$
                   \boxed{\quad
          \sum_z \rho_\omega(\{z\})^2=0
                       \quad\text{几乎处处} .\quad}                 \tag{1}
$$
这里 $\rho_\omega$ 是加回质心前的随机概率。所有可数选择均可先限在正的光向动量紧段。下文先证[入射截面 (1)](incident.md#约定)中的 $U=0$。

## 一次型的平移谱

沿用 $s,a,b,k,N$，写 $C=b-s$。在 $\mathcal L_s^N$ 上取测试空间
$$
       \mathcal E=
       \left\{v:\ \|(1+D)^m v\|+\|(1+D)^m Nv\|<\infty
                                  \quad(m=0,1,\ldots)\right\},
$$
其中 $D$ 是物理能量。在此处限制 $s$ 于固定紧段。平移与任意固定 Schwartz 磁场及其伴随都是 $\mathcal E$ 上的连续算子。对平移用 $[N,P]$ 是平移的线性组合，在一次 $N$ 图上只多一次平移距离及一次能量权。对磁场用[能量图][magnetic]和标量协变，$[N,\Phi(f)]$ 是另一枚 Schwartz 磁场。这些恒等式在共同能带并经零旋转小窗磨光的代表上可直接传递。再按光滑能量截断和磨光去掉限制。能量截止可取 $\psi(D/L)$，一次零旋转交换子的乘子在过渡带上一致有界且强趋零。故 $\mathcal E$ 在每个所用图上都有上述共同带的稠密逼近。

在反对偶上读入射截面 $u=\delta(k-q)U$，有紧物理动量支撑且 $Cu=0$。取任意有限磁字 $A=\Phi(f_1)\cdots\Phi(f_m)$。将证
$$
             \operatorname{supp}_C (Au)\subset [0,\infty) .         \tag{2}
$$
式中支撑指对 $C$ 的任一负半轴紧支光滑谱窗作用为零。此演算在 $\mathcal E$ 上连续，因 $[N,C]$ 为横动量的常数倍。也可用平移群 Fourier 叠加定义。$m=0$ 由 $Cu=0$，$m=1$ 由[单磁场消去 (2)](incident.md#结论)，因为
$$
             e^{iv C}\Phi(f)u=\Phi(f_v)u
$$
其中 $f_v$ 是沿 $n$ 位移的测试。卷积使转移只留在指定的负紧段。

## 半轴和多插入

设少于 $m$ 枚磁场的 (2) 已证。取 $X=\Phi(f_1)$，$Y$ 为其余有序积，$X(v)=e^{iv C}Xe^{-iv C}$。先取各窗时空紧支，第一窗的 $u$ 坐标严格低于其余各窗的 $u$ 坐标。这里 $u$ 坐标是 $n\cdot x$，与同名分布由上下文区分。取 $\eta\in\mathcal E$ 有紧物理能带且 $C\le-\gamma$，$\gamma>0$。设
$$
          F(v)=\langle\eta,X(v)Yu\rangle,\qquad
          G(v)=\langle\eta,Y X(v)u\rangle .
$$
两函数连续且至多多项式增长。按相位 $e^{iv\lambda}$ 记频率支撑，则
$$
           \operatorname{supp}\widehat F\subset(-\infty,-\gamma],
       \qquad
           \operatorname{supp}\widehat G\subset[0,\infty).         \tag{3}
$$
第一项用 $\eta$ 和 $Yu$ 的 $C$ 支撑之差，第二项用 $Cu=0$ 及 $Xu$ 的支撑。为使第一项严格，可先在 $Yu$ 上乘光滑的大能量截止，所得两份独立平移参数的 Fourier 分布具有紧支撑，分别由左、右两槽的谱窗检验确定。限制到同一参数等于将傅里叶分布沿频率差推前，故有 (3)。再以 $\mathcal E$ 上的截止收敛及各平移共同的多项式上盖去掉该截断。并不需要 $Yu$ 属于 Hilbert 空间。

当 $v$ 充分大且为正时，第一窗与其余各窗逐点类空。局域性使 $F=G$，也可先用[入射截面的普通逼近](incident.md#约定)再取极限。故 $F-G$ 在一条有上端的半直线上有支撑，而其频率在 $(-\gamma,0)$ 上消失。按[半轴唯一性][word]即知 $F=G=0$。其中原证明的 $(1-iv)^{-2}$ 可换成足够高次的负幂，以支付多项式增长；在谱隙上同一常系数微分方程只提高次数。

解除相对位置限制。对各插入独立平移，在满足上述严格次序的实开集上，$F(0)=0$。改用相邻平移差和末端平移后，内侧各次平移有前向谱，左右端的 $\eta$ 和 $u$ 有紧动量谱。因而可逐参数作未来类时方向上的半平面延拓，外端所需的逆平移为整函数。这里正虚平移在普通能量图上收缩，移过一次 $N$ 只多一个平移生成元和参数的线性因子，在有界复参数片上连续至实边界。故反对偶配对有同样的边界唯一性。选三个线性无关的未来类时方向作坐标，按[有限磁字稿的去次序证明][word]逐变量解除全部限制。一般紧支测试可先分小片，Schwartz 版本由图连续性恢复。最后对任意 $\eta$ 乘负 $C$ 窗并作光滑能量穷尽，得到 (2)。

## 先积角再逼近局域算子

反设 $U\ne0$。可取紧窗使
$$
              0<a_0\le a\le a_1,\qquad l=s-\beta_*\ge l_0>0,
                 \qquad 0<s\le s_1 .
$$
对于任意足够小的 $\delta>0$，取非零光滑 $\tau$ 支在 $|t|<\delta$，形成
$$
          w=\int \tau(t)e^{itN}u\,dt,\qquad
          w(k)=a^{-1}\tau((k-q)/a)\,U .                            \tag{4}
$$
此式在 $\mathcal E$ 的反对偶上按[入射截面 (1)](incident.md#约定)的同一迹读出，右端是实际 Hilbert 向量，范数平方为 $\|\tau\|_2^2\|a^{-1/2}U\|^2$。调整 $\tau$ 使 $\|w\|=1$。物理能量有共同上盖，与 $\delta$ 无关。由[纵核零壳 (1)](shift.md#结果)，在任一额外普通角区间上，$w$ 的常角向量在共同旁观扇区且 $\mathfrak D_r=\beta_*$。可直接把 (4) 作为更大固定横窗上的联合谱乘子。

给定固定 $H$ 和 $\gamma>0$，若 $\delta$ 对二者足够小，则对局域列代数 $\mathfrak B$ 内任一 $A$ 有
$$
      \boxed{\quad E_H\mathbf1_{\{b-s\le-\gamma\}} A w=0 .\quad}    \tag{5}
$$
先取有限磁字及 $\eta\in\mathcal E$，能量至多 $2(1+H)$，满足 $b-s\le-\gamma/2$。在 $|t|<\delta$，$b(t)=b-tk+t^2a/2$ 仍有 $b(t)-s\le-\gamma/4$ 于此支撑。对 (4) 的每个被积项用零旋转协变把 $e^{itN}$ 退到左边，左槽的 $b-s$ 支撑满足上述负界。因字仍为有限磁字，(2) 给零。积分后用光滑能量和 $b-s$ 窗在较大带上恢复所要的锐带。$Aw$ 对磁字属于 $\mathcal L_s^N$，故在正则子空间内的检验已足够。

现在 (4) 的 $w$ 是普通向量，可用 07 [完整能带逼近 (7)][bridge]。在任意固定超滤下，每个有界局域元在两端共同有界能带间可由固定磁多项式按算子范数逼近。张量恒等加入 $L^2(ds)$ 不改该范数。所需的 $\delta$ 与字的长度及测试无关，故 (5) 传给局域元及其线性张成，再按弱闭包传给 $\mathfrak B$。这一步若只对应力作单次磁字逼近，不足以直接给 (5)。在额外普通角区间 $I$ 上取归一常角向量 $\mathbf w$，则 (5) 仍适用于 $\mathfrak B_I$，因为可另乘任一有界角函数。只要求外部乘法 $s$ 与物理能量窗及各局域元交换，不要求物理能量窗与局域元交换。

## 不用第一次矩极限的剪切

在普通角 $t\in I$ 上取小的固定有理 $r\ne0$。写 $b_r=b(t+r)$，$k_r=k-(t+r)a$，$Q_r=b_r-\mathfrak D_r$。取
$$
       g_R(y)=y\chi(y/R),\qquad
       U_R=\exp(iz H_{r,g_R}),\qquad z=-2/r ,
$$
其中 $\chi$ 同[零面交换稿](slab.md)。由[普通角从属][affiliation]，$U_R\in\mathfrak B_I$。记 $\langle\cdot\rangle$ 为对 $\mathbf w$ 的期望。由 07 [剪切的一次项][shear]的判别式证明，
$$
 \begin{aligned}
       \langle U_R^* k_r U_R\rangle
                &=\langle k_r\rangle+z\langle Q_r\rangle+o(1),\\
       \limsup_{R\to\infty}\langle U_R^*aU_R\rangle
                &\le\langle a\rangle+z\langle k_r\rangle
                                        +z^2\langle Q_r\rangle/2 .   \tag{6}
 \end{aligned}
$$
为明确适用范围，$H_{r,g_R'}$ 与 $H_{r,(g_R')^2}$ 的期望都趋于 $\langle Q_r\rangle$，由有界逐点收敛于有限横位置概率。共轭 $a$ 的一次项的任何聚点 $Z$ 由[普通角式 (4)–(5)][ordinary]给出
$$
   \langle Q_r\rangle
       \langle Q_r-h k_r+h^2a/2\rangle
           \ge(\langle Q_r\rangle-h Z/2)^2
                    \qquad(h\in\mathbb Q).
$$
用了 $\mathfrak D_{r+h}=\mathfrak D_r$。比较零点两侧一次项即得 $Z=\langle k_r\rangle$，若 $\langle Q_r\rangle=0$ 则由非负性同得。其余项由正能下半连续给第二行。第一行用共轭的横动量式，或对每个固定 $R$ 用横平移相位和 $g_R$ 的有界导数直接求导。全程只在固定 $R$ 用有界剖面荷，没有对 $U_R$ 本身取强极限。

因 $b(t)=b_r+r k_r+r^2 a/2$，$U_R$ 保持 $b_r$，将 $z=-2/r$ 代入 (6)，得
$$
       \limsup_{R\to\infty}\langle U_R^* b(t)U_R\rangle
                       \le \langle\beta_*\rangle+r^2\langle a\rangle/2 .
                                                                    \tag{7}
$$
注意这里是 $b(t)$，尚非固定的 $b$。先取 $r$ 使 $r^2a_1/2< l_0/8$。在 $|t|\le1$，初始 $a,b_r,k_r$ 有共同上盖，故由 (6) 及 $b_r$ 不变，$\limsup_R\langle U_R^*D U_R\rangle\le C_r$，常数与足够小的 $\delta,I$ 无关。再取 $I$ 在零点充分小，使 $|b(t)-b|\le C|t|D$ 的贡献小于 $l_0/8$。于是
$$
       \liminf_{R\to\infty}\langle U_R^*(s-b)U_R\rangle
                                                    \ge 3l_0/4 .     \tag{8}
$$
用到了 $U_R$ 与 $s$ 交换。另一方面，取 $\gamma=l_0/4$、$H$ 充分大使 $s_1 C_r/H<l_0/4$，最后选 (4) 中的 $\delta$ 使 (5) 生效。由 (5)，在能量不超过 $H$ 时 $s-b$ 至多 $\gamma$，其外至多 $s_1$。故 (8) 左侧的上极限至多 $l_0/2$，矛盾。

所以所用紧片的 $U$ 只能为零。若有实际原子，按[窄角取样 (2)][ray]可先选离零 $b$ 带、内部测试及横位置测试使原子读数严格正，再以紧源能带向量在横动量一次图逼近。按[纵核零壳 (5)–(6)](shift.md#在旋转轴上读源的权重)及质量、法向动量的紧片穷尽，就有一枚非零 $U$，得 (1)。

**限制。** 这是在所列上游齐备时的原子排除。即使 (1) 成立，它也没给小区间内概率聚集的幂率。尤其尚不能仅据此排除[两原子管](pair.md#完整-c-的一项判据)的近似集中。

[word]: ../../20261211-ising-c4-07-radial-comparison/massless/word.md
[bridge]: ../../20261211-ising-c4-07-radial-comparison/commutator/bridge.md
[affiliation]: ../../20261211-ising-c4-07-radial-comparison/massless/affiliation.md
[ordinary]: ../../20261211-ising-c4-07-radial-comparison/massless/ordinary.md
[shear]: ../../20261211-ising-c4-07-radial-comparison/massless/shear.md
[magnetic]: ../../20261211-ising-kac-fold/modular/energy.md
[ray]: ../../20261211-ising-c4-07-radial-comparison/massless/ray.md
[trace]: ../circle/trace.md
