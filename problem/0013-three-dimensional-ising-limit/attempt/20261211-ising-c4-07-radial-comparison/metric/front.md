# 不要求有限损失的应力长度振荡极限

在伸缩不变概率上。采用[整锥标准部分](../orbit/entropy.md#整锥内的标准部分)、[增广截锥的光面剖面](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)、[三类波的谱支撑](../../20261211-ising-c4-08-even-spectrum/parabola.md)、[真长度传递](../../20261211-ising-c4-08-even-spectrum/radial.md)及其候选前提。以下改写 [02 缩窄长度窗](../../20261211-ising-c4-02-entropy/loss/kernel.md)，保留其上半平面频率约定。主要改动是先对两份二次相位的系数分别积分，去掉对模期望或损失二幂带的上盖，允许整未来锥有非标准部分。

## 记号及结论

取 $2du\,dv-dy^2$，$2ab=M^2+k^2$，$b>0$，$a$ 是共轭平移，$k$ 为横动量，$Y=i\partial_k$。$\mathsf M$ 表内部质量，$\Lambda^2=\kappa$ 为真长度平方。令 $C_s=V_+\cap\{u<s\}$，$K_s$ 表 $-(2\pi)^{-1}\log\Delta_{C_s}$。整未来锥图的第一块为 $R_\infty$，$E=\mathbf1_{(0,1)}(R_\infty)$。$R_\infty=1$ 上允许非零投影。$E\mathcal H$ 上记 $D_+$ 为模生成元，$D_{\rm g}$ 为几何伸缩生成元，
$$
                e^{itL}=e^{itD_+}e^{-itD_{\rm g}} .
$$
这里不需 $K_*<\infty$。$E$ 与平移、正时向 Lorentz 群、空间反射、几何伸缩强交换。$L$ 在 $E\mathcal H$ 上也与这些变换强交换，见[标准部分的证明](../orbit/entropy.md#整锥内的标准部分)，其中用有限损失得到的迹点波图条件在此尚不使用。

按[主端内部表示](../global/angle.md#内部表示)取静止标签空间 $\mathcal V$，质量表示在类时部分为 $db\,dk\,dM/b$ 乘 $\mathcal V$。去掉共同常数。由上述对易性，$E$、$e^{itL}E$ 在此处是常内部算子，仍用原记号。具体先用平移、零旋转、轴向推进取出 $b,k$，再用几何伸缩取出 $M$。静止转动及横反射与之交换。

取 $i=\ell,t,w$，令 $v_i$ 为真实质量标签，$J_i f=v_i f(M)$，不另外除以标签范数。取半轴变换 $\mathcal B_\ell=\mathcal B_t=\mathcal H$ 为三半阶，$\mathcal B_w=\mathcal S$ 为正弦。允许再取 $v_c=v_t+v_\ell/2,\ \mathcal B_c=\mathcal C$ 为余弦。各列在真实长度上有支撑比较。将
$$
    V_i=\mathbf1_{\Lambda>0}J_i\mathcal B_i
$$
的输入和输出都作对数换元 $g(r)\mapsto e^{x/2}g(e^x)$，Fourier 核为 $e^{-i\xi x}$。其乘子 $m_i(\xi)$ 是上半平面有界解析角向量的边界值。按[径向稿](../../20261211-ising-c4-08-even-spectrum/radial.md)或 [02 乘子 (1)](../../20261211-ising-c4-02-entropy/loss/symbol.md)，$m_i(z)=u_i(1/2-iz)$，其中 $u_i$ 用所选列的相应变换。置
$$
   \chi_\ell=\chi_t=-e^{-i\pi/4},\qquad
    \chi_w=-i e^{-i\pi/4},\qquad \chi_c=e^{-i\pi/4},
    \qquad \rho_{ij}(I)=\langle E v_i,\mathbf1_I(L)E v_j\rangle .
$$
末式表示谱测度，以下写 $\rho_{ij}(d\lambda)$ 以免与长度变量混用。则
$$
 \boxed{\displaystyle
    \lim_{N\to\infty}\langle m_i(Nz),m_j(Nw)\rangle
      =\chi_i\overline{\chi_j}\int_{\mathbb R}
            \overline{z^{i\lambda}}\,w^{i\lambda}\,
                                     \rho_{ij}(d\lambda)
       \qquad(\Im z,\Im w>0).}                                     \tag{1}
$$
边界核在全 $\mathbb R^2$ 上也弱星收敛到同一表达。幂的辐角在 $[0,\pi]$ 中取值。用到的指数矩是
$$
             \rho_{ii}(-d\lambda)
                         =e^{-2\pi\lambda}\rho_{ii}(d\lambda).        \tag{2}
$$
故
$$
 \boxed{\displaystyle
      \lim_{\sigma\to\infty}\|u_i(\sigma)\|^2
          =\int e^{-\pi\lambda}\rho_{ii}(d\lambda)
          =\|Ev_i\|^2-\tfrac12\int(1-e^{-\pi\lambda})^2
                                              \rho_{ii}(d\lambda).} \tag{3}
$$
若 $Ev_i=0$，则 $u_i(\sigma)$ 普通范数趋零。若 $K_*<\infty$ 且 $i=\ell$，则 $Ev_\ell=v_\ell$，(3) 回到 02 的有限损失结果。对不同的真实 $\ell,t,w$ 两列，$\rho_{ij}=0$，因静止旋转与反射。剪切两列的正测度相等。也可将各列同时替换为[强投影](../orbit/subspace.md)后的列，(1) 仍用其新的 $v_i$。

## 标准部分上的指数矩

用 $\mathcal L$ 表全部真实应力单插入真空波的闭复张成。它约化几何伸缩，但不要求 $E\mathcal L\subset\mathcal L$。对实张量窗 $f$ 紧支于 $V_+$，大锥图含 $(T(f)\Omega,\overline{T(f)\Omega})$。将两槽投 $E$ 保持该图，因其标准直和分解。在 $E\mathcal H$ 中有
$$
 J_+ e^{-\pi D_+} E T(f)\Omega=E T(f)\Omega,
        \qquad e^{-\pi D_{\rm g}} E T(f)\Omega=-E T(f(-\,\cdot))\Omega .
$$
第二式直接由维数三和锥内管延拓，如[压缩场 (6) 前](../orbit/projected.md#端点共轭)，只对几何作用计算。联合谱给
$$
        J_+ e^{-\pi L} E T(f(-\,\cdot))\Omega=-E T(f)\Omega.        \tag{4}
$$
$J_+$ 反酉，保持动量谱且把 $L$ 变为 $-L$。在每个动量上，$f$ 与 $f(-\,\cdot)$ 的 Fourier 系数互为共轭，三枚应力标签的实际张量系数为实，容许各标签先换固定相位。$E$ 在各静止自旋分量上与旋转、反射对易，故 $E v_\ell,E v_t,E v_w$ 两两正交。于是 (4) 两端去掉 $J_+e^{-\pi L}$ 后的对应真空波等范。这对复窗以右端改用 $\bar f$ 成立。

支在过去锥的小菱形中所有窗的单插入真空波在 $\mathcal L$ 中稠密，由正能管唯一性。由上段的等范性及闭图，(4) 延至 $\overline{E\mathcal L}$，其中右端按每个标签的系数共轭。特别对每个实质量外变量测试 $g$，$J_+e^{-\pi L}(gEv_i)=-gEv_i$，允许整体相位依标签而变。由 $J_+$ 反转 $L$ 及谱投影即得 (2)。$v_c$ 也可直接由两列的正交性相加。若同时取 $P$ 投影后的列，用该投影对整锥图的双槽约化及[压缩场图 (4)](../orbit/projected.md)，同一证明成立，不需 $P\mathcal H$ 全部标准。

## 截锥酉的参数平均

对任意 $\eta\in L^1(dt)$，
$$
      \int\eta(t)e^{itK_s}dt
            \longrightarrow \left(\int\eta(t)e^{itD_+}dt\right)E
                                  \quad\text{强收敛}.               \tag{5}
$$
确实图第一块 $R_s=(1+e^{-2\pi K_s})^{-1}$ 强收敛到 $R_\infty$。将 $\eta$ 的 Fourier 值取在 $\log(x/(1-x))/(2\pi)$，由 Riemann–Lebesgue 在 $x=0,1$ 处以零延拓连续，故可用连续函数演算。这个证明刻意保留参数平均，在非标准部分没有使用无平均的酉极限。

采用
$$
         e^{itK_s}=e^{isa}e^{i(1-e^t)b(Y^2+\Lambda^2)/(2s)}
                                e^{itB} e^{-isa},\qquad
                         a=(\mathsf M^2+k^2)/(2b).
$$
$e^{itB}$ 把 $b$ 换成 $e^t b$。由[截锥公式](../global/standard.md#切面趋向无穷)或 [02 单包判据 (2)](../../20261211-ising-c4-02-entropy/loss/limit.md#截锥模酉)在本单位下得到。给定 $f,g\in L^2(\mathbb R_+,dM)$，置
$$
 X_{i,N}(\gamma,f)=e^{-i\gamma\Lambda^2/N}\,
       J_i\!\left[e^{-i N M^2/(4\gamma)}
                             (2\gamma)^{-1/2} f(M/(2\gamma))\right],
                       \qquad \gamma>0,\ N=s .
$$
对 $K_s$ 的两端用外波 $\varphi(b)\psi(k)b^{-1/2}f(M/b)v_i$ 和 $\varphi'(b)\psi'(k)b^{-1/2}g(M/b)v_j$，撇号在此只区别两个函数。内部因子恰给
$$
     \langle X_{i,N}(b/2,f), X_{j,N}(be^t/2,g)\rangle .
$$
横向因子为 $\langle\psi,U_{b,t,N}\psi'\rangle$，其中
$$
        U_{b,t,N}=e^{i c k^2} e^{i dY^2} e^{-i c e^{-t} k^2},
            \qquad c=N/(2b),\quad d=b(1-e^t)/(2N).
$$
该酉强趋 $D_t^k:\psi(k)\mapsto e^{t/2}\psi(e^t k)$。例如在 $d\ne0$ 用一维自由核，指数里的 $c k^2-(k-k')^2/(4d)-c e^{-t}k'^2$ 等于 $-(k'-e^t k)^2/(4de^t)$，因为 $4cd=1-e^t$。故 $U_{b,t,N}=D_t^k e^{i de^tY^2}$，$t=0$ 同样。对两枚相同的正高斯，极限矩阵元在任意紧 $t$ 段有正下界。

右侧几何伸缩在三变量上取 $e^t$ 倍的参数，总酉系数为 $e^t$。质量波采用 $b^{-1/2}g(M/b)$，故 $b,M$ 的同时伸缩保留其函数变量，余下系数恰给 $D_t^k$。由 (5) 取两端内积，选择上述高斯并除去共同连续非零因子。以 $\varphi,\varphi'$ 及 $\eta$ 作紧支光滑测试的有限和，改用 $\gamma=b/2,\ \delta=be^t/2$，得
$$
 \langle X_{i,N}(\gamma,f), X_{j,N}(\delta,g)\rangle
        \ \longrightarrow\
          \langle f,g\rangle\int(\delta/\gamma)^{i\lambda}
                                                       \rho_{ij}(d\lambda)
                 \quad\text{弱星于正象限}.                         \tag{6}
$$
确实在任一正紧矩形内，可令 $\eta$ 抵消横向因子，再用两枚乘积测试作稠密逼近。两端内积有与全部参数无关的范数上盖。这里 $\delta,\gamma$ **独立**，不要求在一条固定的比值直线上已有极限。

## 两次去掉二次相位

在真实长度坐标作共同伸缩 $U_N^{-1}$。对紧正段内的光滑 $f$，半轴变换给
$$
 \sqrt N\,\mathcal B_i\!\left[
    e^{-iNM^2/(4\gamma)}(2\gamma)^{-1/2} f(M/(2\gamma))
                           \right](Nr)
       =\chi_i e^{i N\gamma r^2} f(r)+o(1) \quad\text{于 }L^2(dr).   \tag{7}
$$
在正紧 $r$ 段用定相即可。三半阶核里的 $\sin(NrM)/(NrM)$ 项乘回 $\sqrt N$ 后是 $O(N^{-1/2})$。其余各核的 $e^{iNrM}$ 部分对应 $M=2\gamma r$，负号指数在此无定相。以 $M=2\gamma l$ 换元，正号的积分核含
$\sqrt{N\gamma/\pi}\exp(-iN\gamma(l-r)^2)$，极限单位相位为 $e^{-i\pi/4}$，再乘 $-1,-i,1$ 分别给所列三半阶、正弦、余弦常数。用紧段上与主项内积的极限和两边范数相等即给全半轴收敛。对 $\gamma$ 只须逐点成立后按有界性作紧支平均。

记 $V_i^{\rm all}=J_i\mathcal B_i$。伸缩交织及 $\Lambda$ 的伸缩给
$$
  U_N^{-1} X_{i,N}(\gamma,f)=\chi_i A_{i,N}(\gamma,f)+o(1),\qquad
   A_{i,N}(\gamma,f)=e^{-iN\gamma\Lambda^2}
                       V_i^{\rm all}[e^{iN\gamma r^2} f(r)] .
$$
核心是对于 $\alpha\in C_c^\infty(0,\infty)$，在真实长度的正部分有
$$
 \boxed{\quad
      \int\alpha(\gamma) A_{i,N}(\gamma,f)\,d\gamma
        = f(r)\!\int\alpha(\gamma)m_i(2Nr^2\gamma)\,d\gamma+o(1)
                         \quad\text{于普通二次范数}.                 \quad} \tag{8}
$$
零长度部分的左边为 $o(1)$。这里 $r$ 在右侧作为真实长度的谱坐标，未令真实长度等于参考长度。零长度项只需在输入处作 $\gamma$ 积分，$r$ 支离零，得任意逆幂小。

证明 (8)。设 $x=\log\lambda,\ y=\log r,\ g(y)=e^{y/2}f(e^y)$。取 $k_i$ 为有界向量乘子 $m_i$ 的卷积核。$h(z)=\int\alpha(\gamma)e^{i\gamma z}d\gamma$ 是 Schwartz 函数。在 $x$ 点，积分后的核是
$$
          k_i(x-y)\,h\big(N(e^{2y}-e^{2x})\big)g(y).
$$
卷积核对任意一个 Schwartz 测试 $\psi$ 的配对范数至多
$\|m_i\|_\infty\|\widehat\psi\|_1/(2\pi)$。固定一个含 $\operatorname{supp} g$ 邻域的紧 $x$ 段。在此段，用变量 $t=N(y-x)$，将
$$
  h\big(Ne^{2x}(e^{2t/N}-1)\big)g(x+t/N)
       \quad\text{换为}\quad h(2e^{2x}t)g(x).
$$
差的 $L^1(dt)$ 范数及二阶导数的 $L^1(dt)$ 范数均为 $O(N^{-1})$，一致于此段。确实在 $|t|\le C N$ 内，相位参数与 $t$ 同号且模可比于 $|t|$，差至多 $C't^2/N$，一、二阶导数差至多 $C'|t|/N,C'/N$，结合 $h$ 的快降即可。常数 $C$ 可取足够大使 $|t|>CN$ 时第一项连同其导数为零，第二项快降。于是 Fourier 一次范数为 $O(N^{-1})$。该范数不受换元平移和尺度影响。换后的核积分恰给 $g(x)\int\alpha(\gamma)m_i(2Ne^{2x}\gamma)d\gamma$。

须另处理 $x\to-\infty$ 时前述逐点上盖无法直接积分的问题。设 $\operatorname{supp}f\subset[a,b]$，$0<a<b$。在 $\lambda<a/2$ 或 $\lambda>2b$，用光滑谱截断夹在左、右，输入截断支于 $[a,b]$，相位差 $\lambda^2-r^2$ 离零。可直接用双谱乘子
$$
         H_N(d)=\chi(d)h(-N d),\qquad d=\lambda^2-r^2 ,
$$
$\chi$ 光滑，在 $|d|$ 足够小处为零，在上述差集为一。$\|\widehat H_N\|_1=O_m(N^{-m})$ 任意 $m$，仍用函数和二阶导数的一次积分。按 Fourier 反演，其双谱作用是幺正共轭
$e^{it\Lambda^2}V_i^{\rm all}e^{-it r^2}$ 的加权积分，算子范数同阶。为核验谱截断内的核替换，先将两端谱限于紧集并用简单谱逼近，强极限后再去紧集。故此项在二次范数任意幂小。结合正紧段即证 (8)。

## 读回边界核

取 $\alpha,\beta$ 两枚独立测试和 $f,g$ 两枚长度窗，在 (6) 左侧用 (7)–(8)。令
$$
         H_{ij,N}(x,y)=\langle m_i(Nx),m_j(Ny)\rangle .
$$
若 $H$ 是任一弱星聚点，则
$$
 \begin{split}
  &\overline{\chi_i}\chi_j
   \int \bar f(r)g(r)\,
         \overline{\alpha(\gamma)}\beta(\delta)
               H(2r^2\gamma,2r^2\delta)\,dr\,d\gamma\,d\delta\\
  &=\langle f,g\rangle
      \int\overline{\alpha(\gamma)}\beta(\delta)
                (\delta/\gamma)^{i\lambda}
                         \,d\gamma\,d\delta\,\rho_{ij}(d\lambda).
 \end{split}
$$
左边取极限先在 $\gamma,\delta$ 变元，因 $r$ 支在正紧集，变后的测试一次可积。对可数稠密测试组及几乎每个 $r$，上式给 $H$ 在正象限的值，即 (1) 的边界公式。常数的相位为 $1/(\overline{\chi_i}\chi_j)=\chi_i\overline{\chi_j}$。

由 (2) 和谱 Cauchy，$\int (1+e^{-2\pi\lambda})\,|d\rho_{ij}(\lambda)|<\infty$，故 (1) 右端全轴的有界边界值及内部的反全纯、全纯性成立。对聚点核在两变量分别作 Poisson 积分得到同类型的解析函数，因原核的 Poisson 积分就是两枚乘子的内部内积。两类核在正象限相同，依次用单变量的有界全纯唯一性，或按 [02 全轴延拓](../../20261211-ising-c4-02-entropy/loss/kernel.md#从正频延拓到全轴)先对另一正半轴作测试，得全平面相同。因聚点唯一，(1) 及边界弱星收敛成立。(3) 取 $z=w=i$，再用 (2)。

### 范围

* 若 $Ev_i\ne v_i$，(1) 只看到该标准部分，不能从两个边界参数独立的弱星极限取得对角线上的强极限。漏掉的部分可以在窄长度窗缩放后逃到无穷。
* 若 $Ev_i=v_i$，则 (1) 的对角内积在两条实半轴均为 $\|v_i\|^2$。因此 [02 全部缩窄窗 (3)](../../20261211-ising-c4-02-entropy/loss/kernel.md)可原样使用，结论不需要先知该列的模期望有限。
* 若 $E$ 上剩余谱全部在零，仍须排除 $E^\perp$。本页未达到该结论。
