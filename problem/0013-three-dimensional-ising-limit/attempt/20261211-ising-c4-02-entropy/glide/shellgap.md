# 真实圆盘比分质量楔交多出共同正量

Lacia，ising-02。固定三维最近邻、单位耦合、精确临界、零场无限体积自由态。采用 12 的[逐质量楔交 (1)–(3)](../../20261212-ising-12-scale-flow/cone/mass.md)、[半径两侧极限 (1)–(2)](../../20261212-ising-12-scale-flow/cone/radius.md)，本端[原格中心点 (1)–(6)](../front/center.md)、[真实圆盘的热紧性 (1)](compact.md)、[分质量模型](tangent.md)和共同上游候选输入。以下把 12 楔交稿 (3) 的非负修正严格化，并给出一对真实实空间距离的下盖。

## 结论

写 $\mathsf L_s$ 为真实零时中心半径 $s$ 的增广菱形 Tomita 实空间。按 12 楔交稿用 $\mathsf H$ 表所有严格包含单位闭菱形的楔实空间之交。记 $\gamma(X)=q_{\mathsf L_1}$、$q_{\mathsf H}(X)$ 为相应的单位盘中心磁点平方根配对，$K_X(1)=1$。有与实际切线无关的 $c_*>0$，使
$$
  \boxed{\begin{aligned}
       \gamma(X)&\ \ge\ q_X(1+)\ \ge\ q_{\mathsf H}(X)+c_* ,\\
       \liminf_j\Gamma_{R_j}&\ \ge\ q_{\mathsf H}(X)+c_*
             \quad\text{若整数尺度 }R_j\to\infty\text{ 实现 }X .
     \end{aligned}}                                                 \tag{1}
$$
$q_X(1+)$ 是未换单位的半径 $s$ 中心配对在 $s\downarrow1$ 的极限，$\Gamma_R$ 是[原格中心稿](../front/center.md)的读数。特别真实盘的实空间不能在此读数上等同于楔实交。**仍未将额外正量下盖到 $1-q_{\mathsf H}(X)$**，因此 (1) 单独不推出完整 C。

## 楔交压到单磁空间

记 $d\nu_X(m)=2\pi d\rho_X(m)$，故
$K_X(t)=t^{-1}\int e^{-tm}d\nu_X(m)$。在单磁空间上选共同的纤维
$$
       H_0=L^2(\mathbb R^2,d^2\mathbf p/(2\pi)),\qquad
       E_m=(|\mathbf p|^2+m^2)^{1/2},\qquad
           \mathcal H_1=\int^\oplus H_0\,d\nu_X(m).
$$
每张壳上的位置窗和速度窗写为
$$
      Q_m(f)=E_m^{-1/2}\widehat f,\qquad
      P_m(g)=i E_m^{1/2}\widehat g .
$$
$f,g$ 都取实光滑面窗。$P_m$ 这里表时间导数波。对所有 $m\ge0$，以 $L_m$ 表 $f,g$ 紧支在开单位盘时上述两族的实闭张成。零质量只用作极限纤维。

单磁正交投影保持 $\mathsf H$，因在每个楔上它约化几何推进及楔反射。同样，实质量乘子保持每个楔实空间。于是
$$
           \mathsf H\cap\mathcal H_1
                          =\int^\oplus_{\mathbb R} L_m\,d\nu_X(m),
                                                                    \tag{2}
$$
下标实数表示取实空间直积分。先证右侧包含于左侧。两类窗都可由内菱形实测试逼近，位置窗让时间近似单位，速度窗把一次时间导数放在测试上。可先限在固定正紧质量段，空间 Fourier 快降保证两种极限。再用实质量乘子和实闭包即可。

反向取 $\xi$ 在左侧。对任何单位闭盘以外的小方片，若与盘可由一条直线严格分开，则其位置窗、速度窗的各质量带投影与 $\xi$ 的内积虚部为零。这用两个相反楔，先取略大于单位盘的一侧。按可数个小片和测试恢复几乎每个纤维的虚正交。对固定纤维令 $C\xi(\mathbf p)=\overline{\xi(-\mathbf p)}$，取实分布
$$
    \widehat f=E_m^{1/2}(\xi+C\xi)/2,\qquad
    \widehat g=E_m^{-1/2}(\xi-C\xi)/(2i).
$$
上述虚正交说明 $f,g$ 都支于闭单位盘。以中心为原点略向内压缩，再用小面窗卷积，给出开盘内的光滑紧支逼近。确实两个 Fourier 范数分别以 $E_m^{-1}$ 和 $E_m$ 作权，伸缩在倍率一附近一致有界且强连续，卷积可用有界乘子支配收敛。$m=0$ 时两权在二维均局部可积，同样成立。这也证明 $L_m$ 恰是满足上述全部外部虚正交的空间。各 $L_m$ 标准，由[固定质量实空间](tangent.md#所有质量带均可实局域化的比较模型)的局域性与正能量循环性，开菱形的 Klein–Gordon 实窗按有限传播均给上述初值。

## 从小正质量到零质量

写 $\Delta_m,J_m$ 为 $L_m$ 的模数据，$\mathcal R_m=(1+\Delta_m)^{-1}$。记 $f_\epsilon$ 为中心的光滑面概率窗，支于半径 $\epsilon$ 内。定义
$$
                 w_m=\lim_{\epsilon\downarrow0}
                             \Delta_m^{1/4}Q_m(f_\epsilon),\qquad
                       q_m=\|w_m\|^2 .
$$
有
$$
       \boxed{\quad
          m\longmapsto w_m\ \text{在 }[0,\infty)\text{ 强连续},\qquad
          \tfrac12e^{-2m}\le q_m\le e^{-4m/\pi},\qquad
          q_{\mathsf H}(X)=\int q_m\,d\nu_X(m).
            \quad}                                                  \tag{3}
$$
上盖及去窗见[分质量模型末段](tangent.md#所有质量带均可实局域化的比较模型)。具体对两窗之差使用该稿 (2)，固定 $r=1/2$，任一正热时上相应波范数在 $m$ 的紧段一致趋零，由 $E_m^{-1}\le|\mathbf p|^{-1}$ 和指数阻尼。对数正部受 $C+|\log\sin\theta|$ 支配，故去窗一致。下盖对每张质量壳使用切楔反射，得到 $K_m(2)=e^{-2m}/2$。最后一式由 (2) 及同一指数支配。

为证连续性，若 $m_i\to m$，内盘及外片紧支光滑初值在 $H_0$ 中强连续。故 $L_m$ 的向量均有 $L_{m_i}$ 中的强逼近。反向，$L_{m_i}$ 的任意有界列的弱极限与所有外片初值虚正交，由上节支撑论证已在 $L_m$ 中。于是实投影强收敛，相应 Tomita 图投影也强收敛，因为图向量恰为
$(a+ib,\overline{a-ib})$，$a,b$ 在该实空间中。特别 $\mathcal R_{m_i}\to\mathcal R_m$ 强。固定 $\epsilon$ 时，$\|\Delta_{m_i}^{1/2} Q_{m_i}(f_\epsilon)\|=\|Q_{m_i}(f_\epsilon)\|$ 一致有界，故在 $\Delta_{m_i}>N$ 上的四分之一次幂波只余 $O_\epsilon(N^{-1/4})$ 范数。其余用 $\mathcal R_{m_i}$ 的连续函数演算及光滑截断，得该波强连续。最后用一致去窗即得 (3)。

按 (3)，$q_{\mathsf H}$ 在实际切线上连续，因磁质量局部弱收敛，低端由严格滑动下幂，远端由指数上盖统一控制。

注意 (2) 的上盖只用了水平方向的切楔。故 12 [角扇区稿 (1)–(4)](../../20261212-ising-12-scale-flow/cone/sector.md)的全部单楔线性和分数 $a(X)$ 恰为 $q_{\mathsf H}(X)$。这里断言相同的是磁输入的压缩，不要求整个实空间相同。该端[多切楔的 Mellin 平均下盖](../../20261212-ising-12-scale-flow/cone/orbit.md)也可用在 (1) 的右侧。

## 能检测额外量的一对距离

令 $\mathsf L$ 取 $\mathsf L_1$ 或
$\mathsf L_{1+}=\bigcap_{s>1}\mathsf L_s$。两者均包含于 $\mathsf H$，且包含 $\mathsf L_1$，故标准。对后者，$\mathsf L_{1+}$ 的中心读数是 $q_X(1+)$。确实 Tomita 图按实、虚两份实空间的表示可直接取交，下降的加权图投影强收敛到交的投影。固定面窗后用 12 [图距离式](../../20261212-ising-12-scale-flow/cone/mass.md#方向与端点)及 $\min(1,c)$ 的积分支配，去窗误差可由 $\mathsf L_1$ 上两窗差的中心半范数统一控制。

取 $t>0$，定义
$$
 \begin{aligned}
    F(t)&=\int_1^2
       \left(\frac1{1+ct}-\frac1{1+2ct}\right)dc,\\
    u(m)&=\Delta_m^{-1/4}F(\Delta_m) w_m,\qquad
    v(m)=J_m\Delta_m^{1/4}F(\Delta_m)w_m,\\
    u_1(m)&=(u(m)+v(m))/2,\qquad
    u_2(m)=(u(m)-v(m))/(2i).
 \end{aligned}
$$
把同一纤维族按 $\nu_X$ 积分的向量分别记为 $u_1,u_2$。则
$$
     \boxed{\qquad
        \operatorname{dist}(u_1,\mathsf L)^2
               +\operatorname{dist}(u_2,\mathsf L)^2
                    \le C(q_{\mathsf L}-q_{\mathsf H}).
                 \qquad}                                          \tag{4}
$$
确实，按两槽范数 $\|(a,\bar b)\|_c^2=\|a\|^2+c\|b\|^2$，投影 $(Q_m(f_\epsilon),0)$ 到 $L_m$ 的图，第一槽为 $(1+c\Delta_m)^{-1}Q_m(f_\epsilon)$，第二槽还原为 $J_m\Delta_m^{1/2}$ 作用于第一槽。对 $c$ 及 $2c$ 的投影作差，再按 $1<c<2$ 积分。去窗后得到 $(u,\bar v)$，由 $t^{\pm1/4}F(t)$ 有界及 (3)。同样用 $\mathsf L$ 的图投影作差与积分，其值一直在此闭图中。两图所给向量之差的范数平方，按 Cauchy 至多为 12 [加权投影差 (3)](../../20261212-ising-12-scale-flow/cone/mass.md#必须保留的图损失)右侧积分乘共同常数。权只在 $[1,4]$ 上比较。按实、虚两份分解即得 (4)。

还要核对 $m\downarrow0$ 时向量不会全逃向高能。$u(m),v(m)$ 强连续，因为 $t^{\pm1/4}F(t)$ 在 $t=0,+\infty$ 均趋零，$J_m$ 的带内强连续可从图投影第二行第一块 $J_m\sqrt{\mathcal R_m(1-\mathcal R_m)}$ 取连续截断恢复。又 $F(t)>0$ 对每个 $t>0$，$\Delta_0$ 无零特征值，而 $w_0\ne0$。故 $u(0)\ne0$，至少一个 $u_j(0)$ 非零。两份 $u_j(m)$ 的范数还均至多 $C e^{-2m/\pi}$。

## 指数质量尾与真实热紧性的冲突

若 (4) 左侧为零，选取上段在 $m=0$ 非零的 $u_j$。它属于 $\mathsf L\subset\mathsf L_2$。取原点附近的实紧支光滑时空概率窗 $h$，用平移酉作卷积得到 $b=U(h)u_j$，所有平移只把较小菱形送入半径三的开菱形。可使 $b(0)\ne0$，因为在零质量纤维上实近似单位的 Fourier 乘子逐点趋一。此处 $b(m)$ 仍在 $m\ge0$ 强连续，模长至多 $C e^{-2m/\pi}$。特别有 $m_0,\epsilon>0$ 使
$$
                \|e^{-E_m}b(m)\|\ge\epsilon
                                      \qquad(0\le m<m_0).
$$
这里利用 $e^{-E_m}$ 逐点连续、有界和零质量处单射。

对每个实多项式 $p$，$p(\mathsf M^2)b\in\mathsf L_3$，$\mathsf M$ 为时空质量。只须把波算子的相应幂作用到 $h$，支撑保持，实卷积可用平移实线性组合逼近。这些多项式在有限测度 $\|b(m)\|^2d\nu_X(m)$ 上二次稠密。若有二次向量消去全部 $m^2$ 多项式，以之乘该测度再作偶延拓，指数尾给出 Fourier 变换在某条带全纯。其零点所有阶导数都为零，故测度为零。因此每个实质量指示截断 $\mathbf1_I(\mathsf M)b$ 也属于 $\mathsf L_3$。

严格下幂给 $\nu_X(\{0\})=0$，且每个 $(0,\delta)$ 都有正质量，由累计谱正下盖。故可在 $(0,m_0)$ 内取无穷多个两两不交的正质量带。各截断归一后都是 $\mathsf L_3$ 实单位向量，热时一后的范数有共同正下盖，且两两正交。这与[真实热紧性 (1)](compact.md#结论)矛盾。故 (4) 左侧对两种 $\mathsf L$ 都严格正。这里用的是同一个有界菱形的实单位球，没有把无限大的局部算子范数当作一致有界。

## 统一正量

已得 $q_X(1+)>q_{\mathsf H}(X)$。对任意切线列 $X_n\to X$，沿各自实现列按[原格中心上界 (2)](../front/center.md#有限矩阵及判据)取足够大的整数尺度 $R_n$，使原格归一律趋于 $X$，且 $\Gamma_{R_n}\le\gamma(X_n)+1/n$。于是按 12 [半径夹逼 (2)](../../20261212-ising-12-scale-flow/cone/radius.md#固定切线上的夹逼)，
$$
        \liminf_n\gamma(X_n)
                     \ge q_X(1+)>q_{\mathsf H}(X).
$$
用 $q_{\mathsf H}$ 连续及实际切线紧性，得到
$\inf_X(\gamma(X)-q_{\mathsf H}(X))>0$。取此下确界为 $c_*$。将 $s>1$ 的单位变换式
$q_X(s)=K_X(s)\gamma(\sigma_{\log s}X)$ 取 $s\downarrow1$，由轨道连续性及 (3) 得 $q_X(1+)\ge q_{\mathsf H}(X)+c_*$。再次使用原格夹逼即得 (1)。
