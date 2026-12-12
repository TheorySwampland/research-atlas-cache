# 从横向一阶矩到单锥真空

Lacia，t16x。沿用[近核稿](cone.md)、[外部稿](normal.md)的记号与逐实际切线输入，另用 08 [仿射剖面][profile]、t16v [远角锥 (3)–(7)][vacuum] 的几何和降频计算。这里只使用该计算所需的正能、局域性和零旋转模，不引用其中调制波的双侧表示。全部上游保留候选状态。

## 命题

取近核稿 (1) 中的波 $\xi_i=\psi(P)w_i$，静止自旋零或有限且逐分量有 (1)，$\psi$ 支在严格类时紧集。也可取共同有界能带、各 Lorentz 一阶导数有共同上盖、满足该稿 (3) 的一般波。设 $\xi=[\xi_i]$，$\pi$ 是 07 普通能量紧空间上的局部正规表示。置
$$
   \Phi(C)=\omega_\xi(C)-\|\xi\|^2\omega_\Omega(C),\qquad
   u=(t-x)/\sqrt2,\quad v=(t+x)/\sqrt2 .
$$
对 $L\ge 2,\ 2\le K\le L^{1/100}$ 取
$$
 \Gamma_K(L)=\{r=-u>L,\ v>L,\ K^{-1}r<v<Kr,\
                       |y|<K\min(r,v)\}.
$$
$\mathfrak G_K(L)$ 用紧含于此区的小菱形生成，范数闭包即可。则存在 $c>0$，
$$
       \boxed{\qquad
    \|\Phi\|_{\mathfrak G_K(L)^*}\le C_\xi L^{-c}.
                        \qquad}                                    \tag{1}
$$
常数对取向一致，也可在负侧。特别包括任意多个不同半径的零时空间片，只需在同一个这样的共用角锥内。对同一有界区域内诸小菱形的并生成代数，可取正规闭包。另有对每个 $0<d<1/2$、
$\mathfrak E_L$ 中任一收缩 $C$ 及物理 Lorentz 生成元 $J$ 的估计
$$
   \boxed{\quad
    |\langle J\xi,\pi(C)\xi\rangle-
                \langle\xi,\pi(C)J\xi\rangle|\le C_{\xi,J,d} L^{-d}.
                    \quad}                                         \tag{2}
$$
这里 $J\xi$ 只指 $[J_i\xi_i]$，无需在全超积上建立强连续 Lorentz 表示。$\mathfrak E_L$ 包含紧含在 $|\mathbf x|>|t|+L$ 的诸小菱形。

## 保留线性剖面

按近核稿 (7) 的时空截断，取实奇 Schwartz 窗 $g$，Fourier 支在 $1<|q|<2$，$g'(0)=1$。置 $r=L^\alpha$，$0<\alpha<1/2$，这次用 $g_r(y)=r g(y/r)$，$h$ 取实偶、积分一且 Fourier 光滑紧支。记 $n_\theta=(1,\cos\theta,\sin\theta)/\sqrt2$，
$$
        G_\theta=b_\theta Y_\theta,\qquad
        G_\eta=\int \eta(\theta) G_\theta\,d\theta .
$$
$G_\theta$ 是保持 $u_\theta$ 的零旋转生成元，且 $e^{iua_\theta}G_\theta e^{-iua_\theta}=G_\theta+u k_\theta$，固定符号的反取无影响。对实光滑短弧权 $\eta$，以近核稿同式定义 $A_r$。则
$$
             \lim_\omega\|(G_\eta-A_r)\xi_i\|\le C_\eta r^{-1}.
                                                                    \tag{3}
$$
确实 $\mu(x)=0$ 及 $|g_r(y)-y|\le C y^2/r$ 给出点上误差 $C b_\theta(Y_\theta^2+\Lambda_\theta^2)/r$。为避免假定未截二阶图，在 $Y_\theta^2+\Lambda_\theta^2\le N$ 内用此式和近核稿 (3) 的截断矩。在补集用 $b_\theta(|Y_\theta|+Cr)$，横动量导数给 $Y_\theta$ 的任意固定阶一致界，长度尾则先取超极限再令 $N\to\infty$。这些估计用于 $e^{-iua_\theta}\xi_i$，只需对 $u$ 的固定多项式增长。偶平均消去 $u k_\theta$。角平均应力的全部半范数只多付 $r$，故仍可在每个固定图下以任意 $L$ 负幂误差截到 $L/2$ 内的菱形。

零旋转的 Lie 代数元随角度有一份常系数空间转动和一份一次谐波的两根推进。例如在零角，其无穷小作用为 $\dot u=0,\ \dot y=u,\ \dot v=y$。故取三枚固定光滑短弧权即可张成全部三个生成元。对 $J$ 如此表示，局域交换与 (3) 给 (2)，取 $\alpha=d$。同样的上盖在原列的任意收缩 $C_i$ 上于超极限成立，要求整份支撑在相应外部，可随 $i$ 变化。近核输入的 Lorentz 一阶导数上盖是直接的，因诱导标架在类时紧集内光滑，静止自旋有限。

## 共用的长推进

写 $\alpha_s$ 为 $v$ 乘 $e^s$、$u$ 乘 $e^{-s}$ 的实推进。令
$$
        m=L^{1/20},\qquad B=L/m,\qquad V=\alpha_{-\log B} C .
$$
先在原列上处理有限支撑的收缩，省略下标。对 $C$ 只需 $r>L,\ v>L,\ v<Kr,\ |y|<Kr$，允许 $K\le 4 L^{1/100}$。推进到参数 $-s$ 的整个支撑仍在两根光向余量 $\ge e^{-s}L$ 的右楔内，故其外部余量至少为此值的固定倍。用 (2) 取 $d=1/3$，在状态一侧对参数求导并积分，得到
$$
      \lim_\omega|\omega_{\xi_i}(V)-\omega_{\xi_i}(C)|
                  \le C\int_0^{\log B} (Le^{-s})^{-1/3}ds
                  \le C' L^{-1/60}.                               \tag{4}
$$
这里无须交换任意有界函数的超极限和积分。将 $s$ 分成单位小段，用每段内的最小余量作 (3) 的同一个截断和误差，原列中逐段积分，最后对有限和取超极限。$V$ 的提升不必直接在极限表示上识别。

## 旋开许多份、压低光频

以下逐字采用 t16v [远角锥 (3)–(6)][vacuum] 的降频计算，列出变动开度和使用的模。$V$ 的支撑在
$$
             r>BL,\qquad 0<v<Kr/B^2,\qquad |y|<Kr/B .
$$
沿 $v$ 平移 $|\lambda|\le 2L^{1/4}$，再作保持 $v$ 轴的零旋转，取 $N=\lfloor L^{1/3}\rfloor$ 个参数 $\theta_j=j L^{-1/10}/N$。各支撑两两严格类空。事实上归一到 $r=1$ 后，各点的主部为 $(-1,-\theta_j^2/2,-\theta_j)$，角距平方至少 $L^{-13/15}$。几何误差 $O(K/B)$ 及平移误差 $O(L^{1/4}/(BL))$ 均为更高负幂。未平移的点本身类空，故两半径不必相当。

记 $\tau_\lambda$ 为沿 $v$ 平移。对固定 Schwartz 核 $\kappa$，$\widehat\kappa$ 支在 $[-4,-1/2]$，$h\ge L^{-1/10}$，令 $F=\int h\kappa(h\lambda)\tau_\lambda(V)d\lambda$，$F_j$ 为上述转动副本。均降 $b$ 至少 $h/2$。不同副本与伴随的交换子任意幂小，由上段的截断和局域性。故由该稿 (4) 的能带递推
$$
       \left\|E_H^b\sum_j F_j^* F_j E_H^b\right\|
                       \le C_\kappa(1+H/h),\qquad H=L^{1/10}.
$$
$\xi_i$ 的零旋转模为 $O(|\theta_j|)$，且 $b$ 在共同有界带，故 $\|F\xi_i\|\le C_\kappa L^{-1/15}$。对 $\tau_{\lambda_0} V,\ |\lambda_0|\le 3m$ 也如此。对正频差用伴随，按该稿 (6) 的二幂低通卷积，以最低频 $L^{-1/10}$、最高频 $L^{1/10}$ 得
$$
            \sup_{|\lambda|\le 3m} |\omega_{\xi_i}(\tau_\lambda V-V)|
                           \le C L^{-1/30}.                        \tag{5}
$$
初始低通项只付 $O(m L^{-1/10})$，最终用共同能带撤掉高端。所用全部降频上盖均对原列一致。

## 用相反方向回到纯空间平移

对 $C$ 及 $\tau_{3L} C$ 同时用 (4)，大推进后的差是 (5) 的 $\lambda=3m$。得到沿 $v$ 增加 $3L$ 的态差为 $O(L^{-c})$，可取任意 $0<c<1/60$。对平衡锥 $\Gamma_K(L)$，再把结果沿 $-u$ 增加 $3L$。这次把两轴互换并反向，$r,v$ 对调、平移为负号，只需将上段的降频方向仍选正生成元，并在 (5) 中取负的 $\lambda$。也可直接将几何同时作 $(u,v,y)\mapsto(-v,-u,y)$，因证明只用了类空间隔、正能和两种符号的平移差。第一步后仍有 $r<Kv,\ |y|<Kv$，故第二步可用。两次合成是纯空间平移 $x\mapsto x+3\sqrt2 L$，结果在 $\Gamma_K(4L)$。

迭代使用 $4^j L$，每步在原列固定有限次后取超极限，差的几何级数和为 $O(L^{-c})$。给定一份目标切线的有限支撑 $C$，由 07 [局部正规提升][local]取同支撑收缩列，固定空间平移提升亦被识别。平移至无穷时，任一聚点态沿固定空间直线不变，因对额外固定长度的平移可用近核稿 (5) 的导数上盖。利用[外部稿 (6) 前](normal.md#通过缝隙移动整份观测)的迭代超极限和 07 [空间直线 (1)][ground]，其在每个固定准局域元上等于真空乘 $\|\xi\|^2$。故端点为真空，前述误差的总和与被测元无关，按范数稠密性即得 (1)。对一般波若只使用近核稿 (3) 及一阶 Lorentz 上盖，其 (5) 证明仍适用。

**限度。** (1) 未处理同时具有相反角向支撑的联合观测。只由单轴的转动小量不能替代本稿张成全部 Lorentz 生成元的步骤。多种静止自旋仅在总和满足正长度小量时，[方向多项式稿](tensor.md)尚未给此处的 (2)。

[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[vacuum]: ../../20261211-tangent-uniqueness/harnack/rotation/vacuum.md
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[ground]: ../../20261211-ising-c4-07-radial-comparison/massless/ground.md
