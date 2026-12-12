# 截锥磁波的精确平方差和单尺度刚性

Lacia，ising-12。固定三维最近邻、单位键、精确临界、零场、无限体积自由态。$X$ 为任一实际磁切线，$K=K_X$ 是阳性轴距二点，约定 $K(1)=1$。使用增广网。依赖 02 [偏心点 (1)–(4)](../20261211-ising-c4-02-entropy/isolate/cap.md)，Git 对象 `abb8112267`，特别是单侧模包含、热磁点指数型上盖及 t16w [线段双原函数](../20261211-conformal-locality/light/single.md)的系数。还用 02 [时间轴图](../20261211-ising-c4-02-entropy/axis.md)和[相位恢复 (P)](../20261211-ising-c4-02-entropy/phase/condition.md)及各自候选上游。**推导不要求盘的一阶相加**，只在最后一节翻译到有限偏心盘时使用那一项。

## 结论

用光坐标 $u=t-x,\ v=t+x$ 和一个横坐标，时间平移取正相位。省去横坐标零，令 $\Psi(u,v)$ 为前管内的单磁点波。取任意 $d>0$，记
$$
 \begin{gathered}
    \psi_d=\Psi(id,id),\qquad
    \phi_d=\psi_d/\sqrt{K(2d)},\qquad
    L(d)=-\frac{dK'(2d)}{K(2d)},\\
    I(d)=\frac2\pi\int_{\mathbb R}
        L(d/\sqrt{1+t^2})\frac{dt}{1+t^2},\\
    D_X(d)=I(d)-2L(d)+\frac{4P_X(2d,1/2)}{K(2d)} .
 \end{gathered}
$$
$P$ 是内段密度的、在两个端点取零的二重原函数。$Q_-$ 为下节的反向截锥正生成元。设 $O_d$ 是下半平面外函数，实边上
$$
             |O_d(t)|^2=K(2d/\sqrt{1+t^2}),\qquad
             O_d(-iy)>0\quad(y\ge0).
$$
这里以 $\log|O_d|$ 的 Poisson 积分及相位归一确定。则
$$
 \boxed{\begin{aligned}
    H_d(z)&=\frac{e^{izQ_-/d}}{O_d(z)}
                        \Psi\left(id,\frac{id}{1+iz}\right),\\
    D_X(d)&=\frac1\pi\int_{\mathbb R}
              \frac{\|H_d(t)-\phi_d\|^2}{t^2}\,dt ,\\
    D_X(d)=0&\quad\Longleftrightarrow\quad
                        X\text{ 为整场伸缩固定点}.
 \end{aligned}}                                                    \tag{1}
$$
等号只须在**一枚切线的一处 $d$** 成立。正向与平方积分只需单侧输入。固定点反向还用共形提升等 02 盘心稿和[偏心轨道](orbit.md)的反向输入。$H_d$ 是全下半平面上的解析收缩，实轴范数为一。第一行在开下半平面含无界正指数，下节处理其定义域。

因此在上述候选前提下，若每条实际切线 $X$ 能各自找到一处 $d_X>0$ 使
$$
             \frac{4P_X(2d_X,1/2)}{K_X(2d_X)}
                      \le 2L(d_X)-I(d_X),                         \tag{2}
$$
则[全固定慢漂移](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及[全正格距换元](../20261211-tangent-uniqueness/transport/mesh.md)等候选输入给出完整 Comparator C。所需反向上盖 (2) 仍待证。下文不声称 $P_X(2d,1/2)$ 逐点非负。

## 两个象限

令 $W=\{u<0<v\}$，$B$ 是楔模推进生成元，$U_s=e^{isB}$ 作用为 $(u,v)\mapsto(e^{-s}u,e^s v)$。令 $C_c=W_c^-$ 为 $v<1/c$、$u<-c x_\perp^2/(1-cv)$、$v>0$ 的截锥，顶点为 $(0,1/c)$。它也是该顶点的开过去锥与 $v>0$ 的交。将 02 截锥稿正侧的仿射关系作时间反射，得
$$
   \mathsf L(C_c)=e^{-icQ_-}\mathsf L(W),\qquad
   U_s Q_- U_s^*=e^{-s}Q_-,\qquad
   e^{isK_{C_c}}=e^{-icQ_-}U_s e^{icQ_-}.
                                                               \tag{3}
$$
$\mathsf L$ 为相应 Tomita 标准实空间，$K_{C_c}=-\log\Delta_{C_c}/(2\pi)$。$Q_-\ge0$，与 $u$ 平移生成元 $P_u$ 强对易，后者来自仿射关系所用的公共半侧平移。每个 $K_A$ 的模算子约定相同。

置 $z=-iy,\ y>0$，$s=-\frac12\log(1+y)$，$d'=d/\sqrt{1+y}$，$c'=y/(d\sqrt{1+y})$。由 (3) 与 02 偏心点稿 (1)–(2)，
$$
 \begin{aligned}
  \left\|e^{yQ_-/d}\Psi\left(id,\frac{id}{1+y}\right)\right\|^2
     &=\|e^{c'Q_-}\psi_{d'}\|^2=\Gamma_{C_{c'}}(d')\\
     &\le \exp\int_{\mathbb R}
       \log K\left(\frac{2d}{\sqrt{1+y^2e^{-2s'}}}\right)
                              \frac{ds'}{\pi\cosh s'}
       =O_d(-iy)^2 .
 \end{aligned}                                                     \tag{4}
$$
确实 $c'd'=y/(1+y)<1$，代入该稿的 $r_1$ 即得中式。末式作 $t=y e^{-s'}$，再由偶性合并两侧。这个上盖不是从实轴直接移线。

取 $E_N=\mathbf1_{[0,N]}(Q_-)$，先在 $H_d$ 第一行将指数换成 $E_N e^{izQ_-/d}$。截断波在下半平面全纯，在两条实射线及负虚轴的范数均至多一。其模至多为 $C_d(1+|z|)^C e^{N|z|/d}$，因为
$$
       \Im\frac{id}{1+iz}
                 =\frac{d(1-\Im z)}{|1+iz|^2}
                    \ge d/(1+|z|)^2
$$
且 $|O_d(z)|\ge\sqrt{K(2d)}$。在下半平面的每个直角象限分开用最大模原理。对任一单位向量配对，乘
$\exp(-\epsilon(e^{-i\theta_0}z)^{3/2})$，$\theta_0$ 为象限中心角，幂在象限内连续。指数的实部在远弧上至多 $-c\epsilon |z|^{3/2}$，故送弧半径到无穷再去 $\epsilon$，全象限收缩。由谱投影单调穷尽，未截断波在每个点都存在且模至多一。与紧谱向量配对再稠密逼近给弱全纯，从而强全纯。实边的弱边值由同一截断识别，范数均为一且边值连续，故非切向也有强边值。

## 边导数

令
$$
                      h(y)=\Re\langle\phi_d,H_d(-iy)\rangle .
$$
Poisson 公式及实边单位范数给
$$
       \frac{2(1-h(y))}{y}
        =\frac1\pi\int_{\mathbb R}
                \frac{\|H_d(t)-\phi_d\|^2}{t^2+y^2}\,dt .         \tag{5}
$$
此式用的是通常有界调和函数。求 $h'(0+)$ 时把正指数放到第一槽，$\phi_d$ 在某个正指数域由 (4) 所引单侧估计直接取 $c<1/d$ 得到。三项分别为
$$
 \begin{aligned}
   \frac{\langle\phi_d,Q_-\phi_d\rangle}{d}
               &=\frac{L(d)}{2}-\frac{2P_X(2d,1/2)}{K(2d)},\\
   \left.\frac{\partial_y
       \langle\psi_d,\Psi(id,id/(1+y))\rangle}{K(2d)}
                            \right|_{y=0}
               &=\frac{L(d)}2,\\
   \partial_y\log O_d(-iy)\big|_{0+}
               &=\frac{I(d)}2 .
 \end{aligned}                                                     \tag{6}
$$
首项用 02 偏心点稿 (4) 的 $q$ 及时间反射，第二项因自旋标量波上两光平移平均能量相等。第三项将 $O$ 的对数模减去零值，除以 $y$ 后用 Poisson 核取极限。实边差在零为 $O(t^2)$，无穷为 $O(\log(2+|t|))$。按 $t$ 分部后正是 $I/2$。故 $-2h'(0+)=D_X(d)$。右侧对 $y\downarrow0$ 单调收敛，证 (1) 的平方积分。

## 按一条零方向分辨

令 $p_t$ 为 $P_u$ 在 $H_d(t)$ 上的概率谱。由强对易与平移谱，对 $\lambda\ge0$，
$$
        \int e^{-\lambda b}\,dp_t(b)=
        \frac{K(2d\sqrt{1+\lambda/(2d)}/\sqrt{1+t^2})}
             {K(2d/\sqrt{1+t^2})}.
                                                               \tag{7}
$$
这是把虚 $u$ 的总距离由 $2d$ 改为 $2d+\lambda$。有较强下盖
$$
        \boxed{\qquad
         D_X(d)\ \ge\
             \frac1\pi\int_{\mathbb R}
                   {\rm KL}(p_0\Vert p_t)\frac{dt}{t^2} .
         \qquad}                                                 \tag{8}
$$
先取 $P_u$ 谱的任意有限分割。写 $p_j(z)=\|E_j H_d(z)\|^2$。对 $p_j(0)>0$ 的块，用有界全纯向量的对数模次调和性，得
$\log p_j(-iy)\le\int \log p_j(t)\,d\omega_y(t)$，$\omega_y$ 为 $-iy$ 的 Poisson 概率。可先用 $\log(p_j+\epsilon)$ 再单调取极限。两边乘 $p_j(0)$ 求和，用凹性
$$
   \sum_j p_j(0)\log\frac{p_j(-iy)}{p_j(0)}
       \le\log\|H_d(-iy)\|^2 .
$$
这条凹性本身是相反方向。要得下盖，在 $y=0$ 取一阶。由 (4) 或直接用解析向量可得 $\|H_d(-iy)-\phi_d\|=O(y)$。详细地，$y$ 在零附近时对未加 $e^{yQ_-/d}$ 的波统一有某个固定正指数矩，因为 (4) 对 $d'$ 可用任何固定的 $c'd'<1$；用 (3) 搬回，指数宽度有正下盖。因此指数改变量为 $O(y)$，普通前管波及 $O_d$ 同样。于是
$$
    \sum_{p_j(0)>0} p_j(0)\log\frac{p_j(-iy)}{p_j(0)}
                      =2(h(y)-1)+O_{\rm partition}(y^2) .
$$
代入次调和式，除 $-y$ 反向，送 $y\downarrow0$，得到 (8) 的有限分割版。取一列生成实轴 Borel 集的递增有限分割，相对熵单调趋于全值。可由有界简单函数的变分式和鞅逼近证明。再用单调收敛即得 (8)。

若 $D_X(d)=0$，则 $H_d(t)=\phi_d$ 对所有实 $t$ 成立。由 (7)，$K(rs)/K(r)$ 在 $0<r\le2d$ 与 $r$ 无关，对任意 $s\ge1$ 成立。正距离解析延拓给全部 $r>0$，故 $K(r)=r^{-2\Delta_\sigma}$，$\alpha\le\Delta_\sigma\le\beta$。以下记 $\delta=\Delta_\sigma$。

## 一侧等号恢复整场

只须取 $d=1$，因更换长度单位不改变等号，或在下述所有光坐标同乘 $d$、用 $Q_-/d$ 及 $C_{1/d}$。纯幂时
$$
           O_1(z)=2^{-\delta}(1+iz)^\delta .
$$
由 $H_1(t)=\phi_1$，$t>0$，
$$
          e^{-itQ_-}\psi_1
                   =(1+it)^{-\delta}\Psi\left(i,\frac{i}{1+it}\right).
                                                                 \tag{9}
$$
取 $C=C_1,\ q=i e^s$。用 (3)，以 $h=e^{-iQ_-}\phi_1$ 得
$$
     e^{isK_C}h
          =\frac{2^\delta}{(1+i e^s)^\delta}
                \Psi\left(-\frac1q,\frac{q}{1+q}\right).
                                                               \tag{10}
$$
核对参数时先作 $U_s e^{-i e^sQ_-}=e^{-iQ_-}U_s$，再在 (9) 取 $t=e^s$。这一步用的是半侧真正的仿射关系。

定义上半平面向量
$$
          \xi(q)=q^{-\delta}(1+q)^{-\delta}
                       \Psi\left(-\frac1q,\frac{q}{1+q}\right).
$$
两幂各从正半轴延拓。两条光坐标均为保持上半平面的实分式变换，差商相乘给
$\langle\xi(q),\xi(q')\rangle=[-i(q'-\bar q)]^{-2\delta}$。支的常数相位由 $q=q'$ 的正范数确定。故在 $\xi$ 的闭张成上 (10) 恰为普通时间轴的酉伸缩轨道乘固定相位 $e^{i\pi\delta/2}$，因为 $q^\delta=e^{i\pi\delta/2}e^{s\delta}$。由 Laplace 唯一性该轨道张满此副本，故它约化 $K_C$。

在 $q>0$ 实段，轨道两光坐标落在 $C$ 内，权正实。沿实轴的紧支光滑涂抹在该区间给真实 Tomita 实向量，严格类时性及能量去窗同[偏心轨道](orbit.md#轴线变形)。$K_C$ 在此副本上恰是半轴伸缩生成元。于是 $J_C$ 也在此处是半轴的模共轭，因为对上述实向量 $\eta$ 有 $J_C\eta=e^{-\pi K_C}\eta$，它们复全。这给出将 $C$ 的整个 Tomita 图投到该副本恰得正半轴图。

对 $q<-1$，两光坐标为 $u>0,v>1$，均严格在顶点未来。用[负半轴正交补](../20261211-ising-c4-02-entropy/phase/condition.md#图的正交补)，在任一有界自伴 $A\in\mathcal M(C)$ 上有
$$
       \langle\xi(q),A\Omega\rangle
               =e^{2\pi i\delta}\langle A\Omega,\xi(q)\rangle .
$$
对实输入点 $p(q)=(-1/q,q/(1+q))$，两幂在此负段的上边值合起来带 $e^{-2\pi i\delta}$。因此
$$
      \langle\Psi(p(q)),A\Omega\rangle
                = e^{-2\pi i\delta}
                      \langle A\Omega,\Psi(p(q))\rangle .
                                                               \tag{11}
$$
先取内紧局域 $A$ 作小实时空平移磨光，此式逐点成立，由联合谱的任意高能量矩可把点波当分布对磨光向量配对。送 $q\to-\infty$，点 $p(q)$ 趋于截锥顶点 $(0,1)$，故 (11) 在顶点仍成立。

将顶点移到零，区域变成完整过去锥与 $v>-1$ 的交。绕顶点真实推进可把 $1$ 换成任意正数。于是对每个紧含于开过去锥的局域自伴测试都有顶点的未来相位 (11)。时间反射把相位共轭，给过去一点对未来锥的相位。将过去点移遍负时间轴，先对实紧窗积分，再去掉测试算子的平移磨光。由实虚分解和强星稠密性，得到磁场网的 (P)。所用[单切线恢复](../20261211-ising-c4-02-entropy/phase/condition.md#单切线的谱恢复)给整场固定。该证明未单独假设整锥真空分离。

## 偏心盘的首项

本节另用 02 [盘的一阶相加 (1)–(2)](../20261211-ising-c4-02-entropy/isolate/derivative.md)，Git 对象 `3cfcab59b8`。对 $D_c$、$p_d$、$\tau=cd$、$B_2$ 沿用该稿及偏心点稿的记号。结合该稿的导数与偏心点稿 (4)，有
$$
    \boxed{\quad
       \lim_{\tau\downarrow0}
           \frac1{\tau}\log\frac{B_2(d,\tau)}{\Gamma_{D_c}(d)}
                    = 2D_X(d).
    \quad}                                                      \tag{12}
$$
若整场固定，[偏心配对 (1)](orbit.md)有精确等号，故 (12) 右侧为零。这给 (1) 的反向。反之，任意非固定切线上**每个**固定 $d>0$ 都有严格正的一阶损失。改用单侧 $C_c$ 时，右侧系数为 $D_X(d)$，只需 02 偏心点稿的单侧式。上盖和零阶极限本身还不排除严格正的一阶项。

**核验。** 已分开核算 (3) 的时间反射号、(4) 的推进倍率、(6) 的三项、(8) 在零点的一阶比较及 (11) 的两次相位。02 盘的一阶相加看过 (3)–(10) 的两端换元、模图极限和中心逼近，该稿相反方向的上游交叉尾未逐项重证。此处 (2) 仍为条件，未证 C。
