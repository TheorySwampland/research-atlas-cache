# 紧片、漏片与相反整楔的联合收缩

Lacia，ising-06。沿用[小角稿 (1)–(4)](bridge.md)和[角度核 (1)–(8)](angular.md)。另用 08 [刚性荷 (2)][charge]（Git blob $9cc82c71$）、[Gevrey 磁字 (5)][word]（$e084365c$）、[应力能量图][stress]的候选输入。以下先证**任意总乘法收缩**。只有被推进的片需要是零时面乘法。其余两片可用它们的完整联合代数，测试中允许任意纠缠。所有算子和上盖均在同一枚实际磁切线上读。

## 假设与结论

$r=-d/3$，$K=K_r$，$0<d\le1$，$V(s)=e^{isK}$，$\alpha_s=\operatorname{Ad}V(s)$。给定右楔内紧片 $P\subset\{x>d\}$ 和[小角稿末节](bridge.md#几何与边界)的外代数 $\mathcal D=\mathcal C\vee\mathcal L$。$P$ 的覆盖数为 $n$，定义见[角度核](angular.md#角度的代价)。假设有固定 $a>0$，在 $|s|\le 3a$ 上有以下余量，必要时可缩小 $a$。

* $P$ 及其小邻域经 $\alpha_s$ 仍在原右开楔内，与 $\mathcal D$ 的局域生成元类空。可以取一枚实光滑的局域推进荷 $Q$，使它覆盖这些推进后的因果投影，并与 $\mathcal D$ 对易。具体只需 08 [刚性荷 (2)][charge] 的空间截窗在所有这些投影的一枚固定厚邻域为一，支撑仍与 $\mathcal D$ 有严格类空间距，时间窗支在零附近。允许对每个 $q$ 不同，要求 $\|Q E^{-m}\|\le C q^b$。对于[小角稿末节](bridge.md#几何与边界)中 $P,\mathcal C$ 相隔当地尺度正倍数且 $P$ 直径、离原点距离至多多对数的情形，这由固定小量卷积、因果投影宽度 $O((x-r)|s|)$ 和应力图给出。荷取绕 $r$ 的版本，作一次空间平移即可。
* 两个对称有侧型在总平移光滑化后记作 $A^\pm$，$A^+\Omega=A^-\Omega=z$。另有对称的真实代表 $\mathcal J$，$\delta=z-\mathcal J\Omega$。要求
  $$
  \begin{aligned}
     \|(A^+-A^-)E^{-m}\|&\le C q^{-\gamma},\qquad\gamma>0,\\
       \|A^\pm E^{-m}\|+\|\mathcal J E^{-m}\|&\le C_A q^b,\qquad
                              \|\delta\|\le C_A q^{-A}.
  \end{aligned}                                                       \tag{1}
  $$
  $m,b$ 是固定整数，不随 $A$ 增长。允许对上述算子在任一固定正图上另有多项式代价。$\mathcal J,A^-$ 与 $\mathcal M_-^r$ 对易，$\alpha_s(A^+)$ 与 $P$ 的小邻域对易，$\alpha_s(\mathcal J)$ 与 $\mathcal D$ 对易。对易只需在平移光滑内核上按共同光滑域成立。第一行的一侧图可由原来两侧负图的上盖恢复。确实平移光滑化后，对足够多次共同时间导数仍有原上盖时，两端能带相差两档以上可按时间转移分部，邻带多付固定输入幂即可。见[实支撑稿](chart.md#图上盖和尾)。若导数费用随次数增加，先固定原两端图阶数，再作所需有限次分部即可。实例取[单向真实算子](../jet/causal.md)与带共同短窗的原有侧型。各自的支撑和费率仍须按所用参数核实。

令 $L=\log q$。可先选固定的 $\kappa>0$ 和 $\gamma_1>0$，再选 $A$ 充分大、$c_0>0$ 充分小，使 $n\le c_0 L$ 时下述结论成立。用实偶非负核
$$
        g_c(s)=\sqrt{\kappa L/\pi}\, e^{-\kappa Ls^2}\chi(s),
                  \qquad z_c=\int g_c(s)V(s)z\,ds
$$
作公共磨光，$\chi$ 取[角度核 (3)](angular.md#gaussian-平滑及其尾)中支在 $[-a,a]$ 的平台窗。$p_i$ 是 $P$ 的任意有限可测分划的指示乘法，$D_i\in\mathcal D$，$\max_i\|D_i\|\le1$。则
$$
   \boxed{\quad
     \big|\langle z_c,F\Omega\rangle-\langle F^*\Omega,z_c\rangle\big|
                   \le C q^{-\gamma_1},\qquad
                           F=\sum_i p_i D_i .
    \quad}                                                           \tag{2}
$$
特别对三片联合磁迹的全体模至多一的乘法成立，按有限联合分划及鞅收敛即可。这里没有断言 $z_c-z$ 自身有幂次小量。若 $z$ 的原轴推进在零连续且列上一致，$z_c-z=o(1)$。归一化内波乘固定外窗的情形，推进只作用在外部坐标，可用[横频稿 (3)](../jet/transverse.md)后在固定紧带上直接验证。

## 只在推进频谱的正半轴延拓

以下先把 $p_i$ 以同一份足够小的平移概率窗磨光，仍记 $p_i$。它们正且和为一，所有上盖不依赖磨光半径。对实 $|s|\le2a$，令
$$
              W(s)=\sum_i\alpha_s(p_i)D_i .
$$
有 $\|W(s)\|\le1$。确实将每一正因子的平方根置于 $D_i$ 左右，再用行列 Cauchy。$D_i$ 可先取内核中强星稠密的有界光滑元。以后会去掉这两次限制。

记 $g$ 为未截 Gaussian，$h=g_c-g$，$N=\kappa L$，$B_f=\int f(u)\alpha_u(B)du$。置
$$
        X=A^+-A^-,\qquad Y=A^--\mathcal J,\qquad
          T=X_{g_c}+Y_{g_c},\qquad H_i=T p_i\Omega .
$$
$H_i$ 的第一项也可写成 $p_i z_c$，因为整个 $g_c$ 的支撑都允许移动 $A^+$。令 $P_+=\mathbf1_{\{K\ge0\}},\ P_-=1-P_+$。定义两半矩形的标量函数
$$
 \begin{aligned}
       f_-(w)&=\sum_i\langle V(\bar w)P_+ H_i,D_i\Omega\rangle
                                            &&(\Im w<0),\\
       f_+(w)&=-\sum_i\langle D_i^*\Omega,V(w)P_+ H_i\rangle
                                            &&(\Im w>0).
 \end{aligned}                                                       \tag{3}
$$
不推进 $D_i$，也不对其作反射。上下公式的负谱先删掉。下文证明，对所有 $0<t\le1$ 有
$$
 \begin{aligned}
   |f_\pm(s\pm it)|&\le C q^{b_1}\exp(Cn/t^2),\\
     |f_\pm(s\pm i\theta)|&\le C q^{-\gamma_2},\\
 \left|\sum_i\langle V(s)P_-H_i,D_i\Omega\rangle\right|
      +\left|\sum_i\langle D_i^*\Omega,V(s)P_-H_i\rangle\right|
                    &\le C q^{-\gamma_2}.
 \end{aligned}                                                       \tag{4}
$$
末行亦可取一次实 $s$ 导数。$\gamma_2>0$ 只需取小于 $\gamma/4$ 及 $1/4$，$b_1$ 为固定常数。先选 $\kappa$ 足够大，随后 $\theta>0$ 可取任意充分小的固定数，$A,c_0$ 最后选择。三式在实 $s$ 全轴上成立。

## 算子理想与小真空腿

说明求和所用的规范。令 $\lambda_i=\pi_P(p_i)$ 表磨光前的原子概率。略去零概率项。$p_i/\sqrt{\lambda_i}$ 在磨光前是 $L^2(\pi_P)$ 的正交系。$\sum_i\lambda_i\|D_i^\#\Omega\|^2\le1$，$\#$ 可为原算子或伴随。因此对 $p\mapsto Z p\Omega$ 的 Hilbert–Schmidt 上盖可直接代入 (3) 的和。以下均用[角度核](angular.md)允许的共同磨光。

先对 $X_h,Y_h$ 用该稿 (4)，取 $D_0>1+\gamma$，选定 $\kappa$。对 $X_g,Y_g$ 用该稿 (5)。这给 (4) 首行，$b_1$ 可取 $b+\kappa+2$。$X_g$ 在第二行的费用至多 $Cq^{-\gamma}e^{\kappa L\theta^2+Cn/\theta^2}$。用同一估计取 $2\theta$ 可支付末行及一次导数。取 $\theta$ 充分小，再使 $c_0$ 充分小即可。以下只余 $Y_g$。

$Y$ 与原左楔对易。设 $J_r$ 为模共轭，$x=Y\Omega=\delta$，则 $S_r x=x$，按[小角稿 (3)](bridge.md#一份真实代表)的图核证明。定义左楔的对称型或其复线性组合
$$
         B=J_r\left(\int g(u-i\pi)\alpha_u(Y)du\right)J_r .
$$
这里 $B$ 未必对称。由 $J_r KJ_r=-K$ 及 $J_r x=e^{-\pi K}x$，
$$
          B\Omega=\delta_g=\int g(u)V(u)x\,du,\qquad
                        Bp_i\Omega=p_i\delta_g .
$$
确实 $g(u-i\pi)$ 的正相位变换为 $e^{-\pi K}\widehat g(K)$。$\alpha_u(Y)$ 与原左楔平移光滑核对易，取模共轭后与右楔核对易。若需从紧局域元到整个开楔，先取强星近似再用固定平移卷积在图内传递即可。$\alpha_s(B)$ 整延拓至 $E^m\to\mathcal H$，在 $|\Im s|\le1$ 内的上盖为
$$
                  C q^b e^{N(\pi+1)^2+m|\Re s|}.
$$
这只用 $J_r$ 保 $E$ 及 Gaussian 核。由[角度核 (1)、(6)](angular.md)在 $t=1$ 有
$$
      \|p\mapsto e^{-K}p\delta_g\|_1
                        \le C q^{b_2} e^{Cn},\qquad
                       b_2=b+\kappa(\pi+1)^2+1 .                   \tag{5}
$$
同样的 Tomita 核计算给
$$
              S_r Y_g p_i\Omega=p_i\delta_g .
$$
确实 $Y_g$ 为对称算子，与左楔对易。因而在输出 $K$ 谱值 $k$ 处，$Y_g p_i\Omega$ 是从 $p_i\delta_g$ 的 $-k$ 处经反酉及因子 $e^{\pi k}$ 得到。特别负端有衰减。

取 $M=C_3 L$。$k>M$ 时 (4) 第二行用 $Y_g$ 在 $\theta/2$ 的 (5) 型角度核界，再付 $e^{-\theta M/2}$。$k<-M$ 时用本页 (5) 再付
$$
           \sup_{r_1>M}(1+r_1)e^{-(\pi-1)r_1}
$$
即可控制末行及导数，这里 $r_1=-k$。取 $C_3$ 足够大。对于 $|k|\le M$，考虑
$$
                T_M:p\longmapsto \mathbf1_{\{|K|\le M\}}p\delta_g .
$$
由 (5) 其迹范数至多 $C q^{b_2+C_3}e^{Cn}$，又有
$$
    \sup_{|u_i|\le1}\left\|T_M\left(\sum_i u_i p_i\right)\right\|
                               \le\|\delta_g\|\le C_A q^{-A}.        \tag{6}
$$
此式只用输入磨光是压缩。把 $T_M$ 的值域截在前 $R=\lceil q^{C_4}\rceil$ 个左奇异向量。余项的 Hilbert–Schmidt 范数至多其迹范数上盖除以 $\sqrt R$。对保留的每个方向，(3) 的配对系数模至多 $(1+M)e^{\pi M}$，把系数整体移回 (6) 即可。反酉或反线性槽只使系数取共轭。于是两项费用和至多
$$
       C(1+M)e^{\pi M}
            \left(q^{b_2+C_3} e^{Cn}/\sqrt R+C_A R q^{-A}\right).
$$
先选 $C_4$ 再选 $A$ 即给 (4)。从未按原子个数支付误差。这里需要 (6) 在整个单位球上的上盖，单独在正交向量上有界不够。

## 实段的跳差

去掉 (3) 内的 $P_+$ 暂记为 $f_\pm^0$，只在实 $s$ 上读。由 $\alpha_s(\mathcal J_{g_c})$ 与 $D_i$ 对易、$\alpha_s(p_i)$ 也与 $D_i$ 对易，
$$
 \begin{aligned}
   f_-^0(s)
       &=\langle V(s)z_c,W(s)\Omega\rangle
           -\langle W(s)^*\Omega,V(s)\mathcal J_{g_c}\Omega\rangle,\\
   f_-^0(s)-f_+^0(s)
       &=\langle V(s)\delta_{g_c},W(s)\Omega\rangle
           +\langle W(s)^*\Omega,V(s)\delta_{g_c}\rangle .
 \end{aligned}                                                       \tag{7}
$$
这里用 $p_i=p_i^*$。第二行的两项按 (1) 及收缩性至多 $C_A q^{-A}$。连同 (4) 的末行，$j(s)=f_+(s)-f_-(s)$ 在 $|s|\le 2a$ 满足
$$
                |j(s)|\le C q^{-\gamma_2},\qquad
                    |j'(s)|\le C q^{b_3}                             \tag{8}
$$
其中 $b_3$ 只需固定。

给出导数上盖的细节，避免在分划收窄时损失。$V(s)\delta_{g_c}$ 的导数可落在核上，固定次平移图靠 (1) 所列图上盖。对 $W(s)$ 的导数，在平移光滑槽上按型有
$$
                       W'(s)=i[Q,W(s)] .
$$
确实，08 [刚性荷 (2)][charge] 逐因子给紧支磁字的推进导数。把两测试槽先取在固定普通能带内，对每个磁指数酉的有限乘积及其伴随，在这两个输入上都可用[磁字 (5)][word]的幂级数。该稿从真空带起算，换成固定起始带只在多项式权 $1+\sum |\Delta E_i|$ 内增加一个固定常数。对紧的 $s$ 区间使用时空 Gevrey 窗，搬运后各窗及其推进导数的常数统一。可先作实段积分，$Q$ 各次只落在两个外槽之一，不用对 $Q$ 作用后的向量作解析向量假设。由此得指数酉乘积的弱积分公式，继而以紧能带逼近平移光滑输入。支撑留余量时，面乘法在相应小菱形的磁指数酉生成代数内，见[磁场重构][magnet]及[楔稿][wedge]。有界强星逼近及支配收敛传递积分公式。$D_i$ 在此先取平移光滑，故可送到输入槽，并与 $Q$ 对易。由此只须以 $\|W(s)\|\le1$ 控制两项，得 (8)。在单侧型先按能量图定义时，所有这类对易都先在公共域使用。

## 尖角区域

在 $[-2a,2a]$ 内用一枚光滑窗把 $j$ 截至紧支，在 $[-3a/2,3a/2]$ 保持原值。以 $G$ 为该函数的 Cauchy 积分，符号取上边值减下边值等于 $j$。在 $|\Re w|\le a$ 两半平面及各自边界有
$$
              |G(w)|\le C q^{-\gamma_2}(1+\log q).
$$
确实以 $\Re w$ 为心在小对称段减去常数，段宽 $q^{-b_3-\gamma_2-1}$。差用导数、常数用显式积分，其余绝对积分。故 $F_0=f_\pm-G$ 在实段连续粘合，全纯。

取 $0<\theta<a/8$，再缩小亦无妨。考虑 $x=\Re w,\ t=|\Im w|$ 满足
$$
              |x|<a,\qquad t<\theta\min(1,2(a-|x|)/a)
$$
的开域。水平边已有 (4) 的小量。斜边的 $\exp(C n/t^2)$ 不能按普通竖边的平直密度求平均。用解析函数
$$
      R(w)=\frac{a^2}{(a-w)^2}+\frac{a^2}{(a+w)^2}.
$$
该域闭包去两端点后 $\Re R\ge c a^2/(a-|x|)^2$。因而用 $F_0(w)e^{-C_5(n/\theta^2)R(w)}$，取 $C_5$ 大固定，四条斜边只剩 $C q^{b_1}$，水平边仍为 $C q^{-\gamma_2}(1+\log q)$。每份固定磨光和有限分划下，(3) 在实轴有界，故新函数连续取零于两尖点。中心处四条斜边的调和测度不超过在 $|x|<a/2,\ t<\theta$ 矩形从竖边先退出的概率，至多 $C e^{-\pi a/(4\theta)}$。由两常数定理，先选 $\theta$ 使这一代价乘 $b_1+\gamma_2$ 小于 $\gamma_2/8$，还满足 (4) 所需的 $4\kappa\theta^2<\gamma/4$。再选 $c_0$ 使中心恢复因子 $e^{2C_5 n/\theta^2}$ 至多 $q^{\gamma_2/8}$，也满足 (4) 的各次限制。故 $|F_0(0)|\le C q^{-\gamma_2/2}$。

恢复 $G$、(4) 末行及 (7)，将原点第二槽的 $\mathcal J_{g_c}\Omega$ 换成 $z_c$。费用均已支付。最后在每个固定有限分划上撤去两份磨光及强星逼近，得 (2)，可取 $\gamma_1=\gamma_2/3$。

**范围。** 本页不处理 $P$ 与 $\mathcal C$ 没有相对余量的情况。对 $L^2$ 联合读数直接在 (6) 使用同一个 $\|\delta_g\|$ 也不充分。式 (2) 以全乘法单位球为结论。

[charge]: ../../20261211-ising-c4-08-even-spectrum/ward/charge.md
[word]: ../../20261211-ising-c4-08-even-spectrum/criterion.md
[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[magnet]: ../../20261211-ising-kac-fold/modular/energy.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
