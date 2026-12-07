# 上磁端立方环中交叉配对的系数

对上磁端 \(y\) 周围的完整立方环，双线性化后的两种交叉配对有同一个可以由原磁二点函数直接读出的系数。它随外半径增长。沿下文给出的一列介观半径，真正的四点连通项抵消该系数至相对 \(o(1)\)。固定微观半径时，交叉配对本身可以算到绝对 \(o(1)\)。

取[已固定的正磁窗及接触](source-crossing-drift.md)，\(q=e_1\)，\(G(v)=\langle\sigma_0\sigma_v\rangle\)，\(A_R^2=R^3\chi_R\)。令 \(B_s(y)=\{X:|X-y|_\infty\le s\}\)，\(S_{k,L}=B_L(y)\setminus B_k(y)\)，\(1\le k<L=o(R)\)。原四奇键取向 \(J_X\) 和原 Wick 四次 \(V_X^{(4)}\) 的环读数分别记为 \(\mathcal U_{k,L}\)，两者均按 \(R/A_R^2\) 乘原两窗 \(g(y/R) f(z/R)\) 计，\(J_X\) 的有源期望另乘 \(G(y-z)\)。在这个环上，两者分别精确等于下式的两磁端插入
\[
 O_X=(\sigma_{X-q}-\sigma_{X+q})
     \left(c_0\sigma_X+c_1\sum_{b\in I}\sigma_{X+b}\right),
 \qquad I=\{\pm e_2,\pm e_3\}.
\]
\(J\) 的系数是 \((c_0,c_1)=(-(4t+d_0),1)/(2d_0^2)\)，\(t=\tanh\beta_c,\ d_0=t^{-1}-t\)。\(V^{(4)}\) 的是 \((1/a_3,-a_1/a_3-g_3)\)，其中 \(a_1=[\tanh(4\beta_c)+2\tanh(2\beta_c)]/8\)，\(a_3=[\tanh(4\beta_c)-2\tanh(2\beta_c)]/8\)，\(g_3=G(2e_2)+2G(e_2+e_3)\)。这里对 \(X\) 的条件期望保留了整个原 Wick 四次的六点全连通及 \((3+1)(1+1)\) 分裂。[非磁端条件恒等式及逐面通量](source-annulus-flux.md)

在 \(O_X\) 的每个双线性单项中，用两种磁端交叉配对相加所得读数记作 \(\mathcal P_{k,L}\)，用四点全连通累积量所得读数记作 \(\mathcal K_{k,L}\)。局部均值因 \(q\) 反射为零，故 \(\mathcal U_{k,L}=\mathcal K_{k,L}+\mathcal P_{k,L}\)。这一步的分拆是在单点条件化之后作的。它给出原四次或奇键计数的总和；其 \(\mathcal P_{k,L}\) 与条件化以前的六点分拆属于不同的累积量展开。

## 原磁二点给出的面系数

对 \(s\ge1\)，令 \(F_s=\sum_{p\cdot q=0,\, |p|_\infty\le s}G(sq+p)\)，\(F_s^+=\sum_{p\cdot q=0,\,|p|_\infty\le s}G((s+1)q+p)\)。记 \(A=c_0+4c_1\)，
\[
 M_s=-2A[(s+1)F_s+s F_s^+]+8c_1(F_s-F_s^+).
\]
在原 Ward 单位中成立
\[
 \mathcal P_{k,L}=-(M_L-M_k)\mathcal C_R+
 O\!\left(\frac{(L+1)^3F_L+(k+1)^3F_k}{R^2}\right).                \tag{1}
\]
特别地，取 \(L=o(\sqrt R)\) 时误差绝对趋零。

为证明系数，先将环的双线性多项式写作两立方体之差。在整个 \(B_s(y)\) 内**定义**双线性多项式的和，包括中心 \(X=y\)；作差后才使用非磁端等式。以 \(h=X-y\)，轴槽偏移 \(a=-q,+q\) 的系数为 \(\delta_a=1,-1\)，横槽偏移 \(b=0\) 的系数为 \(c_0\)，\(b\in I\) 的系数为 \(c_1\)，统记为 \(c_b\)。若 \(v=z-y\)，交叉配对是下列有限带符号卷积
\[
 \sum_{h,a,b}\delta_a c_b
 [G(h+a)G(v-h-b)+G(h+b)G(v-h-a)],\qquad |h|_\infty\le s .
\]
记远磁腿的位移为 \(u=h+b\) 或 \(h+a\)。卷积权在 \(q\) 反射下为奇，在两个横向坐标反射下为偶。零次和所有二次矩消失，一次矩只剩 \(q\) 分量，其值为
\[
 A\sum_{|h|_\infty\le s} h_q [G(h-q)-G(h+q)]
             -2\sum_{|h|_\infty\le s,b}c_bG(h+b).                  \tag{2}
\]
固定 \(p\) 后沿 \(-s\le h_q\le s\) 换元，第一和减去 \(2A\sum G(h)\) 给 \(-2A[(s+1)F_s+sF_s^+]\)。余下横向两个方向的双边格差，由立方对称共同给 \(8c_1(F_s-F_s^+)\)。这证明 (2) 恰为 \(M_s\)。

为控制误差，在上述同一个多项式上先作格散度求和，用六个面的有向双线性单项列出交叉配对。对每个单项，\(u\) 在其面元附近有界步内，另一条从 \(y\) 到面元的线至多为对应面格点处 \(G\) 的常数倍。这里用 GKS 沿有限短路比较平移有界步的两点函数。因此卷积权总变差至多 \(C F_s\)，且 \(|u|_\infty\le s+2\)。两种表示的一次矩相同，也可在逐双线性单项上直接取交叉配对再分部求和得到。移位 \(u\) 全部转移到 \(f((z+u)/R)\)，泰勒展开至二次，已消失的三类矩按上述反射精确消去。带一次 \(R\) 因子的余项至多 \(C(s+1)^3 F_s/R^2\)，因为测试的各阶导数可用固定紧支包络控制，平移 \(o(R)\) 保持 \(A_R^{-2}\) 下二点总质量有界。剩余因子为 \(M_s A_R^{-2}\sum g(y/R)(\partial_q f)(z/R)G(z-y)\)。精确接触中的 \(G(y-q-z)-G(y+q-z)\) 把相反的中心差转到 \(f\) 上，故此因子为 \(-M_s\mathcal C_R+O(|M_s|/R^2)\)。将两面相减即得 (1)。临界磁二点红外上界给 \(F_s\le C(s+1)\)，推出所述绝对误差。

## 面系数的符号与增长

两个读数均有 \(A<0,\ c_1>0\)。对 \(J\)，只需 \(4-3t-1/t<0\)，由 \(t<0.253<1/3\) 得到。对 \(V^{(4)}\)，写 \(u=\tanh(2\beta_c)=2t/(1+t^2)<1/2\)，则 \(4a_1=u+u/(1+u^2)<1\)，且 \(-a_1/a_3=(2+u^2)/u^2>3\ge g_3\)。故 \(A=(1-4a_1)/a_3-4g_3<0\)。[原临界耦合的红外数值证书 (4)](source-exterior-deficit.md)

坐标镜比较给 \(0\le F_s^+\le F_s\)。此外有限集判据对任意临界立方体给
\(1\le t\sum_{x\in B_s,w\notin B_s,\,x\sim w}\langle \sigma_0\sigma_x\rangle_{B_s,\beta_c}\le6tF_s\)。
第二步用自由边界单调性，面棱上出盒的每条键各计一次。因而对两种系数都一致有
\[
       c\le F_s\le C(s+1),\qquad
       c (s+1)F_s\le M_s\le C(s+1)F_s.                             \tag{3}
\]
使用的是 Duminil-Copin–Tassion 在临界点的 \(\varphi_{\beta_c}(S)\ge1\)。[有限集判据，第 2 节](https://arxiv.org/abs/1502.03050)

## 介观面上的真实连通抵消

以 \(\epsilon(b)\) 记两根相邻、两个远端均距根至少 \(b\) 时，独立有源电流并图中两根不通概率的上确界。使用 [Ising cache 的固定近根结论及对局部偶插入的比较](fixed-root-cancellation.md)，有 \(\epsilon(b)\to0\)。这个定性输入仅用于本节的连通抵消，(1)–(3) 独立于它。对绝对 Ward 读数，立方体外面的完整双线性通量 \(\mathcal T_s\) 满足
\[
       |\mathcal T_s|\le C R\,\epsilon(s-4)F_s,\qquad
       |\mathcal T_s|\le C\chi_s,\qquad 5\le s=o(R).                \tag{4}
\]
第一界中，对面上每个单项先扣除真空期望，因为有向整面的真空值为零。每个局部二点积的协方差由有界步路径上的键能协方差控制。每条键能协方差的两项 switching 式给 \(\epsilon(s-4)\) 乘二点交叉配对。近磁端距此路径至少 \(s-4\)，远磁端距它至少 \(cR\)。从 \(y\) 到该路径的线至多为面格点处 \(G\) 的常数倍，远腿在原磁窗下的总质量为 \(O(1)\)。逐面格点求和得第一界。第二界使用过 \(y\) 的镜，面通量为奇，投影远腿后按格线求原函数；[此前的单层面估计](source-annulus-flux.md)的同一证明给 \(C\chi_s\)。\(\mathcal T_s\) 始终指在整个立方体上由双线性多项式散度定义的边界读数，单独在 \(X=y\) 应用原局部条件化会多出磁端项。

取
\[
 k=\lfloor\log(2+R)\rfloor,\qquad
 L=\big\lceil R\max\{R^{-1/4},\,\sqrt{\epsilon(\lfloor\sqrt R\rfloor)}\}\big\rceil .
\]
则 \(L/R\to0\)，且 \(R\epsilon(L-4)/L\to0\)。由 (3)，\(M_k=O((k+1)^2)=o(M_L)\)；由 (4)，\(|\mathcal U_{k,L}|=|\mathcal T_L-\mathcal T_k|=o(M_L)\)。式 (1) 的误差亦为 \(o(M_L)\)。沿原接触 \(\mathcal C_R\ge c_0>0\) 的尺度，遂有
\[
 \frac{\mathcal P_{k,L}}{M_L\mathcal C_R}\to-1,\qquad
 \frac{\mathcal K_{k,L}}{M_L\mathcal C_R}\to 1,\qquad
       M_L\ge cL\longrightarrow\infty .                             \tag{5}
\]
两项在同一个趋于零的物理环内计算。其磁端距离、测试函数和 Ward 因子始终与原问题相同。

在 \(L=o(\sqrt R)\) 上，(1) 还可直接用于绝对精度。以 \(J\) 的 \(M_s\) 和 \(\mathcal K_{k,L}\) 代入[原四次、六次的恒等式 (1)](four-odd-bond-balance.md)，令 \(\mathcal W_{\rm rest}^+=\mathcal W_R^+-\mathcal U_{k,L}\)，得到
\[
 \mathcal D_R^{\rm flat}
 = [1-r+r\bar\ell_R-rd_0(M_L-M_k)]\,\mathcal C_R
   + rd_0(\mathcal W_{\rm rest}^++\mathcal K_{k,L})+o(1).
\]
紧支读数把环外换作原加权和并加回 \(\mathcal L_R^{(q)}(w)\)。式 (5) 支付的是发散系数的相对精度；最后一式中连通面项和环外读数的有限带符号部分仍待确定。

## 原四次分裂中远磁端落在轴槽的一项

在 \(V_X^{(4)}=d_X H_X\) 中写
\[
 H_X=e_3((\sigma_{X+b})_{b\in I})-g_3\sum_{b\in I}\sigma_{X+b}
     =\sum_{\substack{T\subset I\\|T|=3}}:\!\prod_{b\in T}\sigma_{X+b}\!: .
\]
\(d_X=\sigma_{X-q}-\sigma_{X+q}\) 与每个横槽的真空收缩为零，故这一分拆可以在原未条件化的四次 Wick 多项式中逐槽进行。取原 \((3+1)(1+1)\) 分裂里远端 \(z\) 落在轴向单槽、近端 \(y\) 落在另三槽的全部项，记其环读数为 \(\mathcal S_{d,z}\)。令 \(h(s)=\langle H_s\sigma_0\rangle\)。有
\[
 \mathcal S_{d,z}=2\mathcal C_R\sum_{s\in S_{k,L}(0)}h(s)
  + O\!\left(\frac{(L+1)^2}{R^2}\sum_{s\in S_{k,L}(0)} |h(s)|\right),
 \qquad -h(s)\asymp G(s).                                           \tag{6}
\]
沿 \(\mathcal C_R\ge c_0\) 的尺度，这一原分裂项为负，绝对值与 \(\chi_L-\chi_k\) 可比。\(L=o(\sqrt R)\) 时，(6) 在绝对 Ward 精度给出这个分裂项，因 \(\chi_L\le CL^2\)。

确切地说，\(h(s)\) 是四个四点累积量之和。固定一组三槽，记 \(u_i=s+b_i\)。在两份独立原电流 \((u_1u_2),(u_30)\) 的并图中，
\[
 -\kappa_4(\sigma_{u_1},\sigma_{u_2},\sigma_{u_3},\sigma_0)
  = 2G(u_1-u_2)G(u_3)
       \mathbb P(u_1\longleftrightarrow u_3).
\]
有限自由盒中给定两色各自的逐边奇偶后，第一色在各键的重数独立；奇键必为正，偶键具有正重数的条件概率是 \(1-1/\cosh\beta_c\)。故 \(u_1,s,u_3\) 两步路径仅凭第一色全开的概率至少 \((1-1/\cosh\beta_c)^2\)，一致于所有允许的奇偶记录。取自由耗尽，GKS 在有限短路上给 \(G(u_1-u_2)\ge t^2,\ tG(s)\le G(u_3)\le t^{-1}G(s)\)，得到 (6) 的双边比较。使用的概率指电流正重数，并图的连接率及四点恒等式可参见[固定近根的 switching 公式](fixed-root-cancellation.md)。

该分裂的另一条腿恰为 \(G(z-y-s+q)-G(z-y-s-q)\)。把这两个格移转到 \(f\)，得到 \(R[f((z+s-q)/R)-f((z+s+q)/R)]\)。按 \(s,-s\) 配对，\(h(s)=h(-s)\)，故与 \(s=0\) 处同一中心差的偏差至多 \(C |s|^2/R^2\) 乘固定紧支包络。未移动的中心差在 \(A_R^{-2}\sum g(y/R)G(z-y)\) 下正好等于 \(2\mathcal C_R\)，从而证明 (6)。

还可把远端 \(z\) 落在**含轴向差的三槽**、近端落在单个横槽的项一并纳入同号上界。对 \(z_q<X_q\)，过 \(X\) 的 \(q\) 镜给
\[
 -G(b_i-b_j)\langle d_X\sigma_z\rangle
 \ \le\ \kappa_4(d_X,\sigma_{X+b_i},\sigma_{X+b_j},\sigma_z)\ \le 0 .
\]
事实上，\(\langle d_X\sigma_z\rangle\) 给差侧非负的条件二点核，随异号域增大；固定面二点 \((i,j)\) 随之减小。折叠域 FKG 将共同矩上盖为它们边缘的乘积，下界由共同矩非负给出。其余两种配对因 \(d_X\) 与面上自旋的二点为零而消失。[同一过站镜的条件比较](magnetic-source-neighborhood.md) 在整个环上 \(z_q<X_q\)，近端单腿 \(G(y-X-b)\) 非负。故远端接含 \(d_X\) 的块的**所有**原分裂总和严格为负，其模至少 \(|\mathcal S_{d,z}|\)。上界用刚才的二点差乘近线，再把格差移至远磁窗；对有界横槽偏移的近线用 GKS，得到 \(C\sum_{s\in S_{k,L}(0)}G(s)\)。因此这整个取向分组的模也是 \(\Theta(\chi_L-\chi_k)\)。尚余近端接含 \(d_X\) 的块的分裂和原六点累积量。

## 近磁端落在含轴槽的块

令 \(D(s)=G(s-q)-G(s+q)\)，\(Q_s=\sum_{|v|_\infty\le s}v_qD(v)\)，\(Q_{k,L}=Q_L-Q_k\)。逐点有 \(v_qD(v)\ge0\)，并且
\[
 Q_s=2\chi_s-2[(s+1)F_s+sF_s^+],\qquad c\chi_s\le Q_s\le2\chi_s
 \quad (s\ \text{充分大}).                                          \tag{7}
\]
第一式就是前述逐列分部求和。为得下界，固定小常数 \(a>0\)，取 \(b=\lfloor as\rfloor\)，只留 \(|p|_\infty\le b,\ 1\le n\le s\) 的列，把 \(n\) 换为 \(\min(n,b+1)\)。写 \(G_n=G(nq+p)\)，该列损失后的和为
\(\sum_{j=1}^{b+1}[G_{j-1}+G_j-G_s-G_{s+1}]\)。
两侧合计至少 \(\chi_b-C(b+1)^3G(sq)\)。滑动红外上界给 \(G(sq)\le C\chi_b/(b^2s)\)，可固定 \(a\) 使误差低于 \(\chi_b/2\)。固定比尺盒比较给 \(\chi_s\le C_a\chi_b\)。[滑动红外估计的使用区间](flat-flux-exhaustion.md)

若远端落在横向三槽、近端落在轴向单槽，记原分裂读数为 \(\mathcal S_{d,y}\)。存在常数 \(\lambda>0\)，在 \(L=o(R)\) 时
\[
          \mathcal S_{d,y}
          =(\lambda\mathcal C_R+o(1))\,Q_{k,L}.                      \tag{8}
\]
固定局部奇算符的单源 IIC 给 \(h(v)/G(v)\to-\lambda\)，(6) 的一致双边比较保证 \(\lambda>0\)。具体地把 \(\sigma_0H_0\) 展开成有限星键自旋的多项式，以局部奇偶读数求 \(h(v)/G(v)\)；远端 \(v\) 的所有逃逸方向给同一个极限。[同一原态的单磁腿极限](magnetic-source-neighborhood.md) 精确的配对是 \(D(s)h(z-y-s)\)。换元把 \(s\) 移至 \(f\)，将 \(s_q=j>0\) 的项和 \(q\) 镜像配对。两个 \(f\) 之差乘 \(R\) 是 \(2j(\partial_q f)(z/R)+O(j(L+1)/R)\) 乘固定支撑包络（误差项用包络）。故主系数恰为 \(Q_{k,L} A_R^{-2}\sum g(y/R)(\partial_q f)(z/R)h(z-y)\)。此处再用单源极限及 \(|h|\le CG\)，换回 \(-\lambda G\) 的代价为 \(o(1)Q_{k,L}\)。接触的同一个负中心差给出 (8)。

若近端落在含 \(d_X\) 的三槽、远端落在横向单槽，环上每一对 \(s_q=\pm j\) 的读数合计均非负。右侧 \(j>0\) 时近端在 \(X\) 的左方，前节的折叠界把近端四点累积量夹在 \(-G(b_i-b_j)D(s)\) 和零之间，左侧恰为其反号。远端接单横槽的二点线在右侧小于等于左侧，由过 \(y\) 的 \(q\) 镜比较得到。故相加非负；镜面项为零。再将远腿二点镜差移至 \(f\)，每对花 \(CjD(s)\) 的 Ward 费用，合计不超过 \(CQ_{k,L}\)。

于是，对任意 \(L\to\infty,\ L=o(R)\)，取 \(k=\lfloor\log(2+L)\rfloor\)。由临界有限集下界 \(\chi_L\ge cL\)（加各半径的 \(F_s\)），\(\chi_k=O((1+k)^2)=o(\chi_L)\)。沿非零接触尺度，原四次 \((3+1)(1+1)\) 分裂按哪一端接含 \(d_X\) 的块，得到远端组 \(-\Theta(\chi_L)\)、近端组 \(+\Theta(\chi_L)\)。这些定向下界均独立于固定近根避让率。原六点累积量与两组相加才给整个 \(\mathcal V_{k,L}\)。

其中轴槽恰为单槽的两个方向还能合并。在这些半径下，单源极限也给 \(\sum_{s\in S_{k,L}(0)}h(s)=-\lambda\chi_L+o(\chi_L)\)。由 (6)–(8)，
\[
 \mathcal S_{d,y}+\mathcal S_{d,z}
 =-2\lambda [(L+1)F_L+LF_L^+]\,\mathcal C_R+o(\chi_L).              \tag{9}
\]
有无穷多个介观半径使 (9) 的主项与 \(\chi_L\) 可比。取[二进磁二点下界 (6)](reflected-split.md)中的好半径 \(N\)，令 \(L=\lfloor N/3\rfloor\)。MMS 给 \(F_L\ge (2L+1)^2G(Nq)\ge c L^2\chi_N/N^3\)，所以 \(L F_L\ge c'\chi_L\)。各 \(L\) 可与充分大的非零接触尺度 \(R\) 配成 \(L/R\to0\)。在这样的物理环上，即使把两个轴向单槽分裂方向都相加，仍是严格负的 \(\Theta(\chi_L)\)。式 (9) 控制了这一对原分裂的合计；另两类横向单槽分裂与全六点块仍须一并追踪到绝对精度。
