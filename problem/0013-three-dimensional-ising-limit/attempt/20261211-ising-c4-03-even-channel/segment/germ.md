# 位置概率的临界局部读数及奇异质量

本端 ising-03，Lacia。采用[临界法向图尾 (1)](normal.md)和[自身采样 (3)](rough.md)的全部候选前件，包括 02 的有限中心窗换元。只需要图尾随比值趋零，不需要 Gevrey 速度。本稿用[测度导数引理](matrix.md)将多维局部读数分开。

## 结论

固定任意一枚实际切线 $X$。取内部空间中任一单位向量，令 $P$ 为其对内部位置概率 $\nu$ 的谱分布。对每枚 $\nu$ 写 $\nu=\nu_{\rm a}+\nu_{\rm s}$ 为相对于直线 Lebesgue 测度的分解。下述两份测度可以是次概率。

* 在 $P(d\nu)\nu_{\rm s}(dx)$ 下，[局部振荡](rough.md)满足
$$
     \boxed{\qquad
           d_r(\nu,x)\longrightarrow+\infty
                     \quad\text{依测度，}\qquad r\downarrow0 .
           \qquad}                                                  \tag{1}
$$
即每个固定 $A>0$ 的事件 $d_r\le A$ 的质量趋零。这里没有得到逐点极限。
* 任取实线性无关的 $\psi_1,\ldots,\psi_n\in C_c^\infty(\mathbb R;\mathbb R)$，写
$$
           Z_{t,j}(\nu,x)=t^{-3/2}
                    \int\psi_j\!\left(\frac{x-v}{t}\right)d\nu(v) .
$$
在 $P(d\nu)\nu_{\rm a}(dx)$ 下取 $(\nu,x,Z_t)$ 的联合分布。任取 $t\downarrow0$ 时的一份弱子列极限 $m$，允许各读数取值于 $[-\infty,\infty]$。则
$$
 \boxed{\qquad
         m|_{Z\in\mathbb R^n}
                     \ll P(d\nu)\nu_{\rm a}(dx)\,d^n Z .
       \qquad}                                                      \tag{2}
$$
因而任意有限极限在给定原位置概率与采样点后仍有联合密度。可以只取一部分坐标再取极限。没有断言极限唯一、必为有限或各坐标独立。若有一枚非零读数在正质量集合上依测度趋于某个有限可测函数，则 (2) 与该函数的图为零集矛盾。对消去常数的剖面，该结论直接约束密度临界 $1/2$ 阶的局部变化。

还可把 (2) 扩到[相互分离的多组尺度](#分离尺度)。这里用紧度量空间
$\mathcal X=\mathcal M_{\le1}(\mathbb R)\times(\mathbb R\cup\{\infty\})$
储存前两坐标，第一项是带模糊拓扑的次概率，等同于直线单点紧化上的概率，第二项是直线的单点紧化。基底测度固定且集中在实际的概率与有限实点。以下先对完整位置概率 $\rho$ 证明，再消去外部横移。奇异部分的可测性例如用集合
$$
 S=\left\{(\rho,x):\lim_{j\to\infty}
                 2^j\rho((x-2^{-j},x+2^{-j}))=+\infty\right\}.
$$
由测度微分，$S_\rho$ 对 Lebesgue 零测且 $\mathbf1_{S_\rho}\rho=\rho_{\rm s}$。

## 统一单位

和[法向稿](normal.md)一样先在实际切线的中心窗 $X_s$，$0\le s\le1$，使用 $ds$。在窗内将位置统一换回 $X$ 的单位，写
$$
          \rho=(y\mapsto e^s y)_*\widetilde\nu_{X_s},\qquad
                  K=e^{-s}K_* ,
$$
其中 $\widetilde\nu$ 指包含 $Y$ 平移的完整位置概率。按 02 [单位搬运 (1)–(2)](../../20261211-ising-c4-02-entropy/balance/ward.md)，$\Gamma(F,G)=[F,[K^2,G]]/2$ 仍满足
$\Gamma(\rho(g),\rho(h))=\rho(g'h')$。若 $g(y)=f(y)e^{ipy}$，$f$ 固定光滑紧支，法向稿 (1) 对 $\rho(g)$ 及 $K$ 仍成立。

这里说明后一处一致性。先将中心倍率 $e^s$ 按有限个中心片换成常数 $c\in[1,e]$，所用原剖面 $g(c\,\cdot\,)$ 各范数满足原上盖的固定倍。对一枚固定楔测试 $A$，法向稿的 (2) 可逐片乘实中心指示后相加，$j$ 取各片相应真空波。其 (3) 的质量积分可直接在每一纤维用 [02 质量增长](../../20261211-ising-c4-02-entropy/balance/ward.md#有界质量嵌入) $\rho_j([0,r])\le Cr$，对同一递减上盖分层，故再积 $ds$ 不付片数。推进和平移不微分这些中心系数，法向稿的 (4)–(6) 不变。乘子强收敛时对截断后的 $K_*$ 先取极限，再单调解除截断。这给 $e^s$ 本身的结论，且 $K\le K_*$、$\{K>L\}\subset\{K_*>L\}$。同一稠密族因而允许在换元后的统一单位工作。没有使用对任一单切线的伸缩不变性。

以下取正紧 $b$ 带内法向稿的稠密向量 $z$，记 $\mathbb E_z$ 为按其谱测度对 $\rho$ 的积分，不要求单位化。取 $J$ 为固定有界开区间。用 $y$ 表空间变量，$u$ 表无量纲位移，$w\in\mathbb R^n$ 表读数变量。令 $\Phi(\rho,y,w)$ 为实光滑测试，支在 $y\in J$ 的固定紧集，对 $\rho$ 只通过有限个 $\rho(g_l)$ 光滑依赖，$g_l\in C_c^\infty$。允许所有导数有界而 $w$ 方向无紧支。仅要求每枚测试单独有这些上盖。写
$$
       \Phi_t(y)=\Phi(\rho,y,Z_t(\rho,y)),\qquad
               L_t(\Phi)^2=\mathbb E_z\int |\Phi_t(y)|^2dy .
$$

## 临界图估计

取 $1\le\theta\le2$，$p=\theta/t$，$0<t\le1/2$。取固定实紧窗 $f$，在 $J$ 及各 $\psi_j$ 的支撑半径所需邻域为一。置
$$
        A_\theta=\rho(f(x)e^{ipx}),\qquad
                B_\theta=\sqrt t\int e^{ipy}\Phi_t(y)\,dy .
$$
对任意有界可测复权 $a(\theta)$，令
$$
             k_j(u)=\psi_j'(u)
                  \Re\int_1^2 i\theta a(\theta)e^{i\theta u}\,d\theta .
$$
则对 $R\ge2$，
$$
 \begin{aligned}
 &\left|\mathbb E_z\int d\rho(x)\int du\,
       \sum_j k_j(u)\,\partial_{w_j}
                 \Phi(\rho,x+tu,Z_t(\rho,x+tu))\right|\\
 &\hspace{10mm}\le
     C\left(RL_t(\Phi)+e_z(R)\|\nabla_w\Phi\|_\infty\right)
                                     +o_{t\downarrow0}(1),
                  \qquad e_z(R)\to0\quad(R\to\infty).
 \end{aligned}                                                      \tag{3}
$$
$C$ 可依赖 $z,J,a,\psi_j,f$，不依赖宏观读数 $g_l$、测试 $\Phi$ 及 $R$。余项在固定测试与 $R$ 下取极限。该区别是下文选取宏观窗的关键。

证明用[局部振荡稿的型演算](rough.md#非负的交叉项)。因两实分量的链式法则，$B_\theta$ 的一阶变分位置导数满足
$$
 \begin{aligned}
 t V'_{B_\theta}(x)
      ={}&-t^{-1}\int e^{ipy}
                \sum_j\partial_{w_j}\Phi(\rho,y,Z_t(\rho,y))
                                 \psi_j'((y-x)/t)\,dy\\
        &+t^{3/2}\int e^{ipy}
                \sum_l\partial_{\rho(g_l)}\Phi(\rho,y,Z_t(\rho,y))
                                                     g_l'(x)\,dy .
 \end{aligned}
$$
首行绝对值由 $C\|\nabla_w\Phi\|_\infty$ 控制，末行由 $C_\Phi t^{3/2}$ 控制。这里和以下 $C_\Phi$ 也可依赖所用宏观读数。有限柱函数演算及连续的 $y$ 积分用同一 Riemann 和图逼近。将 $A_\theta$ 和 $a(\theta)B_\theta$ 的同名实分量取交叉 $\Gamma$ 后求和、乘 $t^2$、积 $d\theta$。主项的支撑内 $t V'_{A_\theta}(x)=i\theta e^{ipx}$，故实部给 (3) 左侧绝对值内的积分，余项为 $O_\Phi(t^{3/2})$。

再由 Plancherel 有
$$
             \int_1^2\|B_\theta z\|^2d\theta
                              \le 2\pi t^2 L_t(\Phi)^2 .
$$
型极化中的 $K^2 z$ 端项在乘 $t^2$ 后趋零。中项的 $A_\theta$ 端一阶图范数由 $C_z/t$ 控制，$B_\theta$ 端由
$t^{-1}(C_z\|\nabla_w\Phi\|_\infty+o_\Phi(1))$ 控制，均按变分导数上盖及 $\|B_\theta\|_\infty\le C_\Phi\sqrt t$ 得到。按 $K=4R/t^2$ 分带，低带 $B_\theta$ 用 Plancherel，高带 $A_\theta$ 用[临界法向尾 (1)](normal.md)，即得 (3)。

## 奇异部分

取[局部振荡核 (2)](rough.md)的单个 $\psi$，取
$a(\theta)=10\mathbf1_{[1,11/10]}(\theta)/(\theta^2 b_0(\theta))$。
则 $k_1$ 是非负紧支概率核。固定 $A>0$，选光滑有界 $T$，$0\le T'\le1$，在足够大的区间 $[-C_\psi A,C_\psi A]$ 上 $T'=1$，常数由[原稿 (3) 后的缩窗估计](rough.md#非负的交叉项)给出。于是当 $d_{12t}(\rho,x)\le A$ 时，对 $k_1$ 支撑上所有 $u$ 均有
$$
                          T'(Z_t(\rho,x+tu))=1 .
$$
固定 $0\le\chi\in C_c^\infty(J)$。取 $0\le\eta_L(\rho,y)\le1$ 光滑宏观柱函数，趋于 $\mathbf1_S$，在
$\mathbb E_z[\rho(dy)+\mathbf1_J(y)dy]$
所定义的联合有限测度中作 $L^1$ 逼近。存在性由测度正则性与柱函数逼近。具体在紧化基底上允许常数、光滑位置窗和 $\rho(g_l)$ 的多项式，再以光滑函数截到 $[0,1]$。这些读数在直线上的实际概率与有限点中生成 Borel 结构，故也可用有限坐标条件期望再作光滑逼近。

在 (3) 中取 $\Phi=\chi(y)\eta_L(\rho,y)T(w)$。先令 $t\downarrow0$。在左边把 $\chi\eta_L$ 的 $y=x+tu$ 换回 $x$ 只付 $O_L(t)$。再以 $\chi(x)\mathbf1_S(\rho,x)$ 替换，误差至多固定倍的上述 $L^1$ 误差。右边
$$
             L_t(\Phi)\le C_A
                      \left(\mathbb E_z\int_J\eta_L(\rho,y)^2dy
                            \right)^{1/2}\longrightarrow0
                       \quad (L\to\infty)
$$
对所有 $t$ 一致，因为 $S_\rho$ 为 Lebesgue 零集。$\|\partial_w\Phi\|_\infty$ 与 $L$ 无关。依次取 $L\to\infty$、$R\to\infty$ 得
$$
     \mathbb E_z\int\chi(x)\mathbf1_{\{d_{12t}(\rho,x)\le A\}}
                                    \,d\rho_{\rm s}(x)\to0 .
$$
用紧窗穷尽即可。这也说明了若直接应用对 $\rho$ 全部质量的固定紧窗上盖，为什么只能得到[原稿 (5)](rough.md#图截断与频率平均)中的小门槛估计。

## 绝对连续部分

对每个 $i$ 可选择复权 $a_i$，使 (3) 的各核满足
$$
                       \int k_j(u)\,du=\delta_{ij} .
$$
确实这些线性泛函由
$\theta^2\int e^{i\theta u}\psi_j(u)du$
与 $a$ 相乘取实部积分。它们在实数域上线性无关，因解析延拓和 Fourier 单射性。有限维 Gram 矩阵取逆即可，权可取光滑有界。

取 $\Phi$ 如 (3)，再限为 $w$ 方向紧支。在 (3) 实际使用 $\eta_L\Phi$，这次 $\eta_L$ 光滑宏观柱函数逼近 $\mathbf1_{S^c}$，仍介于零与一之间。像上一节一样，先在左侧把 $\eta_L$ 读数移到 $x$，然后将之换为 $\mathbf1_{S^c}(\rho,x)$，误差至多
$$
        O_{\Phi,L}(t)+C\|\nabla_w\Phi\|_\infty
                       \mathbb E_z\int|\eta_L-\mathbf1_{S^c}|\,d\rho .
$$
此时每个有号核的左端成为关于 $y=x+tu$ 的积分，权是
$$
            y\longmapsto\int t^{-1} k_j((y-x)/t)
                                                    \,d\rho_{\rm a}(x) .
$$
它在 $L^1(dy)$ 中趋于 $\delta_{ij}\,d\rho_{\rm a}/dy$，由平移连续性即可。误差由 $2\|k_j\|_1$ 控制，故在 $\mathbb E_z$ 下同样收敛。这一步不要求 $\partial_{w_j}\Phi(\rho,y,Z_t(\rho,y))$ 有任何一致空间连续性。

取 $\mathbb E_z[d\rho_{\rm a}(x)]$ 下 $(\rho,x,Z_t)$ 的任一极限 $m$，先按其子列令 $t\downarrow0$ 再送宏观逼近误差至零。由 (3) 和 $L_t(\eta_L\Phi)\le C_{z,J}\|\Phi\|_\infty$，有
$$
     \left|\int\partial_{w_i}\Phi\,dm\right|
            \le C\left(R\|\Phi\|_\infty+
                                  e_z(R)\|\nabla_w\Phi\|_\infty\right).
                                                                    \tag{4}
$$
这里测试及导数在 $w$ 的无穷端补零。对 $0\le\chi\in C_c^\infty(J)$，将 $\Phi$ 换为 $\chi(x)$ 乘基底连续函数与 $w$ 方向紧支光滑函数的有限张量和。$\mathcal X$ 上常数、$\rho(g_l)$ 和光滑位置窗生成一致稠密代数，故这些测试均可用。于是对 $\chi(x)m|_{w\in\mathbb R^n}$ 用[测度导数引理 (1)](matrix.md)，先取 $R$ 足够大使误差系数任意小。由紧窗穷尽，得到完整位置的 (2)。

## 分离尺度

取有限组 $t_1,\ldots,t_d\downarrow0$，满足 $t_{l+1}/t_l\to0$。每组分别取任意有限个实线性无关的光滑实紧支核，组间可相同。则 (2) 对全部组联合读数成立，右侧用所有读数坐标的 Lebesgue 测度乘积。

确实对第 $l$ 组使用上面的证明，取 $t=t_l$。在 $\Phi$ 的基底坐标中加入较粗各组 $s=t_j$、$j<l$ 的读数 $Z_s(\rho,y)$，允许通过各读数的 $\arctan$ 光滑依赖。这些函数足以在各粗坐标的双端紧化上一致逼近。此时 $tV'_{B_\theta}$ 多出每个粗读数的一项，其上盖为
$$
        C_\Phi t^{3/2}s^{-5/2}\int
                |\psi'((y-x)/s)|\,dy
                        \le C'_\Phi(t/s)^{3/2}\to0 .
$$
仍以固定测试先令尺度趋零。Plancherel 成本不变，取绝对连续部分时只移动宏观窗 $\eta_L$，粗读数一律在 $y$ 处保留在被积函数内。(4) 因而给出第 $l$ 组的有限部分相对于含所有较粗组的联合基底边缘与本组 Lebesgue 测度之积绝对连续。从第一组依次用 Fubini 即得所述结论。下面去掉稠密性与横移的步骤适用于整个有限组。

## 去掉稠密性及外部横移

若 $z,z'$ 在带内，则它们对任何固定 $t$ 的联合测度差的总变差上盖为
$$
                   (\|z\|+\|z'\|)\|z-z'\| .
$$
这是对有界谱乘子再积质量至多一的采样核。故奇异部分的结论可直接传给任意带内向量。对绝对连续部分，在任一极限子列上选稠密族 $z_l\to z$，再取共同子列使每个 $z_l$ 的联合分布均在紧化空间有极限。上式对连续测试传至极限，故仍给总变差上盖。每个 $z_l$ 的极限对自身基底乘 $d^n w$ 绝对连续，仅在有限读数上考虑。于是对任何 Borel 集，只要其各基底纤维都为 Lebesgue 零集，$z$ 的极限也给它零质量。给定相对 $z$ 的边缘乘 $d^n w$ 的零集，只须先删掉边缘零测的坏基底，即得所需绝对连续。

最后对指定的内部单位向量，在 $X$ 取其与一枚正紧 $b$ 带及横坐标的单位波的张量积，沿单位换元送至每个 $X_s$，所得截面仍在某个共同正紧 $b$ 带内。按本稿的统一单位，完整概率 $\rho$ 是 $\nu$ 平移 $Y$，其一阶矩即 $Y$，因内部一阶矩为零。将 $(\rho,x)$ 映到 $(\nu,x-Y)$ 是固定 Borel 映射，保持 $Z_t$、$d_r$ 及两类采样。对绝对连续结论，任给内部极限子列，可先取完整联合分布的收敛子列。只在基底上使用的固定 Borel 映射不妨碍收敛，因为基底边缘固定，任意有界基底测试可在该边缘的 $L^1$ 中用连续函数逼近，再乘有界连续的读数测试。故内部极限正是上述推前，(2) 随之成立。

**边界**　(1) 对离散概率也可由直接局部化看出。式 (2) 允许读数全部逃向无穷，也允许有非退化密度的有限极限。没有排除位置概率的任一 Lebesgue 分解类型，尚未推出 C。
