# 每个斜率区间上的角向亏损

**条件推导。** 使用[角向二阶式 (1)](angular.md)、t13v [非线性余量 (1)–(7)](../../20261211-ising-kac-fold/generator/spectrum.md)、07 [不变测度 (1)–(6)](../../20261211-ising-c4-07-radial-comparison/orbit/average.md)的强版和 01 [分离点速度 (3)–(4)](../../20261211-c4-01-dilation-order/gauge/balance.md)。最后一节另用本端[热流 (1)–(4)](../heat.md)。采用这些工作稿的候选输入，C 仍待证。

若 C 失败，07 给出伸缩非固定部分 $\mathcal U$ 上的非零正 Radon 测度 $\mu$，该测度伸缩不变，总质量可为无穷。选择该稿构造中的测度。记 $\sigma_s X$ 为 $X(e^s\cdot)$ 重选正单位后的切线，沿流微分记作点。下文给出这个失败分支所迫使的两个严格不等式，分别适用于任意固定窗和几乎每个固定动量。若 $C^1$ 函数只在实际取值的紧集附近有定义，一律先光滑截断到稍大的开邻域。

## 固定面窗

任取非零实 Schwartz 面窗 $f$，用[角向稿](angular.md)的 $V,M_f,H_f,J_2(f)$。记
$$
 \begin{aligned}
 F_f&=E\xi(f)^2,\qquad \eta_f=M_f/F_f,\\
 D_f&=\|V(f)-\eta_f\xi(f)\|_2^2/F_f,\\
 Q_f&=J_2(f)/F_f-\eta_f(1-\eta_f).
 \end{aligned}
$$
三个比均与场单位无关。对每个 Borel 集 $I\subset\mathbb R$，有
$$
 \boxed{\qquad
     \int_{\{\eta_f\in I\}} Q_f\,d\mu
            =-2\int_{\{\eta_f\in I\}} D_f\,d\mu .
 \qquad} \tag{1}
$$
若积分区域有正测度，右端严格负，允许等于 $-\infty$。左端的正部可积。特别不能在任一被 $\mu$ 看到的斜率区间内处处有 $J_2(f)/F_f\ge\eta_f(1-\eta_f)$。该比较的右侧只含方差及其一次导数。

证明时令 $f_s(x)=e^{-2s}f(e^{-s}x)$，先不改变磁单位求导。$F_{f_s}$ 在 $s=0$ 的一阶导数为 $-2M_f$，二阶导数为 $4H_f$。因此
$$
 \dot\eta_f=-2(H_f/F_f-\eta_f^2),\qquad
 Q_f=-\tfrac12\dot\eta_f-2D_f .
 \tag{2}
$$
第二式由角向稿 (1)。据 t13v [非线性余量判据](../../20261211-ising-kac-fold/generator/spectrum.md)，在 $\mathcal U$ 上 $D_f$ 对每个非零 $f$ 都严格正。其可测性由[剪切稿 (2) 后的对偶范数证明](shear.md#一致性与角向积分)或直接对 $V$ 用磁多项式对偶。下一节证明 $\dot\eta_f$ 绝对可积且任意 $C^1$ 函数 $h$ 都满足 $\int h'(\eta_f)\dot\eta_f\,d\mu=0$。将有限有号测度 $\dot\eta_f\,d\mu$ 推前到 $\eta_f$ 轴，所有连续测试都给零，故可对任意 Borel 集取指标，得 (1)。这里没有把无穷测度下的两个非负积分直接相减。

## 从分离点传至真面谱

记 $K_X(r)$ 为按 $K_X(1)=1$ 定标的磁二点，$c_X(p)$ 为其二维面 Fourier 密度，$p\ne0$。本节证明，对于以下读数中任意有限组的 $C^1$ 函数 $G$，
$$
       \int |\dot G|\,d\mu<\infty,\qquad \int\dot G\,d\mu=0 .
 \tag{3}
$$
允许的读数包括 $K_X(r)$ 的固定正半径值、$K_X$ 与任意面 Schwartz 函数的积分以及 $\partial^\gamma c_X(p)$ 的任意固定非零动量值。$(3)$ 覆盖 $\eta_f$，因为 $M_f$ 可对面 Schwartz 测试分部积分。无穷测度时单靠不变性不能得到 (3)。

若选择的是有限不变测度，紧性、滑动幂和非零频带的谱导数界给各读数及速度的一致有界性，由不变性直接成立。其余情况沿用 07 [时间平均证明 (3)–(6)](../../20261211-ising-c4-07-radial-comparison/orbit/average.md)，有 $\tau>0$、$r_*<1$、离散不变测度 $\mu_0$ 和 $D$ 满足
$$
 \mu=\frac{C}{\tau}\int_0^\tau(\sigma_s)_*\mu_0\,ds,\qquad
 \int D^{r_*}d\mu_0<\infty,\qquad
 \sup_{0\le s\le\tau}|\dot M_{\mathbf f}(\sigma_sX)|
                          \le C_{\mathbf f}D(X).
$$
这里 $0<r_*<1$，$M_{\mathbf f}$ 表 07 稿按固定分离二点 $C_0$ 归一的分离体磁矩。$\mu_0$ 对 $\sigma_\tau$ 不变。不存在给 $\mathcal U$ 正质量的不变概率时，01 稿的前提 (P) 自动成立。取该稿[速度上盖 (3)](../../20261211-c4-01-dilation-order/gauge/balance.md)的有限表及充分小 $\rho>0$，记
$$
 H(X)=\sup_{j\in\mathbb Z} e^{-\rho|j|\tau}
         \max_{\mathbf p\in\mathcal P}
       |M_{\mathbf p}(\sigma_{(j+1)\tau} X)
                        -M_{\mathbf p}(\sigma_{j\tau} X)| .
$$
它有界，且 $\int H^{r_*}d\mu<\infty$。确实对于 $0\le s\le\tau$，$H(\sigma_s X)$ 中第 $j$ 个差的绝对值至多 $C(D(\sigma_{j\tau}X)+D(\sigma_{(j+1)\tau}X))$，只需分两段沿流积分。用 $r_*$ 次幂的次加性和 $\mu_0$ 的离散不变性即可。该论证允许任意缩小正的 $\rho$，不要求改变已有的 $D$。

对 $|u|\le1$，由 01 [分离点速度 (4)](../../20261211-c4-01-dilation-order/gauge/balance.md)在固定分离几何的二点版、及参考单位再除以轴距一二点，
$$
       \left|\partial_s\log K_{\sigma_s X}(e^u)|_{s=0}\right|
                         \le C H(X).
$$
此处只用三维固定正距的点，不在面上使用三维碰撞积分。分离点值本身满足 (3)，只须在体内用分离小概率窗逼近，速度由该固定几何的 $C H$ 上盖。对一般 $u$，将
$$
 \log K_X(e^{u+v})=\log K_X(e^u)+\log K_{\sigma_u X}(e^v)
$$
沿流微分后，按长度至多一的区间相加。因 $H(\sigma_a X)\le C e^{\rho|a|}H(X)$，得到
$$
          |\dot K_X(s)|\le C H(X) K_X(s)\max(s^\rho,s^{-\rho}).
 \tag{4}
$$
上引 $H(\sigma_a X)$ 的估计对于非整倍 $a$ 是用 07 [单倍率稿 (8)](../../20261211-ising-c4-07-radial-comparison/orbit/trace.md)对 $\mathcal P$ 中每项先控其速度，再积长度 $\tau$，可将 $\rho$ 预先缩到该稿可用范围。取 $2\beta+\rho<2$，(4) 在平面原点可积。无穷远乘 Schwartz 函数可积。故可用固定紧环带上的 Riemann 和及两端截断，将 (3) 传至 $K$ 的面 Schwartz 配对，值一致逼近，速度在 $L^1(\mu)$ 逼近。有限多项复合时按普通链式法则同时逼近即可。

最后固定非零动量紧环带。由 t13v [面谱界 (2)](../../20261211-ising-kac-fold/generator/spectrum.md)，$c_X$ 在稍大的环带上所有固定阶导数一致有界。相同上界也适用于 $\dot c_X$，由
$$
 c_{\sigma_s X}(p)=e^{-2s}c_X(e^{-s}p)/K_X(e^s)
$$
可知。对 $\partial^\gamma c_X$ 用尺度 $\epsilon$ 的光滑卷积磨光，磨光核积分为一，至 $m-1$ 阶的非常数矩为零。可用同一紧支光滑核的有限个不同伸缩作线性组合。磨光读数是 $K_X$ 的面 Schwartz 配对，故其速度由 (4) 给出
$$
 \left|\partial^\gamma(\dot c_X\ast\psi_\epsilon)(p)\right|
                       \le C_m \epsilon^{-B}H(X).
$$
其中 $B$ 可与 $m$ 无关，例如对偶到位置空间后，测试绝对值至多 $C_{m,N}(1+|x|)^{|\gamma|}(1+\epsilon|x|)^{-N}$，取 $B=|\gamma|+4$ 即可。磨光误差至多 $C_m\epsilon^m$。取 $m/(m+B)=\theta>r_*$，按 $H(X)^{1/(m+B)}$ 优化，得
$$
            \sup_p |\partial^\gamma\dot c_X(p)|\le C_m H(X)^\theta
$$
上确界限于所选紧环带。$H=0$ 时直接送 $\epsilon\downarrow0$。先在稍大环带取得这一界，也就对原环带上全部小尺度磨光速度有同一可积上盖。送磨光尺度至零并用支配收敛，得全部 (3)。

## 定频版

设 $L_p=p\cdot\nabla_p$，$v_X(p)=1+L_p\log c_X(p)/2$。按[面谱稿 (1)–(3)](../../20261211-ising-kac-fold/generator/spectrum.md)，$N=(1-\Pi)V$ 的谱密度 $n_X$ 在每一枚非固定切线上几乎处处正。由[角向二阶式 (1)](angular.md)及 Fourier 分部，$J_2(f)$ 是乘数为 $j_X$ 的平移不变二次型，满足
$$
 \begin{aligned}
      J_2(f)&=\int j_X(p)|\widehat f(p)|^2\,\frac{d^2p}{(2\pi)^2},\\
      \frac{j_X}{c_X}
        &=v_X(1-v_X)+\tfrac12 L_p v_X-2\frac{n_X}{c_X}.
 \end{aligned}\tag{5}
$$
确实 $M_f,H_f$ 的谱密度分别为 $c_X v_X$ 和 $c_X(v_X^2+L_p v_X/2)$，而 $\|V(f)\|^2$ 给 $c_X v_X^2+n_X$。$\partial_s v_{\sigma_s X}(p)|_{s=0}=-L_p v_X(p)$。因而对几乎每个固定 $p\ne0$，同时对任意 Borel 集 $I$ 有
$$
 \boxed{\quad
   \int_{\{v_X(p)\in I\}}\left(\frac{j_X(p)}{c_X(p)}
                       -v_X(p)(1-v_X(p))\right)d\mu(X)
       =-2\int_{\{v_X(p)\in I\}}\frac{n_X(p)}{c_X(p)}\,d\mu(X).
 \quad} \tag{6}
$$
证明按 (3) 将 $L_p v_X\,d\mu$ 推前到 $v_X$ 轴。为核对可测性，对 $N$ 的谱测度取归一光滑卷积的逐点极限，取不到时赋零。各固定光滑紧支频窗平方的配对可测，由[剪切稿最后一节](shear.md#一致性与角向积分)的二次范数对偶得到，对复窗取实虚部再相加。由光滑平方逼近非负紧支连续测试，谱测度是 Borel 核，故密度版本联合可测。对 $\sigma$ 有限的 $\mu$ 用 Fubini，几乎每个固定 $p$ 下都有 $0<n_X(p)<\infty$ 对 $\mu$ 几乎处处成立。于是与 (1) 相同，若积分区域有正测度，则 (6) 严格负，允许负无穷。

## 真面热流的回归

取热窗 $f=f_t$，$U=\xi(f)$、$Z=U/\sqrt{F_f}$。记 $Y$ 为同一窗的标准化平移导数，$\beta$ 为 $Z$ 的零偏律，沿用[热流稿 (1)–(4)](../heat.md)。有
$$
 \begin{aligned}
    E[V(f)\mid U]&=E[-2t\Delta U\mid U],\\
 D_f&\ge \left\|E[-2t\Delta U\mid U]-\eta_f U\right\|_2^2/F_f\\
    &\ge
   \eta_f^2
    \frac{\left(E[Y^2\psi'(Z)]-\int\psi'\,d\beta\right)^2}{E[\psi(Z)^2]} .
 \end{aligned}\tag{7}
$$
末行可任取有界光滑函数及其有界一阶导数，分母须为正。首行将逐槽稿的恒等式用于单个重复窗再取指数，得到 $E[(V(f)+2t\Delta U)\psi(U)]=0$，指数测试稠密。第二行是正交投影。末行先按平移分部积分和热流稿 (1) 得
$$
  E\left[\frac{V(f)-\eta_f U}{\sqrt{F_f}}\,\psi(Z)\right]
      =\eta_f\left(E[Y^2\psi'(Z)]-\int\psi'\,d\beta\right),
$$
再用 Cauchy。取上确界可达到第二行的条件平方，因光滑紧支测试在这份标量律下二次稠密。

因此 (1) 给出的总亏损至少支付 (7) 的两倍。即便热窗的回归正好线性，(1) 的右边在非固定切线上仍严格负，因为它还计入垂直于该标量条件空间的部分。仍缺把真实模型的角向积分在某个有正质量的斜率区间上从下方控制到与 (1) 或 (6) 矛盾的程度。
