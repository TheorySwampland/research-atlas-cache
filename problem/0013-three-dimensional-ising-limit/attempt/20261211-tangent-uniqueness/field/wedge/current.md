# 单轴换面的一形式与可检验的面上范数

**条件等价。** 沿用[逐面装配](slab.md)、[换面导数](normal.md)的真实切线和候选上游。固定轴 $n=e_1$ 与变化 $n(\theta)=e_1\cos\theta+e_2\sin\theta$。本页不给换面可微性作预设。下面的面上量有限，恰足以给定一枚横窗上的一阶导数和白噪方差。推导只用锐面半群与体磁读数。解释为物理梯度时另用 05 [链式法则 (1)–(3)](../../../20261211-ising-c4-05/energy/chain.md)。**仍缺该量的有限性或消失。**

## 两端预测

写 $y=(t,z)$，$z\in\mathbb R^2$，$z_1$ 沿 $e_2$，$P_s=e^{-sD}$ 为真实面半群，$\xi_t$ 是平稳面过程，$\pi$ 是其不变律。取
$$
    F_h=e^{iX(h)},\qquad
    \mathcal L=t\partial_{z_1}-z_1\partial_t,\qquad
    \dot F_h=i X(\mathcal L h) F_h ,
            \qquad h\in C_c^\infty(\mathbb R^3;\mathbb R).
$$
这是将测试换成 $h\circ\operatorname{Rot}_\theta$ 时的导数，其中转动把 $n$ 送到 $n(\theta)$。在零面两侧分别取 $h_-,h_+$，支撑严格在 $t<0$、$t>0$，令
$$
     u=E[F_{h_-}\mid \xi_0],\quad v=E[F_{h_+}\mid \xi_0],\qquad
     \dot u=E[\dot F_{h_-}\mid \xi_0],\quad
     \dot v=E[\dot F_{h_+}\mid \xi_0].
$$
记 $\ell_a(g)=e^{-aD}\ell(g)$，$\ell=M^{-2}\Theta$ 取欧氏符号。以下在单张面上 $\ell(g)$ 作为负图泛函，配对使用双线性约定。对实 $g\in C_c^\infty(\mathbb R^2)$ 定义
$$
 \boxed{\quad
     B_g(h_-,h_+)=
        \ell(g)[\dot u\,v+u\,\dot v]
       +\ell(z_1g)[u Dv-(Du)v].
 \quad}                                                           \tag{1}
$$
第二项的符号按 $D\ge0$。取任意有限列这样的窗及复系数 $c_j$，定义
$$
 \mathcal E=\lim_{\tau\downarrow0}
         \frac1{2\tau}E\left|\sum_j c_j u_j(\xi_0)
                      (v_j(\xi_\tau)-v_j(\xi_0))\right|^2 .
                                                                    \tag{2}
$$
极限存在。确实每份 $u_j,v_j$ 有界且属于 $\operatorname{Dom}D$，分离高度给半群磨光。有界的型域函数对乘法封闭，由增量平方公式即见。将 (2) 的每项转成 $P_\tau$ 配对，$\overline u_i u_j$ 与 $\overline v_i v_j$ 均在型域，故可取极限。用 05 稿的物理梯度 $\nabla$ 和二次标记 $\mathfrak M$ 时它等于
$E\int|\sum c_j u_j\nabla v_j|^2d\mathfrak M$。

令 $C(g)$ 为使下式对所有这些有限列成立的最小非负常数，允许无穷。
$$
 \boxed{\qquad
         \left|\sum_j c_j B_g(h_{j,-},h_{j,+})\right|^2
                                     \le C(g)\,\mathcal E .
 \qquad}                                                          \tag{3}
$$

## 结论

$C(g)<\infty$ 当且仅当对每份 $\chi\in C_c^\infty(\mathbb R)$，$Q_{n(\theta)}(\chi\otimes g)$ 在零处有 $L^2(X)$ 强一阶导数，记作 $W(\chi g)$，并且此导数对 $\chi$ 的 $L^2(dt)$ 范数连续。此时精确有
$$
       \boxed{\quad
                  \|W(\chi g)\|_2^2=\tfrac12 C(g)\|\chi\|_2^2 .
             \quad}                                               \tag{4}
$$
换言之，$W$ 的这一个方向在时间上是白噪的二阶矩，未要求高斯。若 $C(g)$ 对每个实光滑紧支横窗都为零，单轴足以推出这枚切线的尺度律。若 $C(g)$ 对每份横窗都有限，便有[换面稿 (D)](normal.md)以及相应的正交性。$B_g$ 因而能用作不从角导数出发的面上判据。

## 负图和界面

对每个 $0<r<1/4$，半空间谱式给
$$
       \|(1+D)^{-r}\ell(g)\|_2<\infty,\qquad
       \|(1+D)^{-r}(\ell-\ell_a)(g)\|_2\le C_{g,r}a^r,
       \quad
       \|\ell_a(g)\|_2\le C_g\sqrt{\log(2/a)}
                        \quad(0<a<1).                             \tag{5}
$$
高能 $D\asymp H\ge1$ 的每档未加权平方范数由 $\rho([0,2H])\le C H$ 及 $1/(2D)$ 给常数。低端用空间两维积分。对增量再乘 $\min(1,aH)$ 即得中式。

下文用到的分离宽度为 $\delta$，$0<\delta<1$。若 $w$ 是一份离面至少 $\delta$ 的预测，原始读数在 $L^4$ 上一致有界，则
$$
    \|w\|_4\le C,\qquad \|D^{1/2}w\|_2\le C\delta^{-1/2}.
$$
后者将预测先取到距离 $\delta/2$ 的中间面。若 $u$ 另是同类的一致有界预测，则
$$
         \|(1+D)^r(uw)\|_2\le C_r \delta^{-r}.
                                                                    \tag{6}
$$
确实 $\|w(\xi_t)-w(\xi_0)\|_2\le C\min(1,\sqrt{t/\delta})$，而 $u$ 的四次范数增量由有界性至多 $C\min(1,(t/\delta)^{1/4})$。对乘积用 Hölder，再对增量平方按 $t^{-1-2r}dt$ 积分，用谱定理即得 (6)。单份固定分离窗的 $Du,Dv$ 可由法向测试微分得到，故 (1) 定义良好。

以下反复用锐面线性测试的共同短时估计。对固定有限盒和统一光滑的实横窗 $b$，
$$
     \|X_t(b)-X_0(b)\|_2\le C |t|^{1-\beta}\qquad(|t|\le1) .
$$
由二点核，平面内半径 $|t|$ 以内直接用 $K(r)\lesssim r^{-2\beta}$，其外用 $|K'(r)|\lesssim K(r)/r$ 与距离差 $O(t^2/r)$。任一固定有限阶范数有一致上盖，用 Wick 估计。故法向上取一次范数有界的窄平均，可在 $L^4$ 以某个固定正幂逼近锐面，取二次与八次插值即可。测试也可光滑地随时间变动。

## 先不求普通向量导数

对任意整窗 $h$，固定时间 $s$，令 $h_s(t,z)=h(s+t,z)$。用 $h_s\mathbf1_{t<0}$ 和 $h_s\mathbf1_{t>0}$ 取两份预测 $u_s,v_s$，这时没有空档。另取单调光滑 $\psi_\delta^-(t)$ 在 $t\le-2\delta$ 为一、$t\ge-\delta$ 为零，取 $\psi_\delta^+(t)=\psi_\delta^-(-t)$，两份均为固定窗缩放。用
$$
             h^\delta_{s,\pm}=h_s\psi_\delta^\pm
$$
取两侧的分离预测 $u_s^\delta,v_s^\delta$。这些预测和各自 $D$ 导数在每个紧 $s$ 段分别于 $L^2$ 收敛到 $u_s,v_s$ 和 $Du_s,Dv_s$，均有固定正幂速度。实际上对离面的测试 $k$，
$$
     D E[F_k\mid\xi_0]
           =\mp i E[X(\partial_t k)F_k\mid\xi_0]
                     \quad\text{于过去、未来依次取负、正号}.
$$
由将支撑再远移 $\tau$ 即施以 $P_\tau$ 得到。$\partial_t\psi_\delta^\pm$ 给的边值分别趋于 $-X_0(h(s,\cdot))$ 和 $+X_0(h(s,\cdot))$。法向积分其余部分直接收敛，删去窄层在 $L^4$ 只花 $O(\delta)$。用上一节上盖及 $D$ 的闭性，得
$$
  u_s'=-D u_s+iX_0(h(s,\cdot))u_s,\qquad
  v_s'= D v_s-iX_0(h(s,\cdot))v_s .                              \tag{7}
$$
导数在面空间中读，由平滑的 $h_s$ 直接求导。对环绕时间 $s$ 的角导数，在 $u_s^\delta,v_s^\delta$ 的 $\dot u,\dot v$ 中还要微分 $\psi_\delta^\pm$。由 $-z_1\partial_t$ 给出的一对边值分别为 $+iX_0(z_1h(s,\cdot))u_s$ 和 $-iX_0(z_1h(s,\cdot))v_s$。因此在 $\dot u_s^\delta v_s^\delta+u_s^\delta\dot v_s^\delta$ 中正好相消。两类导数在 (6) 中的原始 $L^4$ 费用都是常数，因为窄层的导数权一次范数有界。

现在固定 $f(t,z)=\chi(t)g(z)$。将旋转移至 $h,f$，可直接取标量导数
$$
    \mathcal C_h(f)=
      \left.\frac d{d\theta}E\big[F_h Q_{n(\theta)}(f)\big]
                                                  \right|_{\theta=0}.
$$
这里 $h,f$ 都换为与 $\operatorname{Rot}_\theta$ 复合的测试。用 $\ell_a$ 定义的装配作同一计算，导数随 $a\downarrow0$ 趋于 $\mathcal C_h(f)$，只用了两份固定测试 $f,\mathcal Lf$ 上的强收敛及 $F_h,\dot F_h$ 的普通二次性。

在高度 $s$ 条件于该面，利用两侧独立。$\mathcal L h$ 中的绝对时间拆成 $s+t$。同时在 $h,f$ 上取 $s\partial_{z_1}$ 的贡献因空间平移不变相消。$\mathcal L f$ 中 $-z_1\chi'(s)g$ 一项沿 $s$ 分部，作用在 $u_s v_s$，由 (7) 边值相消。余下为 (1) 中用 $\ell_a$ 的两项，其中旋转导数尚未对位置固定的两侧指示作导数。按上段以有空档的预测替换这两项时，多出的两枚角边值恰相消，全部其余误差至多 $C\delta^\epsilon\sqrt{\log(2/a)}$。再用 (5)–(6) 将 $\ell_a$ 换回 $\ell$，代价至多 $C_r(a/\delta)^r$。取 $a=\delta^2$，得到
$$
       \boxed{\quad
       \mathcal C_h(\chi g)
          =\lim_{\delta\downarrow0}\int \chi(s)
                   B_g(h^\delta_{s,-},h^\delta_{s,+})\,ds .
          \quad}                                                   \tag{8}
$$
这里同时微分两枚读数，未对一份孤立的尖时间点作角度微分。

## 不等式推出白噪

设 (3) 成立。给有限和 $F=\sum c_j F_{h_j}$，将 (8) 相加。对每个 $s$ 的分离预测用 (3)，所需证明只剩
$$
        \limsup_{\delta\downarrow0}\int_J \mathcal E_{s,\delta}\,ds
                                  \le \tfrac12\|F\|_2^2             \tag{9}
$$
于包含 $\operatorname{supp}\chi$ 的任意固定紧段 $J$。其中 $\mathcal E_{s,\delta}$ 取所有第 $j$ 份的 $u_{j,s}^\delta,v_{j,s}^\delta$。

写 $w_{ij,s}^\delta=E[\overline{F_{h_{i,s,-}^\delta}}F_{h_{j,s,-}^\delta}\mid\xi_0]$，未加 $\delta$ 时用整份过去。对每个 $\tau>0$，给定零面及未来，过去独立。故 (2) 中可用原过去变量代替其预测作上盖。将增量平方展开，用半群自伴性，得
$$
  2\mathcal E_{s,\delta}
   \le\sum_{ij}\bar c_i c_j E\left[
      -(D w_{ij,s}^\delta)\bar v_{i,s}^\delta v_{j,s}^\delta
      +w_{ij,s}^\delta
         \big(\overline{D v_{i,s}^\delta}v_{j,s}^\delta
              +\bar v_{i,s}^\delta Dv_{j,s}^\delta\big)\right].
$$
右边由 (7) 之前的收敛一致趋于去掉 $\delta$ 的同一表达式，因 $w_{ij}$ 只须对过去取测试 $h_j-h_i$。它恰是
$$
      \frac d{ds}\sum_{ij}\bar c_i c_j
                      E[w_{ij,s}\bar v_{i,s}v_{j,s}]
         =\frac d{ds}\|E[F\mid\text{时间 }s\text{ 及其以前的资料}]\|_2^2 .
$$
(7) 中三项的尖时间磁窗在乘积微分中抵消。这证明 (9)。所以
$$
          \left|\sum c_j\mathcal C_{h_j}(\chi g)\right|
              \le \sqrt{C(g)/2}\,\|\chi\|_2\|F\|_2 .                \tag{10}
$$


指数体窗线性张成在 $L^2(X)$ 稠密，并为旋转生成元的图核。确实它在旋转下不变，各窗有普通导数，用群上的光滑卷积先把普通稠密性变为图逼近，再对每个固定向量的卷积取 Riemann 和。对 $Q_n(\chi g)$，测试旋转的另一项 $Q_n(\mathcal L(\chi g))$ 本来就在二次空间。由 (10) 和生成元的伴随域，得到 $Q_n(\chi g)$ 在旋转生成元域内，(10) 的导数即强导数。此处先对实测试作，再复化。

由[换面稿 (3)](normal.md#变化的整块退回固定时间带)，时间支撑分离时增量正交，且与整段未来或整段过去的读数正交。由 $L^2(dt)$ 连续性与时间平移不变性，其方差必为 $\sigma(g)\|\chi\|_2^2$，$\sigma(g)\le C(g)/2$。例如可把有界协方差型视为 $L^2(dt)$ 上的算子，因不交支撑正交而与区间投影对易，因此是乘法，平移不变给常数。

## 从白噪恢复最优界

反过来，设此横窗的导数已存在且对时间二次范数连续。以 $W_{0,\tau}(g)$ 表时间窗 $\mathbf1_{[0,\tau]}$ 的导数读数，按二次闭包定义。它只读时间带及任意小的增厚，与整份过去和整份未来各自正交。对端点资料的正交也成立，因为时间面可从外侧逼近。对 (1) 的固定两份严格分离测试，在 $0<\tau$ 足够小时，
$$
       E[W_{0,\tau}(g)F_{h_-}F_{h_+}]
             =\tau B_g(h_-,h_+)+o(\tau).
$$
确实 (8) 在靠零的时间带内不必截空档，积分密度连续，指示窗可从内部逼近。条件到两端真面，左边等于
$E[W_{0,\tau}(g)u(\xi_0)v_\tau(\xi_\tau)]$，其中 $v_\tau$ 是 $h_+$ 在时间 $\tau$ 的预测。此步可先用内支撑光滑时间窗，使 $W$ 仅读开时间带，再由两面分隔和普通收敛取极限。由 $v=P_\tau v_\tau$ 和正距，$\|v_\tau-v\|_2=O(\tau)$。因此可换成 $v(\xi_\tau)$，代价 $O(\tau^{3/2})$，再减掉 $v(\xi_0)$ 不改变配对。

对有限组相加，Cauchy 及 (2) 即得
$$
            \big|\sum_j c_j B_g(h_{j,-},h_{j,+})\big|^2
                                 \le 2\sigma(g)\mathcal E .
$$
这与上节合成 (4)。时间反演交换两份预测并翻转角方向，故 $B_g$ 反对称，常数槽为零。它在 (2) 所给半范数的完备化上是连续线性泛函。按 05 的梯度实现，它由一枚平方可积的一形式给出，在指定的精确梯度上为零。白噪二阶矩本身并不排除这类无散度项。

最后，若每份 $g$ 都有 (3)，在固定一枚 $\|\chi_0\|_2=1$ 的光滑紧窗上，$g\mapsto W(\chi_0g)$ 由生成元闭性及闭图定理在固定紧支光滑空间上连续。由 (4) 得任意张量上的共同有限阶上盖。紧盒中用快降 Fourier 张量展开并在稍大的盒中乘固定截断，生成元闭性给全部紧窗的强导数。因此[换面稿 (5)](normal.md#如何弱化一阶存在性)适用。若所有 $C(g)=0$，则导数为零，逐面判据即得尺度律。
