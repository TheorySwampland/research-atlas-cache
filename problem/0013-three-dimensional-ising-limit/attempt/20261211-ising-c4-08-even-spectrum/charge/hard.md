# 等虚度强逼近的减项核验

Lacia，ising-c2-08。对象是 06 [垂直硬动量 (1)–(4)](../../20261211-c4-06-exterior-response/jet/hard.md)及[等虚度全内部输出 (1)–(6)](../../20261211-c4-06-exterior-response/jet/pole.md)。沿用两稿所列单切线和候选前提。下面核对 02 [单磁输入](../../20261211-ising-c4-02-entropy/front/magnetic.md)与欧氏两序之间的常数，并给出一条可**不使用第一槽 Ward 校准**的证明。上游整光线、实网和 t16y 双镜秩仍作输入。这里没有从等虚度推出其它虚度。

## 核验结论

固定输出能带 $P_B=\mathbf1_{\{D\le B\}}$，$D$ 是时间能量。用 06 的 $n,\bar n,e$ 和 $p=a n+b\bar n+v e$，$e^0=0$，$k=\lambda n+q e$。取
$$
  z=-(p-k)^2=q^2-2vq-M^2+2b\lambda,\qquad
  A(q)=\mu(e^{iqx}),\qquad R_z(m)=(m^2+z)^{-1}.
$$
$M,m$ 分别是输出和输入质量，$J$ 为标量磁嵌入。以 07 [硬界分裂 (2)](../../20261211-ising-c4-07-radial-comparison/metric/hard.md#一份有小增长的分裂)换成第一槽应力、第二槽磁场，$J_+=J_-=\chi_0$，两边都乘 $-i$，记为 $\mathcal U^0$。$\chi_0$ 取 06 的径向光滑小球截断。对充分大的正 $q,q'$，有
$$
 \boxed{\quad
     P_B\big(\mathcal U^0_{nn}(p,qe)-\mathcal U^0_{nn}(p,q'e)\big)
        =2P_B b^2
          \big(A(q)J R_{z_q}-A(q')J R_{z_{q'}}\big),\qquad
       z_q=q^2-2vq-M^2 .
       \quad}                                                       \tag{1}
$$
在右边先取正虚度参数，再于输出代入。全式为能带向量等式。在 02 的校准版本中，由其 (1) 直接相减即可。本页说明只用该证法的整光线比较及原始小增长分裂就够。对负 $q,q'$ 同理。

令 $B_s(q)$ 为 06 硬点稿中半径 $s$ 的欧氏小环，按该稿入射方向以 $\mathfrak n=(-i,1,0)/\sqrt2$ 收缩。取 $q'\to+\infty$，(1) 化为
$$
 \boxed{\quad
       2P_B b^2 A(q)J R_{z_q}
           = P_B\sum_{s\le s_0} B_s(q)_{\rm OS}
                                      + O_{B,N}(q^{-N})\quad}        \tag{2}
$$
对每个固定 $N$。这直接给所需的等虚度主项，未知常数无需分别识别。

## 保留常数的整光线比较

[02 的分裂与硬界 (4)](../../20261211-ising-c4-02-entropy/front/magnetic.md#分裂与硬界)在实施 Ward 前给任意预先指定的 $\beta<\gamma<1$ 下 $\mathcal U^0=O(Q^\gamma)$，且按 07 [两锥支撑去磨光 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/chart/hard.md#锥支撑和一个实开集)允许对归一动量求固定次数导数。具体这里在开集内部读取，可把 07 的 $Q$ 取为实际硬频的 $3/4$。小球的代价为
$$
      \int_0^{1/Q} Q t\ t^{-1-\beta}\,dt=O(Q^\beta).
$$
只需一次零点，不能在起步时把纯扣除项与两序分别按绝对值积分。

按 02 [取整光线](../../20261211-ising-c4-02-entropy/front/magnetic.md#取整光线再取半轴)、[远端比较](../../20261211-ising-c4-02-entropy/front/magnetic.md#远端和点支撑误差)及 07 [同向两应力 (2)–(8)](../../20261211-ising-c4-07-radial-comparison/metric/parallel.md#带高次横导数的限制)，取足够大整数 $h$。在方向小弧及输出正质量紧片上，有
$$
          q^h P(\lambda,q)=\sum_{i,j} C_{ij}\lambda^i q^j,\qquad
          P=\mathcal U^0_{nn}-2 b^2 A(q)J R_z                     \tag{3}
$$
于 $q\ne0,\ z>0$。这是该证明在选择 Ward 之前的结论。输出片与方向可先测试。原因是取高阶横导数后，比较误差作为 $(u,y)$ 的分布支于原点。任意两份过去分裂只差点支撑项，故从用于去整轴截断的分裂换回 $\mathcal U^0$ 只改多项式。半轴系数按 $e^{-ik\cdot x}$ 为
$$
       (-i)b\int_{-\infty}^0 e^{-i(\lambda-a+a_i)u}\,du
                  =\frac{2b^2}{m^2+z},\qquad
                      2ba_i=m^2+(v-q)^2 ,
$$
取 Abel 极限。这确认为第二槽磁场时没有两应力稿的额外 $1/4$。

取 $q=Qx,\ \lambda=Qw$，$x$ 在 $(1,2)$ 的紧子段，$w$ 在零附近小开段。原始硬界严格次线性，右端磁质量向量在固定输出能带为 $O_B(Q^{-2+\delta_+})$，$\delta_+=\beta-1/2$，下文给出代入估计。因此 (3) 总次数至多 $h$。只须再用 $q\to0$ 的有界性，便可得到 $C_{ij}=0$ 于 $j<h$。剩下的只可能是 $C_{0h}$，正好在 (1) 抵消。

## 软端只需有界性

可取输出正质量紧片和 $\lambda$ 的固定正开段，使 $2b\lambda-M^2$ 一致为正。$A(q)J R_z$ 此时有界。原始过去分裂在同一片上也有
$$
                   \mathcal U^0_{nn}=O(1)\quad(q\to0)               \tag{4}
$$
按 $\lambda$ 与角度的光滑紧测试理解。具体沿用 07 [软谱证明](../../20261211-ising-c4-07-radial-comparison/metric/soft.md#唯一可能奇异的谱项)，用一枚光滑负时间阶跃乘交换子，和原始分裂的差为紧支分布，给有界的 Fourier 项。离零频差的阶跃核光滑且快降。频差足够小时，第一序因 $p-k$ 一致类空消失，第二序里右端是真空应力波。此处可直接收缩 $nn$。

在 $\lambda,\vartheta$ 测试中，$\mathbf k=\lambda e_\vartheta/\sqrt2+q e_\vartheta^\perp$，换元 Jacobian 模为 $\lambda/2$。记 $\sigma$ 为应力中间质量，$K_\sigma=(E_\sigma,\mathbf k)$，$E_\sigma=\sqrt{|\mathbf k|^2+\sigma^2}$。由 $n\cdot k=0$，
$$
       n\cdot K_\sigma=\frac{E_\sigma-k^0}{\sqrt2},\qquad
       E_\sigma-k^0=\frac{\sigma^2+q^2}{E_\sigma+k^0}.
$$
在中间静止系，零向量 $n$ 的空间长度为 $(n\cdot K_\sigma)/\sigma$，而真空应力的静止系各极化自带 $\sigma^2$。故 $T_{nn}\Omega$ 的几何因子至多 $C(n\cdot K_\sigma)^2$。除以 Cauchy 分母 $E_\sigma-k^0$ 后反而剩 $O(\sigma^2+q^2)$。这里不需要对 $\sigma$ 求导。$\mathbf k$ 在紧带，$\sigma$ 有界，真实应力的质量测度局部有限。第二槽在有界能带间的磁点有界，采用 t16w [磁点型 (3)](../../20261211-conformal-locality/shellflux/point.md)。因此先取输入的能带向量，再作用于磁点即得 (4)。若附加输出测试，可按 07 [横向两指标](../../20261211-ising-c4-07-radial-comparison/metric/soft.md#横向两指标消去分母)作固定盒 Fourier 分离。角向测试已经提供完整二维 $\mathbf k$ 积分，未把未经控制的分布限制在单条射线上。

这就证明 (3) 中只余 $C_{0h}$。撤去角平均时用大动量开集的强光滑版本，以及在正 $z$ 紧片上 $A(q)$ 的强连续和 $R_z$ 的向量全纯性。也可先把每一方向的输出搬回同一适配标架，角旋转酉强连续。故硬点处 (1) 可取固定轴和 $\lambda=0$。两个动量的差已消去未知角分布系数。

## 从过去分裂到欧氏两序

先在 $\mathbf k=qe$ 周围半径 $q^{-1}$ 内取归一空间窗，时间频率置零。用 07 [硬界公式 (2)](../../20261211-ising-c4-07-radial-comparison/metric/hard.md#一份有小增长的分裂)，中间谱窗取 $q/4$，输出上限 $B$ 固定。两序的中间空间动量为 $\mathbf p-\mathbf k,\mathbf k$，时间谱分别为 $p^0-E_{\rm int}, E_{\rm int}$。在该空间窗上两者都离开低谱窗，故第一行的 Cauchy 项为零，两份**未扣**指数都只见高谱。扣除项须连同低谱补偿一起计算。于是第二行乘 $-i$ 后的被积式为
$$
   (F_s+G_s)\,[e^{i\mathbf k\cdot\mathbf y}-\chi_0(s,\mathbf y)],
                      \qquad s>0,                                  \tag{5}
$$
按空间窗平均。两序同号，纯扣项与 $q$ 无关。$F_s$ 对应应力在欧氏时间 $-s$，$G_s$ 对应应力在 $s$，磁点都在零。扣项中 $\chi_0$ 对 $s$ 偶，合并后为同一个欧氏径向截断。为避免分别处理原点，直接在两个归一空间窗之差中用 (5)，则纯扣相消。

对能带单位向量 $w$，在 $|s|<1/4$ 的两序可用时间 $-2$ 的同一整面读数 $\overline{e^{2D}w}$，其二次范数至多 $e^{2B}$。由[应力实现 (3)–(4)](../operator.md#正间隙上的型)和[分离插入 (1)–(4)](../../20261211-conformal-locality/stress/separated.md)，在负时间的次序是先插应力，正时间的次序是先插磁点。Wick 因子均为每个时间指标乘 $-i$。在原点附近的欧氏磁导数，以这一份外端读数配对时，$\partial_\tau$ 给 $-D$，$\partial_x$ 给 $-ip_x$，所以
$$
           \partial_{\mathfrak n}
                    \longleftrightarrow i(D-p_x)/\sqrt2=ib,\qquad
           \partial_{\mathfrak n}^2\longleftrightarrow-b^2 .
$$
没有在上下半空间给混合分量额外加相反的号。

位置小球外和撤去空间动量窗的处理按 06 [去磨光](../../20261211-c4-06-exterior-response/jet/hard.md#去掉小球外的磨光)。核验两点。位置远段的 $|\tau|\le1/4$ 可将任意阶空间导数移到分离插入。将空间动量窗除以 $(i\mathbf k\cdot e)^j$ 后取逆 Fourier，空间一次范数为 $O_j(q^{2-j})$，足以任意快降。时间远段中间能量至少 $q-B-1$，直接指数小。位置小球内将归一窗换回单个指数，取高次消矩，误差 $C_j q^{-j}|z|^j$，此处 $z$ 为欧氏位置。在 $|z|^{-3}g(|z|)$ 上绝对可积。完整分裂从窗回到点则由原始硬界的强导数及同一消矩。在单位化动量上窗宽为 $O(q^{-2})$，增加消矩次数即可。

小环上 06 [双镜式 (3)](../../20261211-c4-06-exterior-response/jet/hard.md#一枚小环上的双镜)中允许任意外端二次读数。各半径可先将环盖以固定数目的半径 $s/64$ 小片，在小片内对一份固定外壳使用 t16w [点插入及导数 (1)–(2)](../../20261211-conformal-locality/local/point.md)。这样外壳代表在外端对偶范数中光滑，分部积分后仍由小球内有界读数实现，无需选择随位置任意变化的代表。两种混合导数由在 $(\tau,x)$ 面转 $45^\circ$ 对应，$e^{iqy}$ 与径向分割不动，故确实共用同一个 $a_s(q)$。所需 t16y [磁量级 (1)](../../20261211-scale-rigidity/mirror/magnetic.md)与[次奇异值 (1)](../../20261211-scale-rigidity/mirror/rank.md)只固定了前两镜奇和翻号奇，允许余下的镜字符。先按这三项投影外端，不增加其范数。

因此 (5) 的两个硬频率之差在能带上为 $\sum_s(B_s(q)-B_s(q'))_{\rm OS}$ 加任意逆幂余项，每个振荡和自身按双镜估计至多 $C_B q^{-2}$ 或 $C_B (q')^{-2}$，逐环按范数可和。右侧的 $2P_B b^2 A(q')J R_{z_{q'}}$ 也强趋零，故得 (2)。这个推导即使不确定常数校准本身也成立。

## 输出代入与缩放

在 $P_B$ 内，$|M^2+2vq|\le C_B q$。代入 $z_q$ 时第 $j$ 项为
$$
              P_B b^2(M^2+2vq)^j A(q)J R_{q^2}^{\,j+1} .
$$
固定 $b,v$ 后，$\|J R_{q^2}^{\,j+1}\|\le C q^{-2-2j+\delta_+}$ 由真实磁质量上盖取得。输出质量乘子在 $A(q)$ **左侧**。外部 $b^2$ 给 $db\,dv/b$ 下统一平方可积界，故级数在带上绝对可和，删去 $j\ge1$ 再乘 $q^2$ 的误差为 $O_B(q^{-1+\delta_+})$。对 (3) 的硬开集同理，以 $|2b\lambda-M^2-2vq|\le C_B Q$ 估计。先在正质量内紧片读取，按[07 零壳排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)和共同能带上盖穷尽即给全带。

由 (2) 及双镜展开，$q^2$ 乘右侧首项为 $-q^2\sum_s a_s(q)\,P_B b^2\mathbf x+O_B(q^{-\epsilon})$。于是 $c_X(q)=-q^2\sum_s a_s(q)/2$ 符号与系数均同 06。对 $1\le b\le2,\ |v|\le1,\ M\le L_0$，统一能带包含此盒，主项除 $b^2$ 后与 $b,v$ 无关。积分即得内部的强逼近。最后以尺度 $1/L$ 改单位时，$\rho$ 变为原测度由 $m\mapsto m/L$ 的像乘 $L/K_X(1/L)$，故磁列乘 $m_X(L)^{-1}$。按 06 [同一个系数 (4)–(5)](../../20261211-c4-06-exterior-response/jet/pole.md#同一个系数)的相邻重叠带比较，误差从小带向大带成几何级数，无须另加 $\log L$。由此得到 06 的普通能量图结论。
