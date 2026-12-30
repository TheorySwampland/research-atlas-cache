# 分片格胞与有限维报告

本页推导特殊共形变换下的磁窗特征函数一阶式。采用[局部擦场](conformal-screen.md)的输入和以下明列的格点比较。对比 [Ising II][II]，本页在每个微观格距只用有限维高斯积分。连续极限只作用于磁矩、测试窗和一个固定域相似变换。未构造连续场对无限维白噪声的密度，也不要求在移动的观测尺度上取格距一致极限。

## 物理输入

令 $G(x)=E\sigma_0\sigma_x$，$g_R=\sqrt{G(\lfloor R\rfloor e_1)}$，$q=2\Delta\in(1,3/2)$。选择趋于无穷的整数 $R$，每个 $R$ 可取二幂。对任意固定 $t>0$ 假定 $g_{tR}/g_R\to t^{-\Delta}$。记

$$
       \xi_R(x)=g_R^{-1}\sigma_i,\qquad
       i\in (2\mathbb Z)^3,\quad x\in i/R+[-1/R,1/R)^3.
$$

相邻格胞中心相距两个格距。场的实测试沿此列依律及按所有混合矩收敛至 $X$，$X$ 依律具平移、正交及全实伸缩协变性，二点系数为一。只在最后几步使用这些对称性。若只给全格距极限，取 $R=2^k$ 可满足全部固定分层的镜面对格要求。若只给一列，允许每个固定 $N$ 将 $R$ 改成最近的 $4N$ 的倍数，需有紧倍率换元及二点归一化的相容性。

除[擦场 (1)、(2) 及赔率](conformal-screen.md)外，使用如下格点输入。

* 对半径 $s$ 内局部自旋读数 $U$ 与距离 $\ge t$ 的外读数 $V$，$t\ge C_0s$，
  $$
  |\operatorname{Cov}(U,V)|
      \le C(g_t/g_s)^{1+i}(s/t)^j E|U|E|V|.
      \tag{1}
  $$
  $i=1$ 要求 $U$ 翻号偶，$j=1$ 要求它关于过中心的坐标站镜为奇，其余各取零。若第二端也是半径 $l$ 的小盒，$V$ 翻号偶，可再乘 $(g_t/g_l)^2$。这个乘积可由两端分别投影至相距约 $t/2$ 的两张中间格面得到，给出外记录后两个内区独立。参考[有号镜像奇通道][mirror]。
* 所用微观尺度幂比较为[擦场 (1)](conformal-screen.md)。[擦场 (2)](conformal-screen.md)只须用于 $J$ 内全偶格点的归一化质量，约 $s^3$ 个点。将该概率窗代入[有号外端厚度 (1)][thick]，其能量条件用 $\sum_{|x|\le Cs}G(x)\le C's^3g_s^2$ 即满足。
* 各阶矩核 $E\prod_i\xi_R(x_i)$ 在有界位置域的 $L^2$ 强收敛。实际上，由 (1) 与臂上界可以按下节说明由全格场的弱收敛与二点归一化取得这一条。

[Ising I 的单次子列构造][I]本身未给出 (1) 的所有图样版和设定的伸缩律。以下结论是上述输入的推论。

## 全偶子格

任一中心差分 $s_{i+e_j}-s_{i-e_j}$ 在距离 $t$ 的外部记录给定下条件均值的绝对值至多 $Cg_t/t$。在 (1) 中取 $s=1,\ i=0,\ j=1$ 即可，因为任意给定外记录均可作非负外权。这里的 $i$ 为翻号指数。相差两格的位移对任一奇偶子格均适用，站镜中心可以在相邻子格中。

对互异点的一份紧集，在各点的固定比例分离盒内取条件。用正边界磁化控制每项，由上段处理被移动项，在每一个固定的坐标奇偶类上得到有界核及单步差分 $O(R^{-1})$。不依赖奇偶类的 $L^2$ 上盖由零场配对上界给出，对每一对用 $C|x_i-x_j|^{-2\gamma}$。配对内变量分离且 $4\gamma<3$。若 $x=x_i$ 和 $y=x_j$ 映到同一格点，左边至多 $g_R^{-2}\lesssim R^{2\gamma}$，亦在上盖之内。

还须核对全偶子格收敛到同一场。可用如下比只比较两份方差更直接的判据。对任意固定整数位移 $b$，$|b|_\infty\le1$，用同一组全偶原点的测试系数，比较子格 $\sigma_i$ 与 $\sigma_{i+b}$ 的磁窗。差的方差为

$$
   \frac{2^6}{R^6 g_R^2}\sum_{i,j\in(2\mathbb Z)^3}
         f(i/R)f(j/R)
       \big(2G(i-j)-G(i-j+b)-G(i-j-b)\big).
$$

测试紧支。去掉相距 $\le \epsilon R$ 的点对花费 $O_f(\epsilon^{3-2\gamma})+o(1)$。对其余点，只须各坐标的零场二点单调性。逐坐标拆开位移并在一个坐标上求绝对差和。固定另两坐标后，余下点分成正负两半轴的至多常数个区间，每个区间向同一方向移动一格只花首端的二点值，至多 $C_\epsilon g_R^2$。子格取和可以先扩大到全部整数。总费用 $O_{f,\epsilon}(1/R)$。各子格的取样位置改为真实格点时，光滑测试误差 $O_f(R^{-1})$ 由二点可积上盖消除。全格磁窗为八份的平均，故场的极限相同。格胞积分替代中心取值同理。配对界给任意固定阶矩的一致可积性。由此弱收敛和矩收敛传到全偶格胞场。结合前段互异点紧性和对角上盖，各阶核强收敛。这里的二点单调性也可换成全格二点在互异点上局部一致收敛的既有结论。

## 有限维高斯积分替代连续似然

固定有界几何，模型信号 $S(x)=a(x)w(x)\xi_R(gx)$，其中 $a$ 为有界强度，$w$ 是磁权，$g$ 是双 Lipschitz 的光滑变换。$S=\sum_i\sigma_i v_i$，各站确定向量 $v_i$ 支撑不交。不同模型允许位置和方向不同。对一个有限的几何表，取所有使用的向量、掩膜限制、测试函数及其所需反射所张的有限维实内积空间，内积取 $L^2$ 的内积。在此空间取标准高斯 $Z$。每次要在互不相交的片上取独立分量时，先将生成向量按有限个片细分。扩大空间不改变原来读数的联合律。公式中对区域的限制即正交投影至相应片。所有坐标变化皆可通过内积等距在高斯有限维分布中实现。

$Z+S$ 对标准高斯 $\Gamma$ 的密度为 $P_S(y)=E\exp(y\cdot S-\|S\|^2/2)$。两模型的密度平方距离恰为

$$
  \|P_S-P_T\|_{L^2(\Gamma)}^2
     =\sum_{m\ge0}\frac{\|E S^{\otimes m}-E T^{\otimes m}\|_2^2}{m!}.
 \tag{2}
$$

两两乘积积分对两个独立样本为 $E e^{\langle S,T'\rangle}$，直接展开指数即证。给定模型空间外部数据后，各份内区条件密度在纯噪声内区也满足 (2)。此时每个期望使用相应模型的外部条件律。

固定大域时，$\sup_R\|P_{tS}\|_2<\infty$ 对任意固定 $t$ 成立。这里是无外部条件的两份相同模型。把物理域分成足够小的等边立方块，按块指标的三个坐标奇偶分成八色。记 $\tau$ 为独立副本，$B_i$ 是第 $i$ 块上两信号的内积，$I_c$ 为第 $c$ 色的块集合。则
$$
 \|P_{tS}\|_2^2=E\exp(t^2\sum_i B_i)
       \le\prod_{c=1}^8\left(E\prod_{i\in I_c}
                          \exp(8t^2 B_i)\right)^{1/8}.
$$
同色块间距不小于块宽，双 Lipschitz 变换后仍有固定相对间距。充分细的网格下，每色内各块所用的两份零场自旋的联合律，按[局部擦场稿末段](conformal-screen.md)的分离片比较，上盖于边际乘积的固定倍。常数可依几何和块数。每个边际的 $E\exp(8t^2B_i)$ 由[局部擦场 (3)](conformal-screen.md)中无外部的二阶矩和配方上盖。这里只需先根据 $8t^2$ 选小块宽，再固定块数；没有按块数要求更高阶的指数矩。与 [Ising II 的有界域论证][density]相比，可省去多尺度条件均值的望远镜。

对固定几何，若两个信号各阶矩核在 $L^2$ 上的差均趋零，则 (2) 和上段 $t>1$ 的界给 $\|P_S-P_T\|_2\to0$。事实上从 $m$ 阶起的尾项至多 $2t^{-2m}(\|P_{tS}\|_2^2+\|P_{tT}\|_2^2)$。任一模型的 $\log P_S$ 在纯噪声下有任意预选阶的统一矩界。将域再分足够小的片，按固定次序把对数密度写成每片给定已读片后的条件对数密度之和。单片正负矩都由[局部擦场 (3)](conformal-screen.md)给出，此时已读片也只含纯噪声。因片数固定，三角不等式足够。两份密度之差趋零及其对数下尾的统一上盖，给出两份对数之差依概率趋零，再由高阶矩得到每个固定阶的 $L^p$ 收敛。对于任一真实或错配的输入，用输入密度的二阶矩转移即可。这一步没有场的条件核在无限维空间里收敛的要求。

## 小盒参数变化

以下给出估计的结构。含网格相关磁权、单片附近的剂量条件、连续球心覆盖与极限次序的详细证明见[单片变形的有限积分证明](conformal-probe.md)。

将坐标按当地观测长度 $r$ 缩放，磁场乘 $r^\Delta$，噪声乘 $r^{3/2}$。对每个固定的 $r$，由 $g_{rR}/g_R\to r^{-\Delta}$，局部站权在此单位下与[擦场稿](conformal-screen.md)统一。需要变换的空间位置和权重之差支于边长 $l$ 的小立方 $B$ 的同心半盒。端点间取一条光滑参数路径 $g_t,w_t$，在附近双 Lipschitz 常数及权重一致有界，改动的 $C^1$ 坐标速度和权重速度上盖为 $H$。掩膜固定，无需连续。只有两个端点需要高斯坐标。对任意预选定的 $0<\delta<1/2$，取固定的 $l$ 充分小，下文证明在任意允许的输入律下

$$
 \limsup_{R\to\infty}\|\log P_1-\log P_0\|_2
                         \le C_{\delta,l}H^{1-\delta}.
 \tag{3}
$$

先给模型 $B$ 外部读数。路径不动该部分，故条件自旋的共同外场不变，两个全域对数密度差等于 $B$ 内的条件对数密度差。设 $b$ 是实际输入外部，给 $B$ 内独立标准高斯 $y$ 作参考，写联合参考为 $\rho$。两份条件密度 $P_i^{\rm in}$ 及输入的条件密度 $G_{\rm in}$ 对 $\rho$ 有任意预定阶的正负矩，由[擦场 (3)](conformal-screen.md)。该证明只用略大盒内有统一剂量上盖和远场改变的均值上界，故适用于这些数据。下文先证

$$
       \limsup_R\|P_1^{\rm in}-P_0^{\rm in}\|_{L^2(\rho)}\le C_l H.
 \tag{4}
$$

设 $M_{m,R}$ 为给 $b$ 后未变形的物理磁矩核，$v_t=\dot g_t\circ g_t^{-1}$。用[局部碰撞估计 (1)、(2)、(7)、(8)][collision]，在直径 $O(l)$ 的像域内有统一上界

$$
 \begin{aligned}
 \|M_{m,R}\|_{L^2(b,x)}
       &\le C^m\sqrt{m!}\,l^{(3/2-\gamma)m},\\
 \left\|\sum_i v_t(x_i)\cdot\nabla_i^{\rm cen} M_{m,R}
                       \right\|_{L^2(b,x;\,\mathrm{sep}>\epsilon)}
       &\le H C^m\sqrt{m!}\,l^{(3/2-\gamma)m-1}.
 \end{aligned}
 \tag{5}
$$

第二行对每个固定 $m,\epsilon>0$ 要求 $R$ 充分大，常数与 $\epsilon$ 无关。所有邻域内有剂量的外场可以在 $B$ 边沿一直保留，移动点距它们有 $\gtrsim l$ 余量。$\nabla^{\rm cen}$ 取全偶格胞中心步长 $h_R=2/(rR)$ 的中心差商，两个端点差四个原格；只动一步时端点差两个原格。两种均可用站镜。碰撞估计的主要点是孤立近对扣去零场二点的导数后可以用 (1) 的翻号偶增益。两份扣除的导数恰相反，乘上速度差后失去的逆距离得到补偿。删除这对标签时若最近的第三点失去近邻，就对整簇三点用 (1) 的翻号奇版本，恢复它应有的权重。平方积分按带一条出边的有向图逐点消去。也可改用[重叠指数矩证明](conformal-collision.md)，只需按二、三、四点分组，余下标签直接用双副本积分。两法都依赖任意外部记录的 (1)。

为从 (5) 得到两端点位置核之差，可完全在有限格做。先固定 $m$，去掉 $B^m$ 中距边界或任意两点间距小于 $\epsilon$ 的构形。其像域离外场至少 $c\epsilon$。沿各坐标单步移动，条件于不交小盒外，(1) 给单步差商在此内紧集上一致有界，常数可依 $m,\epsilon$。将 $M_{m,R}$ 以光滑核卷积到宽 $\tau\ll\epsilon$，单步上界给每个位置处卷积误差至多 $C_{m,\epsilon}(\tau+h_R)$。对卷积核求导可先换成步长 $h_R$ 的中心差商，导数作用于光滑窗，此替换给 $o_R(1)$，常数可依 $\tau,\epsilon,m$。差商再移回格胞场矩核。卷积前后速度相差 $O(H\tau)$，逐项差商在内紧集上有界。故 (5) 经换元和 Minkowski 给沿路径积分的两端位置差上盖为 $H C^m\sqrt{m!}\,l^{(3/2-\gamma)m-1}$，另有趋零误差。先令 $R\to\infty$ 再令 $\tau\downarrow0$。最后撤去 $\epsilon$，可用[碰撞稿 (7)][collision]中最近距离图展开的可积上盖，对两端点分别用绝对连续性。坐标 Jacobian 与权重乘积的换算至多增加 $C^m$；权重本身改变的项由 (5) 首行和望远镜直接控制。

于是对于条件信号矩核 $T_{m,R}^{(0)},T_{m,R}^{(1)}$，每个固定 $m$ 有
$$
 \limsup_R\|T_{m,R}^{(1)}-T_{m,R}^{(0)}\|_{L^2(b,x)}
        \le H C^m\sqrt{m!}\,l^{(3/2-\gamma)m-1}.
$$
(5) 首行对两端的平凡上盖同时控制 (2) 的几何尾，因为 $l$ 足够小。这证得 (4)。最后用

$$
 |\log u-\log v|\le |u-v|^{1-\delta}(u+v)^\delta (u^{-1}+v^{-1}).
$$

也可用 $|\log u-\log v|\le (1-\delta)^{-1}|u-v|^{1-\delta}(u^{-1}+v^{-1})^{1-\delta}$，仅需两份模型的逆矩。将平方乘 $G_{\rm in}$ 在 $\rho$ 下积分。Hölder 用第一项的 $1/(1-\delta)$ 次幂，另两项和密度所需的有限阶高矩由预先选小 $l$ 保证。由 (4) 立即得 (3)。无需对局部变形建立无损一阶的对数密度范数。

## 参数与分层

写 $e$ 为一根坐标轴单位向量，$h>0$，$g_b(x)=(x-|x|^2b)/(1-2b\cdot x+|b|^2|x|^2)$，$\Omega_b(x)=(1-2b\cdot x+|b|^2|x|^2)^{-1}$。对 $b=\pm he$，模型信号取 $a(x)\Omega_b(x)^\Delta\xi_R(g_bx)$。按[原稿分层][ward]，核心 $B_1$ 的格长为 $r=1/N$，半径 $d=1,2,\ldots,L/2$ 的二幂层格长 $r=d/N$，$a=r^{\Delta-3/2}$。要求 $NLh$ 足够小。在各层用 (3) 进行一次空间分割，每片宽度 $l r$，分割函数支在同心半盒内。每层至多 $C_l N^3$ 片，每片在自身单位中位移和一阶代价至多 $C_l Nd h$。取依次作每块的变形，每次坐标及权重沿直线插值。有限重叠和 $NLh\ll1$ 保证所有中间图双 Lipschitz。最外边可补独立纯噪声。故对数密度差在允许的所有掩膜下满足

$$
 \limsup_R\|\ell_D(b)-\ell_D(0)\|_2
                   \le C_{\delta} N^4 L h^{1-\delta}.
 \tag{6}
$$

在局部观测单位下，若 $D\subset B_M$ 且剂量有统一上界，同法有
$$
 \limsup_R\|\ell_D(b)-\ell_D(b')\|_2
                 \le C_\delta M^5 |b-b'|^{1-\delta}
 \tag{7}
$$
在 $M^2|b-b'|$ 足够小时成立。这里允许外扩纯噪声，局部位移代价 $O(M^2 |b-b'|)$。每个固定参数组只需有限多对模型及分片。

## 逐格替换与镜像

取紧支在 $B_{1/8}$ 的实光滑窗 $f$，$F(Y)=\cos Y(f/a)$，$\mathcal L=\ell_D(he)-\ell_D(-he)$。用[中心差式 (8b)][sum]和 (6) 将两个变形模型下 $F$ 的期望差商换成 $\operatorname{Cov}(\mathcal L(Y),F)/(2h)$，代价上极限至多 $C N^8L^2 h^{1-2\delta}$。这里 $Y$ 在未变形模型下取值。$F$ 的高斯因子为 $e^{-N^{2\Delta-3}\|f\|_2^2/2}$，它与 $h$ 无关且趋于一。

最外层保留宽 $2Mr$ 的边带，内部从纯噪声开始按均匀随机排列逐格改为 $Y$。起始读数与中心测试的两份噪声独立，由 (1) 及 (6) 得其协方差除以 $h$ 至多 $C N^4 L^{1-q}h^{-\delta}$。对每个内部格的对数增量先用[局部擦场](conformal-screen.md)的屏蔽，把域改成 $D_z=B_{Mr}(z)$，总误差除以 $h$ 至多 $C_j N^3(1+\log L)M^{-j}/h$。在每个固定 $N,L,M,h$ 下先按全偶子格计算，有限图可先热力学耗尽。

在中心 $z$ 换到 $u=(x-z)/r$。令 $O_z=\Omega_b(z)^{-1}Dg_b(z)$，$c=r(b-|b|^2z)/(1-2b\cdot z+|b|^2|z|^2)$，有

$$
 g_b(z+ru)=g_b(z)+r\Omega_b(z) O_zg_c(u),\qquad
 \Omega_b(z+ru)=\Omega_b(z)\Omega_c(u).
$$

故可将模型格胞场换成 $r^\Delta \xi_R(z+r\,\cdot)$ 再在其上作 $g_c$ 变换。对每个固定几何和有限阶，两边在新空间上的信号矩核在 $L^2$ 中之差趋零，因 $(\Omega_b(z)r)^\Delta X(g_b(z)+r\Omega_b(z)O_z\,\cdot)$ 与 $r^\Delta X(z+r\,\cdot)$ 同律。于是按 (2) 后的对数比较，这个更换的代价在微观极限中为零。无需断言原格本身保持任意旋转或实伸缩。再将 $c$ 改成 $\pm rhe$，因 $|c-rb|\lesssim r L h^2$，(7) 给单格误差 $C M^5(rLh^2)^{1-\delta}$。

按随机排列平均修正后的格增量，记为 $U_z$。它只读 $D_z$ 内的输入，自旋与噪声同时翻号为偶，且 (7) 给 $\limsup_R\|U_z\|_2\le C M^5(rh)^{1-\delta}$。离层界和外边界超过 $5Mr$ 的格，$U_z$ 关于过 $z$、法向为 $e$ 的镜面奇。事实上 $4N$ 整除 $R$ 时该面保持全偶子格，输入模型的格胞跨边界只差零测集。反射把两个局部参数互换，局部排列律不变，剂量不变。外层特例计入界格。计时先对 $R$ 取极限，再增大 $N$。

对核心内 $U_z$，用 $f$ 从外向内加二幂环的余弦增量。半径 $u\gtrsim Mr$ 的增量 $L^2$ 范数在微观极限中至多 $C_f u^{3-\Delta}$，由二点核及噪声方差。最内一段 Cauchy，其余按 (1) 取 $q+j_z$ 幂，$j_z=1$ 对镜像奇格，$j_z=0$ 对界格。得到单格上界

$$
 h^{-1}|\operatorname{Cov}(U_z,F)|
 \lesssim_f M^5 r^{1-\delta}h^{-\delta}(1+\log N)
                      (Mr)^{\min(q+j_z,3-\Delta)}.
$$

在外层，(1) 的双盒版本给 $C_f M^5(d/N)^{1-\delta}h^{-\delta}(M/N)^{q+j_z}d^{-q}$。每层全格和界格分别至多 $C N^3,C MN^2$。$d^{1-\delta-q}$ 二幂可和。

## 末端误差

令 $\eta=\min(q-1,1-\Delta)>0$。合并以上各项，微观极限后

$$
 \begin{split}
 \frac{|E\cos X^{he}(f)-E\cos X^{-he}(f)|}{2h}
 &\le C_{f,\delta,j}\big[
     (N^8L^2+M^5N^2L^2)N^\delta h^{1-2\delta}\\
 &\qquad +N^4 L^{1-q}h^{-\delta}
       +N^3(1+\log L) M^{-j}/h\\
 &\qquad +(1+\log N) M^9 N^{-\eta+\delta}h^{-\delta}\big].
 \end{split}
 \tag{8}
$$

取 $0<\lambda<\eta/9$，$M=\lceil N^\lambda\rceil$，$L=N^A$，$h=N^{-B}$，$A,B$ 为整数，
$$
 A>4/(q-1),\qquad B>2A+\max(8,2+5\lambda).
$$
这保证 $NLh$ 和 $M^2 r h$ 都趋零，分片只需一步。再取 $\delta>0$ 足够小使前三个不含 $j$ 的幂指数仍严格负，最后取 $j>(B+3)/\lambda$。右边趋于零。由光滑测试的拉回微分，得到所有实紧支测试上一阶特征函数响应为零。按[原稿 (8i)][generator]在测试窗参数上逐个微分并分部积分，即得分离点 Ward 恒等式。该页用到的 $q$ 严格范围服务于这条证明，题面本身不额外假设这个范围。

[density]: https://github.com/ACACIA0047/research-release/blob/319d07f4cd73fa5fe98e93de455ab9a40d39f0d9/manuscript/three-dimensional-ising/conformal-invariance/v3/en/paper.tex#L275-L305
[II]: https://github.com/ACACIA0047/research-release/blob/319d07f4cd73fa5fe98e93de455ab9a40d39f0d9/manuscript/three-dimensional-ising/conformal-invariance/v3/en/paper.tex#L60-L83
[sum]: https://github.com/ACACIA0047/research-release/blob/319d07f4cd73fa5fe98e93de455ab9a40d39f0d9/manuscript/three-dimensional-ising/conformal-invariance/v3/en/paper.tex#L451-L545
[generator]: https://github.com/ACACIA0047/research-release/blob/319d07f4cd73fa5fe98e93de455ab9a40d39f0d9/manuscript/three-dimensional-ising/conformal-invariance/v3/en/paper.tex#L548-L571
[mirror]: ../../20261211-conformal-locality/fold/vector.md
[thick]: ../../20261211-tangent-uniqueness/fk/sector.md
[collision]: ../../20261211-conformal-locality/field/collision.md
[ward]: ../../20261211-conformal-locality/ward/sum.md
[I]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/ca9f20d883a13baf10530db212aa8a950ecc6635/research/nonzero-qft/output/NonzeroQFT/Challenge.lean
