# 零质量初值由共线磁词的导数决定

与 07 合作。本页只做从磁词配对到全向量的唯一性。固定一枚实际磁切线，采用[全内部零质量 (1)–(2)](rest.md)、[横向迹 (4)](initial.md)、t16v [双楔图核 (1)–(2)][core]，08 [平移保图 (5)][domain]、[磁词闭合 (5)][criterion]，t16x [实时间磁场 (1)–(5)][energy]，t16w [短时间带 (1)–(2)][local]及各自候选前提。不需要在本页假设无穷远预解或历史上盖。对预解列的应用用[相对初值 (2)](history.md)。

## 结论

去真空空间取光向相位 $au+bv-ky$，$2ab=M^2+k^2$，表示为 $L^2(db\,dk/b;\mathcal K)$。$M$ 为全部内部质量，$\Lambda$ 为真长度，$Q=b(-\partial_k^2+\Lambda^2)$，$T=b+Q$，$\mathcal K_d=\operatorname{Dom}(1+\Lambda)^d$。取任一
$$
         0\le d\le1/2,\qquad C\in\mathcal K_{-d},\qquad
         \cos(tM)C=C\quad(t\in\mathbb R).
$$
后式在长度图反对偶中读。固定**一枚**非零 $g\in C_c^\infty(0,\infty)$，允许复值。定义线性泛函，在真空上取零，
$$
   \boxed{\qquad
      L_g(\psi)=\int_0^\infty \overline{g(b)}
                           \langle C,\psi(b,0)\rangle\,\frac{db}b ,
         \qquad
      |L_g(\psi)|\le c_g\|C\|_{-d}\|\sqrt T\psi\|.
         \qquad}                                                    \tag{1}
$$
这里 $d=1/2$ 也允许。横向 Fourier 迹的 Cauchy 系数恰为 $\pi/\sqrt{1+\lambda^2}$，乘 $1+\lambda$ 仍有界。用联合谱紧支测试逼近即得迹在 $k$ 上的图连续性。余弦保图由有限速度的分层公式同样给出。故本页也覆盖 t16v [位移差端点 (2)](../../20261211-tangent-uniqueness/harnack/rotation/endpoint.md) 中的初值，此时依赖该稿的积分，不只用截断范数上盖。

对任意 $m\ge1$，令
$$
        F_m(z_1,\ldots,z_m)
          = L_g\big(\phi(z_1)\cdots\phi(z_m)\Omega\big),
          \qquad z_j=(u_j,v_j,y_j).
$$
这是温和分布，在各点两两严格类空的开集内为实变量解析函数，值可以是复数。若对每个 $m$，对所有互异的 $y_j$，且对每一对多重指标 $\alpha,\beta$，
$$
 \boxed{\qquad
       \left.\partial_{\mathbf u}^{\alpha}\partial_{\mathbf v}^{\beta}
                     F_m\right|_{\mathbf u=\mathbf v=0}=0,
                \quad\text{则}\quad C=0 .
       \qquad}                                                      \tag{2}
$$
各 $m$ 分别只需在任一非空互异开片上成立。如果 $C$ 翻号奇则只需奇数 $m$。同理两份满足相同图条件的调和初值可用这些读数比较。以下没有把负长度图初值当作普通 Hilbert 向量。

## 磁词的图拓扑

(1) 由横向迹稿 (4) 在 $b$ 的紧正段使用，因 $\|\sqrt T\psi\|^2$ 正是 $\int\|\psi(b,\cdot)\|_{\mathcal V}^2 db$，其中 $\mathcal V=H^1_k\cap L^2(dk;\mathcal K_1)$。对每个 $m$ 有连续线性映射
$$
 \boxed{\quad
   \mathcal S(\mathbb R^{3m})\ni f\longmapsto
       \psi_f=\int f(z)\,\phi(z_1)\cdots\phi(z_m)\Omega\,dz
            \ \in\operatorname{Dom}\sqrt T .
       \quad}                                                       \tag{3}
$$
真空分量在 $T$ 上补零。先取支撑在半宽 $L\ge1$ 盒内的若干单槽窗及其张量积。由实时间能量稿，$\psi_f$、反序共轭窗的真空向量及其全部固定阶平移导数、纵向推进导数，在普通二次空间的上盖只用有限个测试半范数和 $L$ 的固定幂。推进导数作用在测试上的一阶线性向量场即可。

共同平移至 $-u,v$ 均在 $[cL,C_0 L]$ 的右楔内，$|y|\le C_0 L$。这组支撑在同一份剖面 $c_1 L^{-1}(1+y^2)$ 的开截锥内，取 $c_1$ 充分小即可，因其开区为 $u<0,\ 1+2c_1u/L>0,\ v>c_1/L+(c_1/L)y^2/(1+2c_1u/L)$。取原词及伴随词在真空上的 Hermitian 和与差，它们都在对应截锥的闭实空间中。确实对对易代数任一有界元，把它逐项移过各涂抹场，再取逆序共轭的配对，得到 Tomita 对偶条件。各场的闭包从属，各中间真空向量在全部物理能量幂域，故在这个论证中可以逐项移动。由图核稿 (2)，对这两份实向量 $z$ 有
$$
               (c_1/L)\|\sqrt T z\|^2\le \|z\|\,\|J z\| ,
$$
$J$ 为纵向推进。若只取该稿在有界局域元上的版本，可先用同一截锥内有界自伴词逼近，作一次实紧支推进卷积。该稿 (2) 后的图逼近使此时光面型有界，再令卷积核趋单位，因原向量属于 $J$ 图，截锥的系数趋 $c_1/L$，由下半连续得到同式。

用 08 平移保图 (5) 或 02 [反向热界稿 (6)][reverse] 的前向部分将整词移回。只用法向平移对 $\sqrt Q$ 图的上盖，损失至多为平移距离的固定多项式乘物理能量半图。沿 $v$ 的平移保型，沿 $y$ 的平移只将 $i\partial_k$ 平移常数。由此得 (3) 所需的多项式上盖。对各单槽窗用单位盒光滑分割即可在 Schwartz 拓扑求和，张量积上的连续多线性映射由 Schwartz 核定理给 (3)。同一论证可预先对各槽取任意固定阶平移导数，故 $a\psi_f,b\psi_f$ 等也在此图中。这里不需要对任意能量光滑向量断言 (3)。

## 谱支撑

记 $U(t)$ 为物理平移，$t=(u,v,y)$。在 (3) 的波上有
$$
 \boxed{\qquad
       L_g(U(t)\psi_f)=
           \int_0^\infty e^{ibv}\overline{g(b)}
                           \langle C,\psi_f(b,0)\rangle\frac{db}b .
        \qquad}                                                     \tag{4}
$$
沿 $v,y$ 由迹显然。说明 $u$ 方向。若 $w,M^2w\in\mathcal K_d$ 且 $w\in\operatorname{Dom}M^2$，则
$$
       (\cos(sM)-1)w=-\int_0^s(s-\tau)\cos(\tau M)M^2w\,d\tau
$$
在 $\mathcal K_d$ 中成立。因为[余弦的保图 (2)](rest.md#质量窗作用在长度图)给右侧图连续，普通二次空间中已有该式。故 $\langle C,M^2w\rangle=0$。对几乎所有固定 $b$，$\psi_f$ 与 $a\psi_f$ 的 $k$ 迹都在 $\mathcal K_d$ 连续。由 $M^2\psi_f=(2ba-k^2)\psi_f$ 和闭性，$k=0$ 处也可逐 $b$ 用上述消去。故 $L_g(a\psi_f)=0$。对一切实平移后的词同样成立，而 (3) 保证 $u$ 可在图中微分，证 (4)。

在正相位约定下，对 $F_m$ 的 Fourier 支撑取 $p_i$，有
$$
 \boxed{\qquad
          \sum_{i=j}^m p_i\in\overline V_+\quad(1\le j\le m),
          \qquad
          \sum_{i=1}^m p_i\in\{(0,b,0): b\in\operatorname{supp}g\}.
        \qquad}                                                     \tag{5}
$$
后缀条件在普通向量值分布上是磁词的正能量条件。任一 Fourier 支离开该集合的测试在普通空间给零，故其 (3) 的像就是图中的零，无须移动 $L_g$ 过投影。总和条件由 (4) 在共同平移参数上取 Fourier 变换得到，可先在差坐标测试其余变量，再沿共同坐标取卷积。

## 互类空处与全管

由 (5)，解析波前的协向量满足各后缀和均在闭未来锥，且总和为零。使用 02 [谱锥与解析波前][sector]的同一 Fourier 支撑论证。具体对温和分布作局部 Gaussian Fourier 测试，频率在远离这些齐次约束的一份闭方向集上时，与 (5) 中的支撑有线性增长的距离，因总动量只在一个固定紧集。Gaussian 卷积及其固定阶导数只多项式付费，得到指数小量。

在各点互相严格类空的一个开邻域内，各种词序都等于同一分布。这由局域场的交换及共同能量光滑域得到，向量相等后也在 (3) 的图中相等。对任一 $i$ 可把该槽放在最后，因而每个协分量都在闭未来锥。又总和为零，只可能全零。这排除该开集内的解析波前，证明实解析性。这里不要求 $\psi_f$ 本身有紧总动量，紧支撑发生在泛函取值后。

现在 (2) 的假设使互异共线开片上各点的全部实 Taylor 系数消失，横向导数可直接在该片再求。故 $F_m$ 在某个实开集上为零。后缀谱锥在差变量中为正锥的直积，给出相应前管的温和全纯边值。用零函数作另一侧边值，楔边唯一性即得 $F_m$ 处处为零。也可逐个差变量作此步，先在开集中取乘积小盒，其余槽配固定测试，由一份正能谱的唯一性逐槽放宽。

## 所有词给真图核

还需从全部 $F_m=0$ 得到 $C=0$。对 $L_g$ 只知道图连续，不能仅用普通范数稠密。令 $\mathcal W$ 为全部测试磁词真空向量及真空的复线性张成。则 $\mathcal W$ 在 $\operatorname{Dom}\sqrt T$ 中图稠密。

具体用 t16v 图核 (1) 的证明。对任一剖面 $c(1+y^2)$ 的截锥，开区代数由紧内菱形代数生成，后者由 t16w 短时间带稿 (2) 是磁场网。因而相应实空间的普通稠密族可用有限个内支撑磁指数酉的乘积取自伴部。可先取有余量的 Gevrey 磁窗，用 08 磁词闭合稿的整级数把乘积和逆序伴随在真空上同时逼近。取 Hermitian 组合，得到同一截锥实空间内的 $\mathcal W$ 向量，普通范数稠密。此处可用任意紧内有限组支撑的并。

沿推进作实光滑紧支卷积后，这些近似在 $J$ 图收敛，在 $\sqrt T$ 图亦收敛，由图核稿 (2) 对差向量和固定稍宽截锥给出。每份卷积仍属于 (3) 的测试，因推动各槽同时作用在一份联合紧支窗上。该稿 (1) 最后一节用 $e^{icT}$ 和楔实域的复张成，证明这些截锥上的平滑输入在 $\operatorname{Dom}J\cap\operatorname{Dom}\sqrt T$ 中图稠密。最后只要 $\sqrt T$ 图，沿推进取小卷积即能逼近，因 $J$ 共轭 $T$ 只作纯倍率变化。由此 $L_g$ 在整图中为零。

代入 $\psi(b,k)=g(b)\chi(k)w$，其中 $\chi$ 光滑紧支、$\chi(0)=1$，$w\in\mathcal K_1$ 任意。得 $\langle C,w\rangle=0$，而 $\mathcal K_1$ 在 $\mathcal K_d$ 稠密，遂有 (2)。若 $C$ 来自[相对初值](history.md)，其翻号奇性来自原无穷远源的翻号、平移与推进的交织。

[core]: ../../20261211-tangent-uniqueness/shell/ground/core.md
[domain]: ../../20261211-ising-c4-08-even-spectrum/ward/domain.md
[criterion]: ../../20261211-ising-c4-08-even-spectrum/criterion.md#从磁多项式到有界算子
[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[local]: ../../20261211-conformal-locality/escape/clock/local.md
[reverse]: ../../20261211-ising-c4-02-entropy/review/reverse.md
[sector]: ../../20261211-ising-c4-02-entropy/phase/sector.md
