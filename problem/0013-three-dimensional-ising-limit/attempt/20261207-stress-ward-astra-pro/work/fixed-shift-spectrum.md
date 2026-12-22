# 原固定平移的完整切面配对系数

令 \(q=e_1,n=e_3\)，\(R=a^{-1}\)，\(\delta_R=\chi_R/R^2\)，\(\gamma=\sinh(2\beta_c)/4\)。保留[已固定的切口归一化](flat-flux-calibration.md)
\[
 \mathcal D_R^{\rm flat}=\mathcal C_R-rN_R,\qquad
 N_R=N_R^{\rm pair}+N_R^{\rm conn}.
\]
这里的分拆在原四、六次得分已收回完整切面后进行。\(N_R^{\rm pair}\) 收面对角差的两份二点交叉配对；\(N_R^{\rm conn}\) 收同一局部面对角差的四点累积量。后者仍含实际两磁源。取下窗 \(f\)、上窗 \(g\) 光滑紧支，各自在切口一侧并有固定宏观缓冲。切向间距可以取原正窗的 \(1.5q\)，无需小位移展开。

采用 Ising 主仓的经典归一化二点结论。以 \(L_c=4\pi A_c\) 表示它的傅里叶极点留数，其中 \(|u|_2 G(u)\to A_c\ge0\) 一致于格方向；按此约定，位置空间极限为 \(L_c/(4\pi |x|_2)\)。这一仓库结果使用它所采用的任意协方差切点的旋转不变性以及热参数逆协方差比较（该比较使用四阶累积量矩阵不等式）。本处将其列为研究输入，未独立复核这两项上游论证。下文的零留数分支只需 \(\chi_R/R^2\to0\)。[原仓二点定理 (1)–(5) 及输入](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md)

完整切面在原 Ward 单位下满足
\[
 \boxed{\quad N_R^{\rm pair}=2\gamma L_c\,\mathcal C_R+o(1),\qquad
        0\le 2\gamma L_c\le r_1
         :=\langle e^{-2\beta_c\sigma_0\sigma_n}\rangle<1.\quad}       \tag{1}
\]
对下、上两窗之间的任意平行切口，若切口位置限在固定正缓冲的闭区间，误差一致。因而该区间内任两张完整切面之间，配对读数的差是绝对 \(o(1)\)。这一点允许求和整个二维横截面。式 (1) 也允许 \(\mathcal C_R\) 随尺度变化。

## 格点分部求和与经典二点极限

将法向原点平移到切口，记相邻两层为 \(-,+\)，切面上 \(x\) 表示二维格坐标。对 \(v=f,g\) 取经典单位的一条磁腿
\[
 u_v(x^\pm)=R^{-2}\sum_y G(x^\pm-y)v(y/R).
\]
若切口不在物理原点，这里和下文均使用平移前的窗坐标。原磁腿 \(V_v=\langle \sigma_{x^\pm}F_v\rangle= u_v(x^\pm)/\sqrt{R\delta_R}\)。令 \(\nabla_q^c=(T_q-T_{-q})/2\) 为不除格距的差分。两种交叉配对在整面重排，得到
\[
 \delta_R N_R^{\rm pair}=2\gamma\sum_x
 \left[(u_f^- -u_f^+)\nabla_q^c u_g^+
              -(u_g^+-u_g^-)\nabla_q^c u_f^+\right].                \tag{2}
\]
确切地说，先对一条有向面边作换元，所得为 \(2\gamma\sum(u_f^-\nabla_q^c u_g^+-u_f^+\nabla_q^c u_g^-)\)。第二项加减 \(u_g^+\) 后，将该格差移到 \(u_f^+\) 即为 (2)。可先在有界切盘作换元，再用原二点与梯度的远尾消掉边缘。两个乘积中各有一条法向格差和一条切向格差。[全平面绝对可和及梯度尾 (3)–(4)](flat-flux-exhaustion.md)

若 \(A_c=0\)，逐壳求和和临界红外上界给 \(\delta_R\to0\)。已有的 \(|N_R^{\rm pair}|\le C\delta_R\) 正给 (1) 首式。即使不采用经典二点定理，在任何已知 \(\delta_R\to0\) 的子列上同样有 \(N_R^{\rm pair}=o(1)\)。

若 \(A_c>0\)，令 \(Y(x)=1/(4\pi |x|_2)\) 并记 \(C=L_c Y\)。有 \(\delta_R\to d_*=A_c\int_{[-1,1]^3}|x|_2^{-1}\,dx>0\)。经典二点测度 \(R^{-2}\sum_wG(w)\delta_{w/R}\) 在紧集上弱收敛至 \(C(x)\,dx\)；原点附近以红外上界控制。于是 \(u_v\) 在放缩紧集上一致收敛到 \(U_v=C*v\)。其 \(R\) 倍法向一格差、切向中心差分别收敛到带相应取向的 \(\partial_n U_v,\partial_q U_v\)。证明可直接把格移转到固定光滑的 \(v\)，用导数的紧支包络支付误差。弱收敛配合平移测试在紧集上的一致等度连续性给上述一致性。在 \(|x_\parallel|\ge MR\) 的切面尾部，每条 \(R\) 倍格差至多 \(C(1+|x_\parallel|/R)^{-2}\)，常数对上述缓冲切口统一。这沿用原格梯度的远尾估计，乘积在 \(R^{-2}\) 的切面计数下只剩 \(O(M^{-2})\)。所以 (2) 可以先在一个固定宏观盘内取极限，再耗尽整面。

先对极限积分中的下、上根 \((y_\parallel,-h),(z_\parallel,l)\) 固定 \(h,l>0\)，以 \(w=z_\parallel-y_\parallel\) 记切向分离。令 \(Y_h(x)=Y(x,h)\)，\(P_h(x)=-2\partial_hY_h(x)\)。四条磁腿中的法向近层减远层恰给 \(L_cP_h/2,L_cP_l/2\)。切向格差落在对侧的普通腿，(2) 对这两个根给
\[
 -\gamma L_c^2\,\partial_{w_q}
        \left[P_h*Y_l+Y_h*P_l\right](w),                            \tag{3}
\]
其中卷积在二维切面。\(P_h\) 是半空间 Poisson 核，其切向 Fourier 变换为 \(e^{-h|p|}\)，而 \(Y_l\) 的为 \(e^{-l|p|}/(2|p|)\)。两项各等于 \(Y_{h+l}\)，故 (3) 化为 \(-2\gamma L_c^2\partial_{w_q}Y_{h+l}(w)\)。这里的符号也可从磁腿导数直接读出，下端部分的上窗导数给 \(-\partial_{w_q}\)，上端部分的下窗导数连同 (2) 的负号也给 \(-\partial_{w_q}\)。

乘回两窗后，\(\delta_R\mathcal C_R\) 的极限为相同磁权下的 \(-L_c\partial_{w_q}Y_{h+l}(w)\)；这是切向中心差移到上窗的经典协方差极限。因此 \(\delta_R(N_R^{\rm pair}-2\gamma L_c\mathcal C_R)\to0\)。用 \(d_*>0\) 除回原单位即得 (1) 首式。证明的紧集及尾部上界对移动切口一致，而 \(h+l\) 不依赖切口在两根之间的高度，由此也得前述切口一致性。

## 由单磁转移谱预算约束留数

在有限周期横截面、无限法向的圆柱上，记 \(T\) 为谱顶校成一的层转移，\(d\nu_0(\lambda)\) 为一层总自旋除以截面格点数平方根所制备的零切向动量谱测度。[原转移的换序等式 (3)](flat-magnetic-estimate.md) 在此给
\[
 \int(\lambda^{-1}-\lambda)\,d\nu_0(\lambda)
                 =\frac{2r_{1,\rm cyl}}{\sinh(2\beta_c)} .
\]
在 \(0<\lambda\le1\) 上有 \(\lambda^h(1-\lambda)\le(\lambda^{-1}-\lambda)/2\) 对 \(h\ge0\) 都成立。故圆柱的整层二点差满足
\[
 \sum_x[G((x,h))-G((x,h+1))]
     =\int \lambda^h(1-\lambda)d\nu_0(\lambda)
     \le \frac{r_{1,\rm cyl}}{\sinh(2\beta_c)} .
\]
每个根对的层差由法向坐标反射非负。沿周期横截面耗尽，临界唯一性给局部矩收敛，而 Fatou 将同一不等式传到无限格，右端为 \(B=r_1/\sinh(2\beta_c)\)。

对 \(h=R,\ldots,2R-1\) 求和除以 \(R\)，并在切向只取 \(|x|_\infty\le MR\)。层差非负且沿 \(h\) 望远镜相消，所以
\[
 \frac1R\sum_{|x|_\infty\le MR}[G((x,R))-G((x,2R))]\le B .
\]
对固定 \(M\) 用原仓的 \(|u|G(u)\) 极限，再令 \(M\to\infty\)，左侧成为
\(A_c\int_{\mathbb R^2}[(1+|x|^2)^{-1/2}-(4+|x|^2)^{-1/2}]\,dx=2\pi A_c=L_c/2\)。
因此 \(2\gamma L_c\le r_1\)。\(r_1<1\) 由单键翻号和横跨该键的方格奇偶翻转严格得到。[单键翻号界](flat-magnetic-estimate.md)

## 从实空间层差直接得到同一留数

对式 (1) 所需的经典二点极限，还可在原仓所采用的**径向二点正质量表示**下直接证明，从而省去热参数逆协方差比较。它只用相同的径向切点输入以及实际格点的二阶格差界。写
\[
 D_h(x)=G((x,h))-G((x,h+1)),\qquad M_h=\sum_{x\in\mathbb Z^2}D_h(x).
\]
上一节给 \(0\le M_h\le B\)。且 \(M_h\downarrow M_\infty\)。为此在原无限格取有限切面方块上等权的层总自旋，除以方块点数平方根。其正转移谱在纵深 \(h\) 的层差是 \(\lambda^h(1-\lambda)\) 的积分，故随 \(h\) 非增。对应的空间和是 \(D_h(x)\) 乘两个方块的相对交叠比例。方块耗尽时它逐点趋一，且整层差绝对可和，得到所述单调性。

还需要控制层差在大切向距离的质量。对 \(r=|x|_\infty>2(h+2)\) 有
\[
             0\le D_h(x)\le C(h+1)/r^3 .
\]
具体地，用 \(\delta_v=\tau_v+\tau_{-v}-2\)，取达到 \(r\) 的切向坐标 \(e\)。在 \(u=(x,j),\ 0\le j\le h\) 有 \(2\delta_n=\delta_{e+n}+\delta_{e-n}-(\tau_n+\tau_{-n})\delta_e\)。右侧三个方向对 \(u\) 的纵深均至少 \(c r\)。正的坐标或对角转移给每个二阶差分 \(O(\chi_r/r^5)=O(r^{-3})\)：在转移矩阵中央的纵深放 \((1-T)^2T^{\lfloor c'r\rfloor}\)，范数 \(O(r^{-2})\)，两端保留固定比例的纵深，反射范数之积至多 \(C\chi_r/r^3\)。有界格移或对角方向的格层取整不改变此界。现用 \(D_0(x)=-\delta_nG((x,0))/2\) 及 \(D_h=D_0-\sum_{j=1}^h\delta_nG((x,j))\) 即得。此处允许另一切向坐标与 \(r\) 同阶。[原坐标及对角 OS 格差 (3)–(4)](https://github.com/TheorySwampland/ising-model-cache/blob/a15eecfe028937410aea98c6255db7921d81240b/research/critical-3d-ising-stress-scale-path/work/plaquette-covariance.md)

对 \(0<s<t\)，沿 \(h=\lfloor sR\rfloor,\ldots,\lfloor tR\rfloor-1\) 望远镜求和，除以 \(R\)。整面的值趋于 \((t-s)M_\infty\)，切去 \(|x|_\infty>MR\) 的绝对费用至多 \(C_{s,t}/M\)。事实上每层的尾和至多 \(C(h+1)/(MR)\)。因此可以在任何经典单位的收敛子列上先转到有限切盘，再耗尽。红外和格梯度使 \(R G(\lfloor R\,\cdot\rfloor)\) 在穿孔紧集上相对紧，其极限 \(K\) 满足 \(0\le K(u)\le C/|u|\)，在原点没有经典归一化的接触质量。若同一子列 \(\delta_R\to0\)，由穿孔紧集点值界 \(G\le C\chi_R/R^3\) 知 \(K=0\)。否则再取 \(\delta_R\to d>0\)，原仓的径向切点和正质量表示应用于易感率归一化二点，乘回 \(d\) 即得 \(K=\int Y_m\rho(dm)\)，\(Y_m(u)=e^{-m|u|}/(4\pi|u|)\)。零极限取 \(\rho=0\)。[径向协方差切点](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md) · [正质量表示 (4)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/radial-mass-representation.md)

有限切盘极限是 \(K((x,s))-K((x,t))\) 的切面积分。对每个质量都可作二维径向积分，得
\[
 (t-s)M_\infty=\int_{\mathbb R^2}[K((x,s))-K((x,t))]\,dx
      =\frac12\int_s^t dh\int_{[0,\infty)}e^{-hm}\rho(dm).
\]
各差非负；\(K(u)\le C/|u|\) 还给总谱质量有限。故 \(\int e^{-hm}\rho(dm)=2M_\infty\) 对所有 \(h>0\) 成立，其正谱只能是 \(2M_\infty\delta_0\)。这样每个经典二点切点相同，且 \(L_c=2M_\infty\) 是原格非负层差总质量的递减极限。结合 \(M_\infty\le B\) 也直接恢复 (1) 的系数上界。这条推导的旋转性输入仍来自上引 Ising 主仓。

## 切口扫过磁窗与一般法向位移

还可保留原来两枚磁窗的位置，将切口移动到任意高度。记 \(\Gamma_j\) 在层 \(j,j+1\) 之间，\(t_j=(j+1/2)/R\)；物理坐标使用原点平移后的高度。令 \(I_j(y)={\bf1}_{y_n>j}\)。将上半格切向平移时，两磁端各给平移得分，接触精确为
\[
 \mathcal C_R(j)=\frac R{2A_R^2}\sum_{y,z}f(y/R)g(z/R)
      [I_j(z)-I_j(y)]\,[G(z-y-q)-G(z-y+q)] .
\]
记 \(N_R^{\rm pair}(j)\) 为原两窗在 \(\Gamma_j\) 的完整交叉配对。对每个固定 \(D<\infty\)，有
\[
 \sup_{|t_j|\le D}\left|N_R^{\rm pair}(j)-2\gamma L_c\,\mathcal C_R(j)\right|
                         \longrightarrow0 .                           \tag{4}
\]
因此同侧也有具体结果。若两窗都在某张切面的上方或都在下方，该面的整个交叉配对是绝对 \(o(1)\)。

为证 (4)，先按 (2) 在已完全平滑的磁腿上取极限。移动 \(t_j\) 允许越过磁窗；紧集上三个所需的磁腿导数仍可直接把格差移到固定的光滑窗。远切盘上的两格差尾界对 \(|t_j|\le D\) 一致。若 \(\delta_R\to0\)，原单位磁腿在半径 \(O_D(R)\) 的盘上一格差至多 \(C_D u_R/R\)，其中这里 \(u_R=\chi_R/A_R\)；在 \(l\ge C_D R\) 处至多 \(C_DRu_R/l^2\)。由切面平方求和，\(\sup_{|t_j|\le D}|N_R^{\rm pair}(j)|\le C_D R u_R^2=C_D\delta_R\)。这些估计不依赖磁窗与该层的距离。

当 \(A_c>0\)，在任意 \(|t_j|\le D\) 的子列再取 \(t_j\to t\)，已平滑的 (2) 仍收敛到同一法向、切向导数积分。给定根 \(y,z\)，现在其深度为 \(h=|t-y_n|\)、\(l=|t-z_n|\)。两条法向腿对 (3) 的符号分别取 \(\operatorname{sgn}(t-y_n)\) 与 \(-\operatorname{sgn}(t-z_n)\)。于是每一对根对 \(\delta_R N_R^{\rm pair}\) 的极限贡献为
\[
 -\gamma L_c^2 \,[\operatorname{sgn}(t-y_n)-\operatorname{sgn}(t-z_n)]\,
                               \partial_{w_q}Y_{h+l}(w).
\]
同侧两项严格消去。异侧时 \(h+l=|y_n-z_n|\)，方括号是 \(2[{\bf1}_{z_n>t}-{\bf1}_{y_n>t}]\)，恰给 \(2\gamma L_c\) 倍的接触核。

逐根使用 Poisson 公式时，可先在两磁窗中平滑去掉 \(|y_n-t|\le\eta\) 或 \(|z_n-t|\le\eta\) 的薄层，保留外腿的 \(q\) 向导数。恢复薄层的误差在连续积分中趋零。具体地，法向导数卷积用 \(P_h\) 时，每个正深度的核在整个切面质量为一；切向导数移到其对应的光滑磁窗，所得普通 \(Y_l\) 腿在紧集有界。深度 \(O(\eta)\) 的法向腿在固定切盘所得质量为 \(O(\eta)\)，其余法向腿在盘上逐点有界（\(P_h\) 作用在切向有界窗上）；深度 \(O(\eta)\) 的切向腿在盘上亦为 \(O(\eta)\)，因为 \(1/|x_\parallel|\) 在横向二维局部可积。远盘先用两条未经截断的绝对导数远尾，取截断前后普通切向腿的远格差/远导数时保持法向截断与切向导数对易。固定 \(t\) 时根恰落切面的集合为零测。对离散接触分部求和时，\(q\) 向的格移不改变 \(I_j\)；两窗相隔固定正距离，故一格厚的端面及宽 \(\eta\) 的薄层费用分别为 \(O(R^{-1})\) 和 \(O(\eta)\)（在 \(\delta_R\mathcal C_R(j)\) 单位）。这样任取的 \(t_j\to t\) 都有同一差额零极限，证明紧区间上的一致性。

最后令 \(v_y=h(y_n/R)e_q\)，\(h\) 光滑且 \(h'\) 紧支；在无界切面以原平面耗尽取通量。记 \(\mathcal C_R[h]\) 为这次位移的实际磁接触，则
\[
 \sum_j [h((j+1)/R)-h(j/R)]N_R^{\rm pair}(j)
                  =2\gamma L_c\,\mathcal C_R[h]+o(1).
\]
这是因为 \(h(z_n/R)-h(y_n/R)\) 正是切口指示之差按上述格差的和，且 \(\sum_j|\Delta h_j|\le\|h'\|_1\)。证明覆盖扫过磁源的法向应变。一般切向也截断的紧支位移仍产生其它边界响应。

## 原正窗的剩余数值

对于切向相距 \(1.5q\) 的原正窗，\(\mathcal C_R\ge c_0>0\) 于已知无穷尺度。(1) 使平面余项化为
\[
 \mathcal D_R^{\rm flat}=(1-2r\gamma L_c)\mathcal C_R
                              -r N_R^{\rm conn}+o(1),\qquad
 1-2r\gamma L_c\ge 1-r r_1>0 .                                     \tag{5}
\]
若匹配成立，完整切面的四点全连通差须支付这个确定比例的磁接触。即使上、下窗的切向支撑互不重叠，式 (5) 仍给出该正缺额。其具体值由原磁二点留数和微观通量常数共同决定。全连通差及紧支位移的其余各面仍需要估计。

这个缺额有一个不使用临界温度小数值的下界。对有限原图，记 \(Z_\epsilon(K)/Z_+(K)\) 为按符号 \(\epsilon_e=\pm1\) 取键耦合 \(\epsilon_e K_e\) 与全取 \(K_e\) 的配分函数比。此比值关于每个非负 \(K_e\) 非增。确实，对数导数为 \(\epsilon_e\langle\tau_i\tau_j\rangle_\epsilon-\langle\sigma_i\sigma_j\rangle_+\le0\)。该比较可在两份自旋中直接证明。用 \(u=(\sigma+\tau)/2,\ v=(\sigma-\tau)/2\)，两系综共同的每根键指数是 \(K_e(1+\epsilon_e)(u_i u_j+v_i v_j)+K_e(1-\epsilon_e)(u_i v_j+v_i u_j)\)。被比较的 \(\sigma_i\sigma_j\pm\tau_i\tau_j\) 也是非负系数的单项式和。按幂级数展开共同权重并作每站独立自旋迹，各项均非负。

因此可只保留中心到六邻的六条键，以及每一对垂直邻点经它们的向量和绕中心的两键路。这十二条路各有自己的中点。所有保留键先取 \(t=\tanh K=1/5\)，因为 \(\tanh\beta_c\ge1/5\)（当 \(5t<1\) 时，用三维格的非回溯路径数上界二点的高温路径展开，易感率有限）。补回原图及临界键强只会降低翻号比。固定中心自旋为正，编号 \(0,1;\ 2,3;\ 4,5\) 表示三对相反邻点。将每个路中点求和，去掉与翻号集 \(F\) 无关的因子后，留下整数
\[
 B(F)=\sum_{s\in\{\pm1\}^6}
     \prod_{\substack{0\le i<j\le5\\\lfloor i/2\rfloor\ne\lfloor j/2\rfloor}}
                   (25+s_i s_j)
     \prod_{i=0}^5 (5+(-1)^{{\bf1}_{i\in F}}s_i).
\]
\(r_1\) 对应一根翻号边，\(r\) 对应四根横键中取三根，包含一对相反键。这 64 项的直接整数和给
\[
 r_1\le\frac{B(\{0\})}{B(\varnothing)}=\frac{513462102}{520908721},
 \qquad r\le\frac{B(\{0,1,2\})}{B(\varnothing)}
                                  =\frac{506383920}{520908721}.
\]
于是 (5) 中整个交叉配对所留的接触比例满足
\[
 1-2r\gamma L_c\ \ge\ 1-r r_1
 \ \ge\ \frac{11336943631656001}{271345895613855841}
 \ >\ \frac1{25}.
\]
