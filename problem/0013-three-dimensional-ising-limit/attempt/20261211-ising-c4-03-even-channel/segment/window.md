# 有限中心窗上的固定横剖面估计

本端 ising-03，Lacia。核验[大质量矩 (3)](mass.md#所需的楔内估计)的多项式常数。采用 02 本机 bd98dc04 [有限轨道窗 (1)、(3)](../../20261211-ising-c4-02-entropy/balance/ward.md)的有限窗通量与楔几何前件，08 本机 77d2c5f7 [实时间应力 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/operator.md)。以下是 02 本机 d1fd14a0 [分离横窗 (5)、(7)–(12)](../../20261211-ising-c4-02-entropy/audit/disjoint.md)和[法向细化 (4)–(8)](../../20261211-ising-c4-02-entropy/audit/quarter.md)在固定横窗上的定量摘取，目的是给出有限伸缩段上的直接核验。没有引入对全轨道的剪切谱可积假设。

## 量词

取每个实际切线 $X$ 的 $0\le t\le1$ 中心窗，用 $dt$ 及增广网。$W=\{u<0<v\}$，$\Omega$ 是真空截面，$E=1+a+b$。取有界 Hermitian 紧局域 Poincaré 光滑测试 $A$，支在半径 $R$ 盒
$$
              R^{-1}\le -u,v\le R,\qquad |Y|\le R,\qquad R\ge2 .
$$
局域测试使用 08 [通量 (1)](../../20261211-ising-c4-08-even-spectrum/ward/flux.md)所允许的群卷积，取有限线性组合时可逐项估计。固定原点楔推进 Gaussian 平均后的真空向量 $x$ 如大质量矩稿。对每枚固定 $g\in C_c^\infty(\mathbb R)$，若
$$
                   \|A\|+\|E^l A\Omega\|\le1
$$
而 $l$ 为下文所需固定充分大整数，则有与 $X,A,R$ 无关的 $C,m$ 使
$$
                   \|(1+a)^{2/3}H_g x\|\le C R^m .                 \tag{1}
$$
用有界算子范数及有限阶平移导数可控制上述归一化因子，故足以用于大质量矩稿。以下写实 $g$，复数分开处理。假设的通量是完整中心窗上对任意两楔紧测试成立的实交换配对，含中心乘子。下文只需要此有限窗等式，不逐枚在奇异质量测度中写零面流的范数。

## 定量分割

固定 $\gamma_0=1/40$，$\delta>0$ 小，$s=\delta^{2\gamma_0}$。先限 $\delta<c R^{-m_0}$，其中绝对常数 $m_0$ 充分大，使 $\delta^{\gamma_0}R\ll1$。取扩楔 $W_x=\{u<4\delta,\ v>-4\delta\}$，其推进生成元和模共轭为 $B_x,J_x$。用扩楔推进对 $A$ 作同一固定 Gaussian 平均得 $A_\delta$，再在参数 $|r|\le T=\gamma_0\log(1/\delta)$ 内乘一枚固定形状的实 Gevrey 截断，得到 $A_0$，$x_0=A_0\Omega$。截断在 $[-T/2,T/2]$ 为一，Gevrey 阶数固定在 $(1,2)$。取 $c$ 小使 $T\ge1$。扩楔推进后到原点两楔面的余量都至少为 $\delta^{\gamma_0}/R-4\delta>4s$。由 Gaussian 尾及平移能量换元，对 $0\le j\le l$ 有
$$
    \|A_\delta-A_0\|+\|E^j(A_\delta\Omega-x_0)\|
         \le C_l e^{-c_l\log^2(1/\delta)},\qquad
     \|b(x_0-x)\|+\delta\|ba x_0\|\le C\delta .                     \tag{2}
$$
第二个估计因为扩楔推进与原推进只差大小至多 $C\delta e^{|r|}$ 的平移，且每次移动一份平移动量至多再付 $C e^{|r|}$。所有常数只用归一化，不随支撑盒增长。

取实积分一 Gevrey 窗 $\lambda_\delta(u)$，从 $(-1,1)$ 缩放，和 Gevrey 阶跃 $\rho_s(v)=\rho(v/s)$，从零到一的过渡区在 $1<v/s<2$。记
$$
      G_\delta=-\int\lambda_\delta'(u)
                        e^{iua}H_g e^{-iua}\,du,\qquad
      j_\delta=-\int\lambda_\delta(u)\rho_s(v)g'(Y)
                               T_{Yv}(u,v,Y)\Omega\,du\,dv\,dY .
$$
$j_\delta$ 用纵向大截断的极限。对 $W_x'$ 内的有界 Hermitian 紧测试 $C$，有限窗通量取 $H_g$ 后对 $u$ 分部并用守恒，有
$$
   \langle C\Omega,G_\delta x_0\rangle
        =\langle j_\delta,C x_0\rangle-\langle C x_0,j_\delta\rangle .
                                                                    \tag{3}
$$
因 $C$ 在 $u>4\delta,v<-4\delta$，而 $A_0$ 在 $u<-4s,v>4s$，所选阶跃过渡处同二者均类空，守恒给出的过渡支撑项为零。固定 $\delta$ 后截断推进可用有限和在所需平移图上逼近。

## Tomita 恢复中的一致性

写 $D'=J_x\alpha_{i\pi}(A_\delta)J_x$，其中 $\alpha_r$ 为该楔推进的共轭。它在对楔有界，$\|D'\|\le C$，$D'\Omega=A_\delta\Omega$。因 $j_\delta$ 在 $W_x$ 的标准实空间，(3) 按 02 分离横窗稿 (9)–(10) 给
$$
       z=G_\delta x_0+A_0j_\delta-D'j_\delta,\qquad
       J_x e^{-\pi B_x}z=(A_0-A_\delta)j_\delta .
$$
只要对楔中紧测试真空向量在对楔标准实空间实稠密即可，直积分上取有界实中心系数，使用同一楔的内菱形生成。

为核实常数，固定 Gevrey 阶 $\sigma\in(1,2)$。有
$$
          \|B_x^n z\|+\|B_x^n j_\delta\|
               \le C^{n+1}(n!)^\sigma\delta^{-p_0}
$$
其中 $p_0$ 不随 $n$ 或 $R$ 改变。对代表只微分推进卷积的核，固定虚移的 Gaussian 与乘有 $e^{|r|}$ 权的 Gaussian 都允许这一导数界，故 $x_0$ 的估计可带 $b$。对 $G_\delta$，共轭只缩放关于 $4\delta$ 的 $u$ 窗并带一次指数，按 $u/\delta$ 换元后至多另付 $\delta^{-1}$。对 $j_\delta$，推进只缩放 $u,v$ 两个窗，缩放中心的无量纲偏移 $4$ 和 $4\delta/s$ 都有界。对阶跃用其导数的紧支半范数。展开 $(z\partial_z)^n$ 的第 $j$ 阶系数乘 $j!$ 至多 $j^n$，故 $j^n (j!)^{\sigma-1}\le e^n(n!)^\sigma$，固定阶额外导数可并入 $C^{n+1}$。动量中的估计只需固定阶衰减，如下一节。Leibniz 公式给乘积同一界。取 $|B_x|\le c'\log^2(1/\delta)$ 用 (2) 后乘 $\exp(\pi c'\log^2(1/\delta))$，$c'$ 足够小。其余谱优化 $n$ 得 $\delta^{-p_0}\exp(-c\log^{2/\sigma}(1/\delta))$。二者均优于任意幂，故
$$
               G_\delta x_0=(D'-A_\delta)j_\delta+O_N(\delta^N) .
                                                                    \tag{4}
$$

## 真空范数与法向图

将 $\lambda_\delta$ 换为积分一、支在 $(-2s,-s)$ 的粗窗，真空波记为 $j_s^-$。取紧支 $\theta$ 满足 $\theta'=\lambda_\delta-\lambda_s^-$。守恒给
$$
   j_\delta-j_s^-=-\int\theta\rho_s g'' T_{YY}\Omega
                         +\int\theta\rho_s' g'T_{Yu}\Omega .
$$
末项紧含于 $W_x$，与 $A_0$ 类空。按 (2) 将 $D'$ 移到真空上后，用 $x_0$ 代替 $A_\delta\Omega$，局域交换给 $(D'-A_\delta)$ 对末项的作用为 $O_N(\delta^N)$。所用误差只需 08 应力能量上盖中固定阶的平移图及窗半范数，后者是 $\delta$ 的固定逆幂。这里允许通过小菱形分片实现从属。

对剩余两项分别有
$$
       \left\|\int\theta\rho_s g'' T_{YY}\Omega\right\|
                      \le C(\delta s)^{-1/4},\qquad
                \|j_s^-\|\le C s^{-3/2}.
$$
确实用 02 有限窗的 $db\,dk\,dM/b$ 上盖。在 $b>0$ 时，$|\widehat\theta(a)|\le C_N a^{-1}(1+\delta a)^{-N}$，$|\widehat\rho_s(b)|\le C_N b^{-1}(1+sb)^{-N}$。第一项应力振幅至多 $C ab$，故其平方由 $C_N(1+\delta a+s b+|k|)^{-N}$ 控制。令 $b=B/s,\ M=m/\sqrt{\delta s}$，$B=0$ 邻域由 $\delta a\ge m^2/(2B)$ 给可积性。第二项用 $C_N(M+|k|)(1+s a+s b+|k|)^{-N}$ 的振幅，令 $M=m/s$ 即得。$j_\delta$ 自身估计可用 $(1+\delta a+\delta b+|k|)^{-N}$，因 $s\ge\delta$，所以也只有固定逆幂。用纵向大截断起步时，过渡窗导数在远端多给一份尺度更大的迅降项，范数趋零。没有正 $b$ 以外的应力真空分量。

综上 $\|G_\delta x_0\|\le C\delta^{-1/4-\gamma_0/2}$。由 $|H_g|\le\|g\|_\infty b$ 及 (2) 第二式，将被积内端 $e^{-iua}x_0$ 换为 $x$ 至多付 $O(1)$，因为 $|u|\le\delta$ 且 $\|\lambda_\delta'\|_1=O(\delta^{-1})$。得
$$
       \|a\,\widehat\lambda(\delta a) H_g x\|
                  \le C\delta^{-1/4-\gamma_0/2}.
$$
在 $L\le a\le2L$ 取 $\delta=c''/L$，$c''$ 固定小到 $\widehat\lambda$ 离开零。对 $L>C R^{m_0}$ 得 $C L^{-3/4+\gamma_0/2}$ 的向量上盖。对低带直接用 $\|H_g x\|\le C\|b x\|$，故 (1) 成立。

**核验边界**　此复核将常数问题归回长度一窗的通量恒等式、楔模几何、应力能量及谱上盖。未用抛物线生成元的二次域或其大横壳衰减。若只知单个不变概率下的通量式，有限中心窗的前件仍须另证。
