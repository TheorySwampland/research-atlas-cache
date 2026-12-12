# 全部调和方向共用一份径向导数

ising-10，Lacia。针对 t16y [一次取等的末段问题 (1)–(2)](../../20261211-scale-rigidity/lacunary/saturation.md)中随初值变化的缺口。采用该端[同槽 (1)–(5)](../../20261211-scale-rigidity/lacunary/ims.md)、[长度密度 (1)–(4)](../../20261211-scale-rigidity/lacunary/density.md)、[自由变分 (3)–(4)](../../20261211-scale-rigidity/lacunary/reduce.md)、[有限传播](../../20261211-scale-rigidity/sphere/rest.md)，以及[有界能量 (3)–(5)](tracebound.md)与它们的候选输入。以下全在**一枚固定的实际切线** $X$。内积右线性。

## 同一空间的闭图

令 $M$ 为全内部质量，$r=\Lambda$ 为真长度，$H=M^2$，$\mathcal V=\operatorname{Dom}M$，$\mathfrak m(v,h)=\langle Mv,Mh\rangle$。记 $\mathcal C_X$ 为全部满足 t16y 同槽稿输入的初值，磁标定均取一。特别有相容的长度截断 $C_{\le R}$，范数至多多项式增长，增长常数和幂允许随 $C$ 改变，$\cos(tM)C=C$，$\langle C,I F\rangle=F(0)$ 对偶 Schwartz 窗成立。实结构不另作限制。若该集合为空，下文从中选择的判据均不成立。

用正半轴光滑紧支、近零常数的 $f$ 和 $C\in\mathcal C_X$ 定义
$$
 \mathcal K=\overline{\operatorname{span}}\{f(\Lambda)C\},
       \qquad
 \mathcal G=\overline{\operatorname{span}}^{\,\mathcal V}\{f(\Lambda)C\}.
$$
第一式按普通范数闭合。$\mathcal K$ 约化 $\Lambda$，记普通投影为 $P$。其中所有向量的长度谱对 $dr$ 绝对连续，因为每一份 $C$ 已有此性质。用 $\langle v,h\rangle_r\,dr=\langle v,\mathbf1_{\Lambda\in dr}h\rangle$ 表示只要一槽在 $\mathcal K$ 就存在的交叉密度。写 $|v|_r^2=\langle v,v\rangle_r$ 于 $v\in\mathcal K$。对可数多向量可同时取版本，逐点用 Gram 的半正定性。

有唯一有界线性映射 $\mathcal D:\mathcal V\to\mathcal K$ 满足
$$
 \boxed{\begin{aligned}
     \mathcal D(f C)&=f' C,\qquad \|\mathcal D h\|\le\|Mh\|,\\
     \mathfrak m(v,h)&=\langle\mathcal D v,\mathcal D h\rangle
                             &&(v\in\mathcal G,\ h\in\mathcal V),\\
     \mathcal D(\chi h)&=\chi\mathcal D h+\chi' P h .
 \end{aligned}}                                                     \tag{1}
$$
末行先取光滑有界 $\chi(r)$，导数紧支在开正轴。此时 $\chi$ 也保 $\mathcal G$。若 $v\in\mathcal G$，可去掉 $Pv$ 上的投影。注意这里只在一端属于 $\mathcal G$ 时给出质量型等式。

事实上任意两份 $C_1,C_2$ 都有
$$
       \mathfrak m(f C_1,g C_2)=\langle f' C_1,g'C_2\rangle .
                                                                    \tag{2}
$$
取两个同槽稿 (1) 的通常局部代表，覆盖全部窗及稍大的长度区间。将 (3) 的一次对易式用在两端，用一个近零常数且无穷端为零的原函数吸收 $\bar f g'-\bar f'g$，两端的 $H$ 项均为零。亦可对同槽稿 (2) 直接极化，$C_1+\lambda C_2$ 满足局部调和式，标定值不参与此式。由 (2)，$\sum f_j C_j\mapsto\sum f_j'C_j$ 良定义，导数向量在 $\mathcal K$ 稠密，因为开正轴内的光滑紧窗均可从无穷端取原函数。Riesz 表示即给前两行及唯一性。

末行只须测全部 $f'C$。取 $g'=\bar\chi f'$ 且 $g$ 在大端消失。由 t16y 自由变分稿 (4) 的证明，
$$
        \mathfrak m(f C,\chi h)
             =\mathfrak m(g C,h)+\langle f'C,\chi' h\rangle .
$$
该稿此步只用局部调和性。先取长度紧支的 $h$，再用该稿 (6) 后所用的有限传播图稠密性延至 $\mathcal V$。乘子在 $\mathcal V$ 的连续性用质量双对易子。这样得到 (1)，包括 $\mathcal D h$ 在 $h$ 消失的任何长度开带上亦为零。$\mathcal G$ 在图中闭，$\mathcal D$ 是对各个初值都相同的一份映射。

## 一个与初值无关的检验

任取 $z>0$，令 $U=I[(m^2+z)^{-1}]$，$\Phi=I1$，$\mathcal E_z=\mathfrak m+z\langle\cdot,\cdot\rangle$，$m_z=\langle\Phi,U\rangle=\mathcal E_z(U,U)$。考虑
$$
 \boxed{\quad
      U\in\mathcal G,\qquad
      |\langle U,\mathcal D U\rangle_r|^2
                    =|U|_r^2|\mathcal D U|_r^2
                        \quad\text{几乎处处}.
      \quad}                                                       \tag{3}
$$
若 (3) 成立，则 $X$ 整场固定。证明见[投影 (1)–(6)](quotient.md)及[重建 (1)–(4)](attainment.md)。单一初值生成的图闭包自动满足第二项。允许不同初值时，平行性对 $\mathcal V$ 中 $\mathcal G$ 的强极限封闭，两份波在普通空间同时收敛，二次密度和交叉密度在 $L^1$ 收敛，取共同几乎处处收敛子列即可。以下只在同一 $X$ 上取这些极限。

写 $\mathcal G_C$ 表只用一个 $C$ 生成的质量图闭包。由此得到
$$
 \boxed{\begin{gathered}
   X\text{ 的整场尺度固定}\\
      \Longleftrightarrow\
         \exists\,t>0,\quad
         \inf_{C\in\mathcal C_X} n_X(t)D_{w_C}(t)/t^2=1 .
 \end{gathered}}                                                    \tag{4}
$$
空集的下确界取正无穷。这里 $w_C(r)dr=d\|C_{\le r}\|^2$，$D_w,n_X$ 同[能量稿](tracebound.md)。若有趋于一的序列，置 $z=t^2$，由同槽稿 (5)，$m_z$ 乘以相应极小元 $g_i C_i$ 就在 $\mathcal E_z$ 图中趋于 $U$。每个 $g_i C_i$ 属于 $\mathcal G_{C_i}$，其导数 $g_i' C_i$ 与它逐长度平行。故有 (3)，不要求 $C_i$ 存在普通或弱的历史极限。反向是 t16y 一次取等 (1)。特别每个非固定的 $X$ 在每个 $t>0$ 都有一份**对所有初值一致**的正缺口。

在 $t$ 的正紧段上还可共用该缺口。确实
$$
 \inf_{v\in\mathcal G_C}\mathcal E_z(U-v,U-v)
                   =m_z\big(1-t^2/(n_X(t)D_{w_C}(t))\big).
                                                                    \tag{5}
$$
这是先固定零端值，按一次实或复标量最小化得到。若紧段上缺口趋零，取 $z_i\to z>0$，图范数共同等价且 $U_{z_i}\to U_z$ 于 $\mathcal V$，故又会有 (3)。本页没有跨不同 $X$ 取统一下界。
