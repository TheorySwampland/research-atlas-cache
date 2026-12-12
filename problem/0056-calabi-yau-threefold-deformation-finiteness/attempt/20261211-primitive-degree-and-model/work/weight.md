# 平坦商无穷远锥的权重估计与轴坐标

2026-12-12，atlas-56。以下是本次尝试的证明稿，待独立复核。采用 [Sun–Zhang, On complete Ricci–flat Kähler manifolds, arXiv:2610.29891v1, §2.2](https://arxiv.org/pdf/2610.29891v1#page=8) 的外环、整体反证与加权解方程思路。该文 [Theorems 2.4、2.5](https://arxiv.org/pdf/2610.29891v1#page=8) 与 [Theorem 2.8](https://arxiv.org/pdf/2610.29891v1#page=10) 的底空间为完备光滑流形。这里给出非塌缩奇异极限、无穷远锥为指定平坦商时的证明。正则集自身可以不完备。

## 范围与结论

令 $(W,o,\mu)$ 为[六维非塌缩 Ricci-flat 极限](analytic.md#范围与文献输入)，完备、非紧、无穷远体积比正。正则集 $U$ 上有平行 Kähler 结构，允许另有平行复体积形式。每个无穷远切锥在正则集的极限复结构下都是
$$
 P=\mathbf C\times(\mathbf C^2/\Gamma),\qquad
 \Gamma\subset\mathrm{SU}(2)\ \text{有限},
$$
取平坦商度量。允许在不同收敛子列上另选复线性等距标识。若先只给出这个度量商的等距型，则在正则集上光滑取极限后，平行复结构在欧氏覆盖上为常系数，保持非平凡群的公共不动实平面及其正交补。平行复体积形式保证横向作用仍可写在 $\mathrm{SU}(2)$ 中。群平凡时可任取一条复轴。

写 $g_R=R^{-2}g$，$r_R=R^{-1}d(o,\cdot)$，$d\mu_R=R^{-6}d\mu$，$R\ge1$。取
$$
 \phi=\phi_{R,a}=a\log(1+r_R^2),\qquad
 a>0,\qquad a-3\notin\mathbf Z_{\ge0}.
$$
距离仅需 Lipschitz 正则性。范数及形式伴随按 $g_R$ 计算，$\bar\partial_\phi^*$ 为测度 $e^{-\phi}d\mu_R$ 的形式伴随。设
$$
 \begin{aligned}
 Q_R(v)&=\int_U \bigl(|\bar\partial v|^2+
                         |\bar\partial_\phi^*v|^2\bigr)e^{-\phi}\,d\mu_R,\\
 N_R(v)&=\int_U \frac{|v|^2}{1+r_R^2}\,e^{-\phi}\,d\mu_R .
 \end{aligned}
$$
有如下结论。

1. 对每个上述 $a$ 有 $R_a,C_a$，使 $R\ge R_a$ 时
   $$
                            N_R(v)\le C_a Q_R(v) .                \tag{1}
   $$
   先对 $v\in C_c^\infty(U,\Lambda^{0,1})$ 证明，再延至下文的联合定义域。常数允许依赖这个 $W$。
2. 若 $\alpha$ 是 $U$ 上分布意义 $\bar\partial$ 闭的 $(0,1)$ 形式，且下式右侧有限，则有 $\bar\partial u=\alpha$ 在 $U$ 上成立，且
   $$
   \int_U |u|^2e^{-\phi}\,d\mu_R
       \le C_a\int_U (1+r_R^2)|\alpha|^2 e^{-\phi}\,d\mu_R .     \tag{2}
   $$
   $a$ 可以任意大。例如局部平方可积至奇异集且 $|\alpha|=O((1+d(o,\cdot))^b)$ 于无穷远时，可取 $a>b+4$ 且非临界。
3. 给定任一无穷远收敛序列 $(W,g_{R_j},o)\to P$ 及与 Kähler 极限相容的标识。令 $F$ 为锥上次数 $\lambda$ 的非零齐次全纯函数。对任意 $\epsilon>0$，有 $U$ 上的全局全纯函数 $f_j$，在整个 $W$ 上局部 Lipschitz 延拓且弱调和，增长为 $O_j((1+d(o,\cdot))^{\lambda+\epsilon})$。按上述标识，$f_j$ 在每个固定球上一致趋于 $F$，在 $P_{\rm reg}$ 的紧集上光滑收敛。特别地，取 $\lambda=1$ 的轴坐标 $z$，可令 $f_j(o)=0$。每个固定放大球上的梯度有一致界，也可取 $T_j\to\infty$ 使在 $B_{g_{R_j}}(o,T_j)$ 上有统一梯度界。这里不声称单个函数在整个 $W$ 上全局 Lipschitz。

在后一个应用中，只要足够大的某一个尺度，即可在指定球以及预先给定的更大同心球上选用同一全纯近轴坐标。还可得固定球上 Hessian 的平方积分趋零。若 $\Gamma$ 非平凡，各尺度所用轴函数在减常数后只相差非零复数倍。无需对一般边界值问题选取局部 $\bar\partial$ 解算器。

## 奇异集截断

所用基础输入如下。

* 体积收敛、正则紧集上的光滑收敛与正则性阈值见[度量输入](analytic.md#范围与文献输入)。由 [Jiang–Naber, Theorem 1.15](https://arxiv.org/pdf/1605.05583#page=6)，$\mathcal H^2(W\setminus U)$ 局部有限。因此以下也覆盖局部有限的孤立奇点，不需要逐点的切锥收敛速率。正无穷远体积比和体积比较给各尺度的双侧六次体积界。
* $W$ 是 $\mathrm{RCD}(0,6)$ 空间，使用 [Mondino–Naber, Theorem 2.7](https://arxiv.org/pdf/1405.2222#page=10) 的稳定性。由该文 [Lemma 3.1](https://arxiv.org/pdf/1405.2222#page=13) 在单位尺度取截断再缩放，任一半径 $s$ 的球有 $0\le\psi\le1$，在球上为一，支撑在二倍球内，满足 $s|\nabla\psi|+s^2|\Delta\psi|\le C$。这里 $\Delta=\operatorname{div}\nabla$，在 $U$ 上可用分布 Laplacian。此类截断的乘积满足通常乘积公式。
* 由 [Balogh–Kristály, Theorem 1.1](https://arxiv.org/pdf/2012.11862#page=2) 的正无穷远体积比等周不等式，在 $U$ 内紧支撑函数上有尺度不变的
  $$
                 \|h\|_{L^3}^2\le C\|\nabla h\|_{L^2}^2.         \tag{3}
  $$
  对光滑函数，等周和余面积先给 $L^{6/5}$ 对 $L^1$ 导数的不等式，应用于 $|h|^{5/2}$ 并用 Cauchy–Schwarz 即得。以闭包延拓到相应的 Sobolev 函数。

在给定紧集附近令 $\Sigma=W\setminus U$。每个小 $\delta>0$ 可取有限个球覆盖所需的紧部分奇异集，半径至多 $\delta$，半径平方和有一致界。选互不交的子族 $B_i=B(x_i,s_i)$，使 $5B_i$ 仍覆盖。用上述截断 $\psi_i$ 在 $5B_i$ 上为一，支撑于 $10B_i$，置 $\chi_\delta=\prod_i(1-\psi_i)$。在每个点和每个二进半径层，含该点的 $10B_i$ 数目有一致界，由不交性与体积比较即知。因此在任一点，所有出现的 $s_i^{-1}$ 之和由其中最大值乘固定常数控制。乘积求导给
$$
 |\nabla\chi_\delta|^2\le C\sum_i s_i^{-2}\mathbf1_{10B_i},
 \qquad
 |\Delta\chi_\delta|^2\le C\sum_i s_i^{-4}\mathbf1_{10B_i}.
$$
所以
$$
 \|\nabla\chi_\delta\|_2=O(\delta),\qquad
 \|\Delta\chi_\delta\|_2=O(1),\qquad
 \mu\{\chi_\delta\ne1\}=O(\delta^4).                         \tag{4}
$$
这些常数只须在所取紧集上固定。尤其二阶项只需有界，配对时会另有一个在缩小支撑上的 $L^2$ 范数趋零。

## Dolbeault–Dirac 算子与联合定义域

在 $U$ 上全体 $(0,*)$ 形式的无权空间取紧支撑初始算子
$$
 D=\sqrt2(\bar\partial+\bar\partial^*).
$$
Ricci-flat Kähler 情形有 $D^2=\nabla^*\nabla$。例如用典范 $\mathrm{Spin}^c$ 结构的 Lichnerowicz 公式，标量曲率和反典范行列式连接曲率都为零。因而 $\|Dv\|_2^2=\|\nabla v\|_2^2$ 在紧支撑光滑形式上成立。

证明 $D$ 本质自伴。若 $D^*u=\pm i u$，则 $u\in L^2$ 在 $U$ 上光滑，$\nabla^*\nabla u=-u$。Kato 不等式给 $w=|u|$ 满足 $\Delta w\ge w$，零点处可用 $(|u|^2+\tau^2)^{1/2}$ 后令 $\tau\downarrow0$。对任一非负紧支撑 Lipschitz 截断 $\psi$，其 Laplacian 有界，先在 $U$ 上以 $\psi\chi_\delta$ 测试，得
$$
             \int_U w\psi\chi_\delta\le\int_U w\Delta(\psi\chi_\delta).
$$
这种测试可先用 $w$ 的光滑正则化分部积分。由 (4)，含 $\Delta\chi_\delta$ 的项以 $\|w\|_{L^2(\cup_i10B_i)}O(1)$ 控制，交叉项也消失。故 $\int w\psi\le\int w\Delta\psi$。取半径 $s$ 的上述球截断，记 $I(s)=\int_{B(o,s)}w$，则
$$
 I(s)\le Cs^{-2}I(2s)\le C's^{-4}I(4s)
              \le C''s^{-1}\|w\|_2 .
$$
送 $s\to\infty$ 得 $w=0$，两个缺陷空间均平凡。

由此，任何 $v\in L^2$ 若 $Dv\in L^2$ 在 $U$ 上按分布成立，就属于紧支撑光滑形式的图闭包，因而也属于以 $\|v\|_2+\|\nabla v\|_2$ 取的闭包。对确定次数可以只用该次数的形式逼近，因为次数投影与连接交换。

现在用加权空间，令 $T$ 与 $S$ 分别为从次数零到一和从一到二的最大分布 $\bar\partial$ 算子。两者闭、稠定，且 $ST=0$。若 $v\in\operatorname{Dom}T^*\cap\operatorname{Dom}S$，则 $T^*v$ 是分布形式伴随 $\bar\partial_\phi^*v$。由于 $|d\phi|\le a$，
$$
             y=e^{-\phi/2}v\in L^2,\qquad Dy\in L^2
$$
在无权空间成立。事实上共轭后的加权 Dirac 只比 $D$ 多一个由 $\bar\partial\phi$ 的外乘和其伴随构成的有界零阶项。乘积法则可先在 $U$ 的坐标球内用椭圆正则性，由 $Dv\in L^2_{\rm loc}(U)$ 得到 $v\in W^{1,2}_{\rm loc}(U)$ 后应用。上一段给 $y$ 的紧支撑、纯次数一、$W^{1,2}$ 逼近。乘回 $e^{\phi/2}$ 后，在每个紧支撑内再作光滑逼近即可。由有界对数梯度，所得序列在加权联合图范数中收敛到 $v$。这证明 (1) 从紧支撑形式延至所需定义域，不以 $U$ 完备为假设。

## 平坦商锥的纯幂权

在 $P$ 上用 $r=|z|$ 表示到锥顶距离，本节 $z=(z_1,z_2,z_3)$ 为全体欧氏坐标。用 $\psi=a\log r^2$，记
$$
 Q_{\rm cone}(v)=\int (|\bar\partial v|^2+|\bar\partial_\psi^*v|^2)r^{-2a},
 \qquad N_{\rm cone}(v)=\int |v|^2 r^{-2a-2}.
$$
对支撑在任一有界闭环 $0<c\le r\le C<\infty$ 上的 $W^{1,2}$ 形式，有与环无关的
$$
                      Q_{\rm cone}(v)\ge\kappa_a N_{\rm cone}(v),
                       \qquad \kappa_a>0.                     \tag{5}
$$
这是 [Sun–Zhang, Proposition 2.2](https://arxiv.org/pdf/2610.29891v1#page=6) 在本处的特殊情形。以下给出直接核验。提升到 $\mathbf C^3$ 后常数不变。非平凡群的固定子空间实余维四，有有限 $W^{1,2}$ 范数的系数可跨它延拓。检验弱导数时插入半径 $\delta$ 的管截断，其梯度在定球上的 $L^2$ 范数是 $O(\delta)$。再用普通欧氏光滑逼近，必要时对群平均。因此可在欧氏穿孔空间上计算。

写 $v=\sum_j u_j\,d\bar z_j$，$u=(u_j)$。欧氏加权 $\bar\partial$ 分部积分公式给出，忽略只取决于范数惯例的固定正因子，
$$
 Q_{\rm cone}(v)\asymp
 \int_{\mathbf C^3} \left(\sum_{i,j}|\partial_{\bar z_i}u_j|^2
                  +a r^{-2}|\Pi_{z^\perp}u|^2\right)r^{-2a} .
$$
第二项来自 $\partial\bar\partial\log r^2$ 的横向正特征值。令 $\xi=z/r$，$\mathcal R$ 为单位球面上 $\xi\mapsto e^{i\theta}\xi$ 的生成向量场，$\bar\partial_b$ 为标量函数的复切向反全纯导数。由 $\sum\bar z_i\partial_{\bar z_i}=(r\partial_r+i\mathcal R)/2$，径向与复切向正交分解给出
$$
 \sum_i|\partial_{\bar z_i}u|^2
   =r^{-2}\left(\tfrac14|(r\partial_r+i\mathcal R)u|^2
                            +|\bar\partial_bu|^2\right).
$$
置 $t=\log r$、$b=a-2$、$u=r^b h(t,\xi)$。于是 $N_{\rm cone}$ 对应于 $\int |h|^2dt\,d\xi$。因 $b+i\mathcal R$ 自伴，$\partial_t h$ 与 $(b+i\mathcal R)h$ 的实交叉项积分为零，故 $Q_{\rm cone}$ 控制
$$
 \int_{\mathbf R\times S^5}\left(
 \tfrac14|\partial_t h|^2+\tfrac14|(b+i\mathcal R)h|^2
             +|\bar\partial_b h|^2+a|\Pi_{\xi^\perp}h|^2\right).
$$
这里 $\bar\partial_b$ 的下标沿用 CR 算子的通常记号，与数值 $b$ 无关。球面上的后三项给正谱隙。确实，一阶系统 $(i\mathcal R,\bar\partial_b)$ 对非零实余切向量的主符号单射，故由椭圆估计与紧嵌入只需排除共同核。若 $h(\xi)$ 在核中，$u=r^b h(\xi)$ 在穿孔 $\mathbf C^3$ 上全纯，且 $u=zF$。逐个非零坐标相除给次数 $b-1=a-3$ 的全纯 $F$。Hartogs 延拓至零点后，非零齐次函数的次数须为非负整数，矛盾。这也处理 $a=1,2$。从而得到 (5)。

## 极限中的质量与权重

在任何固定有界区间内，若一列权 $\psi_j$ 一致有界、一致 Lipschitz，且一形式 $v_j$ 的局部 $L^2$ 范数与局部加权能量有界，则在稍小区域上有一致 $W^{1,2}$ 界。此处 $v_j$ 在 $U$ 内紧支撑，用内部截断 $\zeta$ 后，由
$$
 \|\nabla(\zeta v_j)\|_2^2=\|D(\zeta v_j)\|_2^2
 \ \le\ C\int_{\operatorname{supp}\zeta}
       \left(|\bar\partial v_j|^2+|\bar\partial_{\psi_j}^*v_j|^2+|v_j|^2\right)
$$
即得，常数容许依赖截断与权重界。截断可为 Lipschitz，因在每个 $v_j$ 的实际紧支撑上可平滑逼近。再由 (3) 和 Kato 不等式有局部一致 $L^3$ 界。

在趋于 $P$ 的尺度上，通过正则紧集的光滑收敛和 Rellich 紧性，可取子列在这些紧集上弱 $W^{1,2}$、强 $L^2$ 收敛到 $v_\infty$。没有 $L^2$ 质量逃向锥的奇异轴。事实上，在固定球中先取与整球的体积之差至多为 $\varepsilon$ 的正则紧区域，体积收敛保证近似空间未被对应区域覆盖的部分也只有 $O(\varepsilon)$ 体积，其上 $\int |v_j|^2=O(\varepsilon^{1/3})$。球面和环边界都是零测集。因而在有局部控制的定球和定环上，乘一致收敛有界权因子后仍有平方范数收敛。极限有局部有限的 $W^{1,2}$ 范数，提升后可如上跨过固定轴。

若 $\psi_j$ 局部一致收敛到 $\psi_\infty$，则加权能量下半连续。对伴随项，直接以紧支撑光滑测试函数 $q$ 使用
$$
 \int\langle\bar\partial_{\psi_j}^*v_j,q\rangle e^{-\psi_j}
          =\int\langle v_j,\bar\partial q\rangle e^{-\psi_j} .
$$
右端可取极限，左端的弱极限由此确定。对 $\bar\partial v_j$ 用通常弱导数收敛，最后穷竭正则集即可。整个过程既不需要原空间距离的 Hessian 估计，也不需要从 Lipschitz 函数的一致收敛推出梯度的一致收敛。

## 外环与整体强制估计

固定 $A>1$。存在 $T_A$，使 $R\ge1,\ T\ge T_A$ 时，支撑在 $Te^{-A}<r_R<Te^A$ 的紧支撑光滑形式满足
$$
                        Q_R(v)\ge\tfrac12\kappa_a N_R(v).       \tag{6}
$$
否则有 $T_j\to\infty$ 的反例。改用 $g_{R_jT_j}$，写 $\rho_j=r_{R_jT_j}$，$s_j=T_j^{-2}+\rho_j^2$。在新度量中用 $\psi_j=a\log s_j$ 取代 $\phi$，用 $s_j^{-1}$ 取代 $N_R$ 中的分母倒数。两个泛函的旧值都是新值的 $T_j^{2-2a}$ 倍。归一化新的 $N$ 为一。支撑在固定闭环 $e^{-A}\le\rho_j\le e^A$，权在稍大环上满足上一节全部条件。因 $R_jT_j\to\infty$，取极限得到 $P$ 上环内支撑的 $v_\infty$，纯幂权的 $N_{\rm cone}=1$，$Q_{\rm cone}\le\kappa_a/2$，与 (5) 矛盾。

取 $\chi\in C_c^\infty((-1,1))$ 满足 $\int\chi^2=1$，令 $\chi_t=\chi((\log r_R-t)/A)$。则
$$
 \int\chi_t^2\,dt/A=1,\qquad
 \int |d\chi_t|^2\,dt/A\le C/(A^2r_R^2)
$$
在 $r_R>0$ 成立。若 $v$ 支撑在 $r_R>K>\max(1,e^A T_A)$，在 $\chi_tv\ne0$ 时可用 (6)。对 $t$ 积分，能量中的交叉项由 $\int\chi_t d\chi_t\,dt=0$ 消去，得
$$
                 \tfrac12\kappa_a N_R(v)\le Q_R(v)+C A^{-2}N_R(v).
$$
先定足够大 $A$，再定 $K$，得外部强制估计。用在 $r_R\le K$ 取零、$r_R\ge2K$ 取一、梯度至多 $2/K$ 的截断乘任意 $v$，便有
$$
 N_R(v)\le C_a\left(Q_R(v)+
       \int_{r_R\le 2K}|v|^2(1+r_R^2)^{-1}e^{-\phi}\,d\mu_R\right).  \tag{7}
$$

若 (1) 失败，可取 $R_j\to\infty$ 且 $N_{R_j}(v_j)=1,\ Q_{R_j}(v_j)\to0$。由 (7) 和质量收敛，极限 $v_\infty$ 在 $P$ 上非零，并满足
$$
 \bar\partial v_\infty=0,\qquad
 \bar\partial_{\phi_\infty}^*v_\infty=0,\qquad
 \int_P |v_\infty|^2(1+r^2)^{-1}e^{-\phi_\infty}\le1,\qquad
 \phi_\infty=a\log(1+r^2).
$$
提升后的方程在全欧氏空间成立，因为系数跨轴为 $W^{1,2}_{\rm loc}$。用半径 $T,2T$ 之间过渡的截断乘 $v_\infty$。$\phi_\infty$ 的 Levi 形最小特征值为 $a/(1+r^2)^2$，由欧氏加权分部积分公式
$$
 a\int_{r\le T}\frac{|v_\infty|^2}{(1+r^2)^2}e^{-\phi_\infty}
 \ \le\ C\int_{T<r<2T}\frac{|v_\infty|^2}{1+r^2}e^{-\phi_\infty}
 \longrightarrow0 .
$$
因此 $v_\infty=0$，矛盾。(1) 及其联合定义域版本得证。

## 解方程与调和延拓

设 $P_0$ 为加权空间到 $\ker S$ 的正交投影。对 $v\in\operatorname{Dom}T^*$，因 $\operatorname{im}T\subset\ker S$，有 $P_0v\in\operatorname{Dom}T^*$ 且 $T^*P_0v=T^*v$。故对 $\alpha\in\ker S$，
$$
 |\langle\alpha,v\rangle_\phi|^2
 =|\langle\alpha,P_0v\rangle_\phi|^2
 \le C_a\|\sqrt{1+r_R^2}\,\alpha\|_\phi^2\|T^*v\|_\phi^2 .
$$
在 $\operatorname{im}T^*$ 上表示此有界泛函得到 $u$，因 $T$ 闭有 $Tu=\alpha$，并给 (2)。

以下给出穿越奇点所需的局部估计。若 $h$ 在一个球的正则部分全纯，且局部平方可积至奇异集，则
$$
 \sup_{B(x,s)\cap U}|h|+s\sup_{B(x,s)\cap U}|\nabla h|
   \le C\left(\fint_{B(x,4s)}|h|^2\,d\mu\right)^{1/2} ,         \tag{8}
$$
这里四倍球应在定义域内。常数在全体尺度上统一。为说明其适用性，先有 $Dh=0$。用球内任一紧支撑 Lipschitz 截断 $\zeta$ 乘后，$D(\zeta h)$ 在 $U$ 上为 $L^2$。本质自伴性即给 $\zeta h$ 属于前述一阶闭包和通常的内部 Caccioppoli 估计。特别 $dh$ 局部平方可积。其次，$\beta=\bar\partial\bar h$ 满足 $D\beta=0$，因 $\bar h$ 调和。用同一论证，$\beta$ 也局部属于该一阶闭包。

Kato 不等式给 $|h|,|\beta|$ 在 $U$ 上弱次调和。以 (4) 的截止乘测试函数，再令 $\delta\to0$，其交叉项由局部 $L^2$ 导数与 $\|\nabla\chi_\delta\|_2\to0$ 消去。因此两个标量在全球上仍弱次调和，同样 $h$ 在全球上弱调和。可用有界 Sobolev 测试函数，由截断和一阶闭包逼近得到。由 (3) 作 Moser 迭代，对非负的这两个次调和函数 $v$ 有
$$
 \|v\|_{L^{3p/2}(B(x,t))}
 \le \left(Cp^2/(s'-t)^2\right)^{1/p}
          \|v\|_{L^p(B(x,s'))},\qquad 2\le p,\quad t<s' .
$$
这是用 $\zeta^2v^{p-1}$ 测试并对 $\zeta v^{p/2}$ 用 (3) 所得，未有界时先在大值处线性延拓幂函数的能量测试，或用 $v\min(v,L)^{p-2}$ 后让 $L\to\infty$。取 $p=2(3/2)^i$、半径从 $2s$ 递降至 $s$，再对 $\beta$ 用 $h$ 的 Caccioppoli 估计，得 (8)。由 [Colding–Naber, Theorem 1.5](https://arxiv.org/pdf/1102.5003#page=4)，两正则点可由正则极短线连接。故梯度上界在稍小球上给距离 Lipschitz 界，$h$ 唯一连续延拓到奇点，并保有局部 Lipschitz 性质。

## 轴坐标及其它齐次函数

设 $F$ 如结论 3。提升到欧氏覆盖后，Hartogs 延拓说明它是 $\Gamma$ 不变齐次多项式，$\lambda$ 为非负整数。取 $\lambda+3<a<\lambda+3+\epsilon$ 且非临界。在 $P$ 上，对 $F$ 先乘径向截断 $\eta_M$，在 $r\le M$ 为一、$r\ge2M$ 为零，梯度至多 $C/M$。再乘横向截断 $\theta_\delta$，在离固定轴距离小于 $\delta$ 时为零，大于 $2\delta$ 时为一，梯度至多 $C/\delta$。令 $F_{M,\delta}=\eta_M\theta_\delta F$。有
$$
 \int_P (1+r^2)^{1-a}|\bar\partial F_{M,\delta}|^2
        \le C_F M^{2\lambda+6-2a}+C_{F,M}\delta^2 .
$$
第二项用了定球内轴管体积 $O_M(\delta^4)$。先送 $M\to\infty$，每次再选足够小的 $\delta$，同时得到 $F_{M,\delta}\to F$ 在 $L^2((1+r^2)^{-a})$ 中成立。

这些截断函数紧支撑于 $P_{\rm reg}$。沿给定序列的光滑收敛移至 $U$，在坐标像外取零。每个固定截断的支撑可取在转移开集的内部，故无边界跳跃。对角选择得光滑函数 $G_j$，在正则紧集上趋于 $F$，
$$
 \sup_j\|G_j\|_{\phi_{R_j,a}}<\infty,\qquad
 \|\sqrt{1+r_{R_j}^2}\,\bar\partial G_j\|_{\phi_{R_j,a}}\longrightarrow0 .
$$
由 (2) 解 $\bar\partial u_j=\bar\partial G_j$，使 $\|u_j\|_{\phi_{R_j,a}}\to0$。则 $f_j=G_j-u_j$ 在 $U$ 上全纯，有一致的加权平方范数界。由 (8) 它在整个 $W$ 上有局部 Lipschitz 弱调和代表，且对 $T\ge1$，
$$
 \sup_{r_{R_j}\le T}|f_j|
   +T\sup_{\{r_{R_j}\le T\}\cap U}|\nabla f_j|_{g_{R_j}}
           \le C T^{a-3}.                                     \tag{9}
$$
这给所述全局增长。在锥正则紧集上，局部 $L^2$ 极限是 $F$，故由光滑椭圆内部估计光滑收敛。由 (9) 的局部一致 Lipschitz 界和锥正则点稠密，收敛扩展为每个固定球上的一致收敛，包括奇异轴和锥顶。这里不需要在奇异轴上先把未经修正的 $G_j$ 一致逼近 $F$。

当 $F=z$ 是单位轴坐标时，减去 $f_j(o)\to0$。对每个固定 $T\ge1$，在 $4T$ 球上的一致收敛给出充分大的 $j$ 时 $\sup_{B_{4T}}|f_j|\le5T$，故再用 (8) 在 $T$ 球上的梯度界为绝对倍常数，与 $T$ 无关。让 $T$ 沿整数缓慢增大即可同时取得 $T_j\to\infty$、球内误差趋零和一致梯度上界。若只指定放大尺度而未预选极限标识，可先取任意收敛子列。由于所有极限都在上述范围，任何固定精度和有限球半径的存在性对充分大的每个尺度成立，坐标方向按该尺度所取的 Kähler 逼近选择。

在 $g_{R_j}$ 中取 $\beta_j=\bar\partial\bar f_j$。它在每个固定球上有一致上界，且 $|\beta_j|^2$ 在 $L^1$ 中趋于常数 $c=|\bar\partial\bar z|^2$。后者用正则紧集上的光滑收敛及余下体积任意小。又 $D\beta_j=0$，故 $\Delta|\beta_j|^2=2|\nabla\beta_j|^2$。如 (8) 的证明，$\nabla\beta_j$ 局部平方可积。因 $\beta_j$ 局部有界，在弱式中插入 (4) 的截断后，含 $\nabla\chi_\delta$ 的项趋零。于是对半径 $T$ 的上述球截断 $\psi_j$，
$$
 2\int_{B_T\cap U}|\nabla\beta_j|^2\,d\mu_{R_j}
 \le\int_W (|\beta_j|^2-c)\Delta\psi_j\,d\mu_{R_j}
 \longrightarrow0 .
$$
第二次分部积分用 $|\beta_j|^2\in W^{1,2}_{\rm loc}$ 和截断的有界弱 Laplacian。由于 $\beta_j=d\bar f_j$，这就是固定球上的 Hessian 估计。

## 固定一个全局轴函数

若所有无穷远锥的群均非平凡，记 $\mathcal A_{<2}$ 为 $U$ 上全纯、连续延拓至 $W$、对某个 $b<2$ 增长为 $O((1+d(o,\cdot))^b)$ 的函数空间。则
$$
                        \dim_{\mathbf C}\mathcal A_{<2}=2 .
$$
这里按函数值的复维数计。令 $M_h(s)^2=s^{-6}\int_{B(o,s)}|h|^2\,d\mu$。对固定 $1<\nu<2$，有 $s_\nu$ 使所有 $s\ge s_\nu$ 及上述函数满足
$$
 M_h(2s)>2^\nu M_h(s)\quad\Longrightarrow\quad
 M_h(4s)>2^\nu M_h(2s).
$$
否则，取反例 $s_j\to\infty$，在 $g_{s_j}$ 中以 $M_h(2s_j)$ 归一化。由 (8) 和四倍球的积分界，在半径四的开球内取局部一致极限 $H$，它提升为整个欧氏四倍开球上的全纯函数。由体积收敛及外球的下半连续性，
$$
 M_H(2)=1,\qquad M_H(1)\le2^{-\nu},\qquad M_H(4)\le2^\nu.
$$
按齐次展开和不同次数正交，$M_H(t)^2=\sum_{m\ge0}c_m t^{2m}$，$c_m\ge0$。故 $\log M_H$ 关于 $\log t$ 凸，以上三式迫使两段斜率均为 $\nu$ 且函数齐次，违反次数为整数。

现取 $\mathcal A_{<2}$ 的任一有限维子空间，取 $\nu$ 严格大于其一组基的所有增长指数且 $1<\nu<2$。若在某个 $s\ge s_\nu$ 有上述严格增长，则在所有加倍尺度均有，矛盾。因此该子空间在这些尺度上有统一上倍增界 $2^\nu$。对 $s_j\to\infty$ 取关于 $M_h(s_j)$ 的正交规范基。由倍增和 (8) 同时取出在锥上收敛的子列，极限在单位球上仍正交规范，且全局至多 $\nu$ 次增长。提升至欧氏覆盖后由 Cauchy 估计为仿射函数。非平凡 $\Gamma$ 的不变仿射函数仅由常数和轴坐标张成，故维数至多二。上节构造取 $0<\epsilon<1$ 给出等号。

故可取一个固定非零 $f\in\mathcal A_{<2}$ 满足 $f(o)=0$，所有充分大尺度上选出的近轴函数在减常数后均是它的复数倍。取任意小的 $\epsilon>0$ 重复构造可知同一个 $f$ 具有 $O_\epsilon((1+d(o,\cdot))^{1+\epsilon})$ 的增长。结论未指定该倍数恰为 $R^{-1}$。
