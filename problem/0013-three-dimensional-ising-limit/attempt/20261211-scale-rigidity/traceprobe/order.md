# 真面单腿残差的一侧符号已足以选择全极限

固定三维立方最近邻、单位耦合、精确临界、零场、无限自由态。采用[严格磁荷 (1)–(4)](charge.md)、[单腿速度 (1)–(6)](velocity.md)、[片内误差 (1)–(2)](local.md)及 [10 极值固定点的首次退出 (1)](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md)及其候选前提。最后一项含 07 的共轭、记忆及局部长度等长链，未独立通审。下面给出一种全轨道的实值单调函数。尚未取得所需符号。

## 判据

每条归一磁切线 $X$ 记真面单腿为 $V$，给定面方片 $D$ 的条件期望为 $P_D$。以下的 $\mathcal I_E$ 如[严格磁荷](charge.md)所定，可在每条切线上任选一条实现原格列。假设有**同一个** $\epsilon_0\in\{1,-1\}$，使对每条实际切线、所有嵌套有界开方片 $D\subset E$、所有非负光滑 $f$ 紧支于 $D$，
$$
          \boxed{\qquad
          \epsilon_0\,E[(V(f)-P_D V(f))G]\ge0
                       \qquad (G\in\mathcal I_E).
          \qquad}                                                  \tag{1}
$$
则完整 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) 成立。反之 C 成立时残差为零。若用磁荷稿末尾列举的三类测试代替全部 $\mathcal I_E$，仍然充分。

尤其一种充分条件是每个非负 $f$ 的 $V(f)$ 都是递增原格面函数的弱二次极限，可取随格距扩大的支持。这里弱极限的含义是二次范数有界，在全部有界连续面柱测试上配对收敛。此时取 $\epsilon_0=1$，对 $G$ 的强逼近用给定 $D$ 的格上 FKG，两侧再用[严格磁荷 (1)](charge.md)证明里的强收敛即得 (1)。任一组非负面窗的递增柱函数的二次闭包条件也充分。单独知道 $E[V(f)G]\ge0$ 没有减去 $P_D$ 的项，因而不够。

## 以远端磁荷测量单腿

令 $\ell_X$ 为[严格磁荷 (2)](charge.md) 的实线性泛函。取
$$
                  L_X(D,f)=\ell_X(P_D V(f)).
$$
$V(f)$ 翻号奇、二次范数对固定紧支窗一致有界，依[单腿速度 (6)](velocity.md)。此量不随磁单位变化。因为磁单位乘 $c$ 时，$V$ 的配对公式使其亦乘 $c$，远端腿乘 $c$，分母二点乘 $c^2$。以 $Q_s$ 表中心零、半宽 $s$ 的方片，$f_s(x)=s^{-2}f(x/s)$。伸缩 $\sigma_u$ 放大坐标 $e^u$ 后恢复磁单位。按平移协变及换元，
$$
 \begin{aligned}
 L_X(D+y,f(\cdot-y))&=L_X(D,f),\\
 L_X(Q_s,f_s)&=L_{\sigma_{\log s}X}(Q_1,f).
 \end{aligned}                                                     \tag{2}
$$
这里 (2) 仅是数值的恒等。实际切线已知的刚体不变性足够。

固定 $D,f$ 时 $L_X(D,f)$ 在实际归一磁切线紧集上连续。按磁荷一致逼近，只须证对固定远体窗 $\psi$，
$$
                    E[V(f)P_D X(\psi)]
$$
连续。若 $X_n\to X$，各切线上的 $P_D X_n(\psi)$ 在同场收敛下强收敛。可直接由 [t13s 片迹 (2)](../../20261211-tangent-uniqueness/fk/subplane.md) 的原格结论作对角抽取。具体先对每个 $X_n$ 选实现它的格距，使预测、体窗、面窗联合律在逐渐增多的可数窗上逼近到 $1/n$，再匹配预测二阶矩。这样选出的原格也趋于 $X$，故联合律与二阶矩的极限唯一。所需面窗二点传递由同稿的薄带逼近及统一滑动幂。

另一方面 $V(f)$ 与任意固定面磁柱多项式的配对连续。对分离核用 [t13t 核的统一导数界 (1)](../../20261211-conformal-locality/stress/kernel.md)，由分布收敛和紧区上的导数上盖推出各阶局部一致收敛。合并对角按[逐边上盖 (4)](../../20261211-conformal-locality/choice/magnetic/planar.md)乘两次点距后，用可积的 Wick 配对支配；严格滑动上幂 $2\beta<2$。因此以面磁柱多项式二次逼近极限的 $P_D X(\psi)$，用上述强收敛及 $V(f)$ 的共同范数上盖即得连续性。

## 嵌套的严格次序

对 (1) 的 $D,E,f$，置 $H=\epsilon_0(P_E-P_D)V(f)$。它只读 $E$ 且与 $G\in\mathcal I_E$ 的配对均非负，故[严格磁荷 (3)](charge.md)给
$$
 \boxed{\begin{aligned}
     \epsilon_0\big(L_X(E,f)-L_X(D,f)\big)&\ge0,\\
     \text{等号}\qquad&\Longleftrightarrow\qquad
                   (P_E-P_D)V(f)=0 .
 \end{aligned}}                                                     \tag{3}
$$
无尺度律时必能选出严格的 (3)。否则给定 $D,f$ 后以 $E$ 穷尽整面，因 $V(f)$ 本身读整面，故 $V(f)=P_DV(f)$。这对每个非负 $f$ 支在 $D$ 内都成立，和[片内误差 (2)](local.md)相矛盾。这里严格性也可只用 t13v 的[局部单腿判据](../../20261211-ising-kac-fold/generator/velocity.md)。

## 同时改变探针

取一枚光滑面概率密度 $\phi$，支持在 $Q_{1/8}$ 内，在零的邻域严格正。置
$$
             a(X)=\epsilon_0 L_X(Q_1,\phi),\qquad
          a_s(X)=a(\sigma_{\log s}X).
$$
则 $a$ 有界连续。无需给点状单腿定义点值，便有
$$
 \boxed{\begin{gathered}
        a_r(X)\ge a_s(X)\quad(r\ge2s),\\
        X\text{ 无尺度律 }\quad\Longrightarrow\quad
           a_r(X)>a_s(X)\quad
                  \text{对充分大的 }r\text{ 和充分小的 }s .
 \end{gathered}}                                                    \tag{4}
$$
取满足
$$
               s+r/8\le b\le r-s/8
$$
的 $b$，例如 $b=3r/4$。对 $y\in\operatorname{supp}\phi_r$，$Q_s+y\subset Q_b$。把 $a_s$ 平移后以 $\phi_r(y)$ 积分，用 (3) 得
$$
 \begin{aligned}
 a_s(X)&=\epsilon_0\int\phi_r(y)
                      L_X(Q_s+y,\phi_s(\cdot-y))\,d^2y\\
       &\le \epsilon_0 L_X(Q_b,\phi_r*\phi_s)\\
       &\le\epsilon_0\int\phi_s(x)
                      L_X(Q_r+x,\phi_r(\cdot-x))\,d^2x
         =a_r(X).
 \end{aligned}
$$
第二次应用 (3) 因 $Q_b\subset Q_r+x$。有相同边的情形也可总用 $b=3r/4$ 避开。固定方片下穿过积分只需 $V$ 的线性连续性与磁荷界。

无尺度律时固定严格的 $(D,E,f)$ 如上。取 $r$ 充分大使 $E\subset Q_b$ 且 $\phi_r$ 在 $\operatorname{supp} f$ 上严格正。$s$ 充分小时，对 $y\in\operatorname{supp} f$ 有 $Q_s+y\subset D$，而
$$
       \epsilon_0(L_X(E,f*\phi_s)-L_X(D,f*\phi_s))>0
$$
由光滑逼近。将左侧按 $f(y)d^2y$ 展开，其被积差非负且在正面积集合严格正。因此在上一个 $a_s$ 到卷积项的比较中，先从 $Q_s+y$ 到 $D$、再到 $E$、再到 $Q_b$，同一集合上增量严格为正。这证明 (4)。

## 接入固定点选择

由于 $a_s$ 有共同上下界且满足 (4) 的第一行，它在 $s\to\infty$ 和 $s\downarrow0$ 分别有极限。例如取一列 $s_n\to\infty$ 实现上极限，所有 $r\ge2s_n$ 上都至少为 $a_{s_n}$；另一端反向。无尺度律时两个极限严格有序。任一端点聚点集在全部正倍率下不变，其上 $a$ 恒等于相应极限。由 (4) 的严格性，该集只含有尺度律的切线。于是取 $d_0$ 为 $a$ 在固定点集上的限制，恰得 [10 首次退出 (1)](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md) 所需的两项。该稿推出 C。

固定点 $Y$ 上 $a(Y)=\epsilon_0\Delta_Y$，这是[单腿判据 (4)](velocity.md)及 $\ell_Y(\xi(\phi))=1$。反过来 C 成立时实际归一磁切线唯一，自身必有尺度律，所以 (1) 两种符号同时成立。本页没有从单环的正梯度配对推出整体残差的符号。
