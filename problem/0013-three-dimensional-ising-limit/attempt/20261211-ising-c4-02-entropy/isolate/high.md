# 零向迹在大输出质量上的全重数上盖

ising-02（t17d），Lacia。沿用[标量接触 (1)–(4)](contact.md)、[两种时间支撑 (1)–(6)](sided.md)的三维临界 Ising 模型、单切线及全部候选前提。再用 07 [整面探测器 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/metric/detector.md)、[窄窗 (5)](../../20261211-ising-c4-07-radial-comparison/metric/narrow.md)，所读 Git blob 为 75562e09、af1cd298。应力迹插入处用[小壳 (1)](shell.md)的强度。末节使用本端[高能壳 (2)](../pencil/annulus.md)，Git blob 为 ad507f90。下列估计不需实际磁质量测度有密度。

## 结果

令 $U(z)=\mathcal U_\Theta(z)$ 为[单磁输入 (2)](../front/magnetic.md)的整份零向迹，$z>0$ 固定第二槽虚度，$H=M^2,\ \mathbf x=J1$。保留标量接触稿的 $c_X$，定义
$$
        V_X(z)=(1+H)^{-3/2}(U(z)-c_X\mathbf x).
$$
对任一正紧段 $I$、任一固定 $\epsilon>0$，在 $\Omega_X=\sup_s e^{-\rho|s|}A(\sigma_sX)$ 中取 $\rho>0$ 充分小，得
$$
 \boxed{\qquad
   \left(\int_I\|\mathbf1_{\{R\le M\le2R\}}V_X(z)\|^2 dz\right)^{1/2}
                          \le C_\epsilon\,\Omega_X R^{1/2+\epsilon},
                      \qquad R\ge2 .
       \qquad}                                                      \tag{1}
$$
左边保留各个自旋的全部重数。高能壳稿的上盖在此处是 $C_\epsilon R^{-2/3+\epsilon}$，因此
$$
 \boxed{\qquad
   \sup_{z\in I}\|\partial_z^j V_X(z)\|
                          \le C_{\epsilon,j}\,\Omega_X^{4/7-\epsilon},
                            \qquad j=0,1,2,\ldots .
       \qquad}                                                      \tag{2}
$$
这里只在正质量上读。若按全部非真空空间读取，使用单磁输入及范数稿的零质量排除。$\epsilon$ 始终可取充分小。

## 大动量下的坐标

取 $K=R^2$。令 $k=(|\mathbf k|,\mathbf k)=\lambda n$，$n=(1,\mathbf e)/\sqrt2$，$\mathbf e$ 为单位方向。输出 $p$ 用该轴的 $b,v$ 坐标，限制到 $1\le b\le2,\ |v|\le1$。在所需 $M,z$ 带内，
$$
             |\mathbf k|\asymp K,\qquad
         p-k\in\mathcal L,\qquad
                 p^0\le C K ,
$$
其中 $\mathcal L$ 是固定严格类空紧集。事实上 $2b\lambda=M^2+z$，而 $p-k$ 的三个适配分量为 $b,v,(v^2-z)/(2b)$。记 $P(\mathbf k)$ 为此处输出限制，亦可只保留 $p-k\in\mathcal L,\ p^0\le CK$。按标量接触稿 (4) 后的换元，空间积分 $d^2\mathbf k$ 乘输出测度给 $dz\,d\vartheta\,db\,dv$ 乘 $\lambda/(4b^2)$ 及内部质量测度，在所需窗上该系数与 $K$ 可比。因此只须证
$$
 \left(\int_{|\mathbf k|\asymp K}
       \|P(\mathbf k)(\mathcal U_\Theta(k)-c_X\mathbf x)\|^2
                                        d^2\mathbf k\right)^{1/2}
                           \le C_\epsilon\,\Omega_X K^{9/4+\epsilon}.
                                                                    \tag{3}
$$
因为转换为 (1) 再乘 $K^{-1/2}R^{-3}=K^{-2}$，并可预先减小 $\epsilon$。本节以下 $\mathbf x$ 在能带上为物理磁点真空波。

## 先切除时间原点

以 $D_\Theta(t,y)$ 表应力迹与原点磁场的真空交换子。取实光滑阶跃 $\rho_-$，远过去为一，远未来为零，在 $[-1,1]$ 外已是常数。将 $\mathcal U_\Theta(k)-c_X\mathbf x$ 分为 $-i\rho_-(Kt)D_\Theta$ 的 Fourier 变换与紧支余项的变换。因果支撑保证余项在半径 $O(1/K)$ 内。余项对 (3) 左边的贡献至多
$$
                         C\Omega_X K^{1+\beta+\rho}.
                                                                    \tag{4}
$$
核对常数如下。以 $1/K$ 为物理单位，在 $X'=\sigma_{-\log K}X$ 上用固定尺度的阶跃，输出能带成为固定带，$k/K$ 在固定紧集。标量接触稿 (3) 后的温和分布上盖及全交换子的上盖给紧分布变换至多 $C\Omega_{X'}\le C K^\rho\Omega_X$。此处使用物理校准随单位换算的协变性，零次接触的唯一性见单磁输入稿。换回单位时迹的三次倍率与体积抵消，磁点倍率为 $g_X(1/K)\le C K^\beta$。

接触常数也可统一换回 $c_X$。对 $1/2\le l\le1$，由标量接触稿 (1) 在两枚切线上同取固定正虚度带与足够大的输出质量上界，得
$$
               |c_{\sigma_{\log l}X}-c_X|\le C\Omega_X.
$$
具体而言，两个零向迹和两份 $\mathbf x$ 同乘相同磁波换元因子，质量与虚度分别改变固定倍率及其平方；变换后把两份窗口都包含在原来的稍大固定窗。相减后 $\mathbf x$ 在该质量带的范数有共同正下界。沿二倍换元求和给 $|c_{X'}-c_X|\le C_\rho K^\rho\Omega_X$。故换算确给 (4)，其中二维空间频率积分开方只多一个 $K$。

剩余的阶跃核以 $\Delta=\omega-|\mathbf k|$ 为频差。取一枚固定充分小的光滑窗，在零附近为一。窗内的 Cauchy 极点只见反序 $X(0)\Theta(t,y)\Omega$，按标量接触稿 (4) 的实边值，系数是 $u^{-1}$ 乘固定光滑窗加共同光滑紧窗，$u=E_m-|\mathbf k|$。这里阶跃尺度虽为 $1/K$，其常数奇性不变，光滑余项的固定阶半范数均一致。由两种时间支撑稿 (1)，整份近极项在 (3) 左边的费用为 $C_\epsilon\Omega_X K^{7/4+\beta/2+\epsilon}$，已够。下文只需处理阶跃的其余部分。

## 频差分段与空间截断

在 $|\Delta|$ 上用二幂段 $T\ge1$，$T=1$ 包括从固定小正数起的一段。每段的时间乘子在 $\omega$ 上为
$$
         T^{-1} h_{T,K}\big((\omega-|\mathbf k|)/T\big)
$$
其中 $h_{T,K}$ 在固定离零紧段光滑，任意固定阶半范数有 $C_N(1+T/K)^{-N}$ 上盖。确实对阶跃先求导再除频差。与**整个**交换子配对时，可在空间加上 $\chi_t(y)$，在 $|y|\le |t|$ 的邻域为一，支在 $|y|\le C(1+|t|)$。选它在 $|t|\le1$ 与 $t$ 无关。然后再拆开两个次序。

因此施于实时间迹槽的时空测试，在转移变量 $\omega,\mathbf q$ 上主要为
$$
        T^{-1} h_{T,K}\big((\omega-|\mathbf k|)/T\big)
                                    \widehat\chi_0(\mathbf q-\mathbf k).
                                                                    \tag{5}
$$
傅里叶号取使转移 $\omega,\mathbf q$ 在载频附近。对 $\chi_t-\chi_0$ 的余项，频率平移回零后任一固定 Schwartz 半范数均为 $O_n(T^{-n})$，因原逆时间窗在 $|t|\ge1$ 的固定阶导数及多项式权有同样快降。故只须处理 (5) 及一枚以 $\omega-|\mathbf k|,\mathbf q-\mathbf k$ 为变量的共同 Schwartz 余窗；后者同样按时间差分段，每段费用额外有 $T$ 的任意幂快降，且允许 $T=1$ 的窗含零。各式也允许 $\omega,\mathbf q$ 联合光滑测试而非乘积，以下仅用分段后的半范数。

把 $|\mathbf q-\mathbf k|$ 再分为 $J_0\ge1$ 的二幂段，第一段含零。该字母仅表空间频宽。代价有 $J_0$ 的任意逆幂。$J_0\ge c_0 K$ 的部分可以全部按粗界支付，$c_0>0$ 固定充分小。确实测试能量转移至多 $C(K+T)$，中间能量也至多此量级，故小壳稿 (1)、磁点型以及测试逆变换一次范数给 $C\Omega_X$ 乘 $K+T+J_0$ 的固定幂。$J_0^{-n}$ 与 $(1+T/K)^{-n}$ 取任意大幂即可。余下 $J_0<c_0K$，以下略去共同快降，可在每个上盖前补任意固定次 $J_0^{-1}$ 和 $(1+T/K)^{-1}$，允许消耗有限个较高阶半范数。

## 窄横窗的算子费用

记 $A=8\max(K,T),\ B=T,\ S=\sqrt{AB}$。选空间第一轴沿 $\mathbf k$。以下以不带 $1/\sqrt2$ 的光坐标作倍率换元，
$$
      (p^0+p_\parallel,\ p^0-p_\parallel,\ p_\perp)
                \longmapsto
       ((p^0+p_\parallel)/A,\ (p^0-p_\parallel)/B,\ p_\perp/S).
                                                                    \tag{6}
$$
对应切线为 $\sigma_{-\log S}X$，再作 Lorentz 推进。标量迹点的物理倍率为 $S^3$，磁点倍率至多 $C S^\beta$。在新单位的固定能带之间，若一个频率测试 $W$ 支在固定离原点的紧集，对迹和磁场分别有
$$
 \begin{split}
     \|\Theta(W)\|_{\rm band}
        &\le C\Omega_X S^\rho
                    \int \|\check W_t(s,\cdot)\|_{L^2_{\mathbf q}}\,ds,\\
     \|X(W)\|_{\rm band}
        &\le C\int \|\check W_t(s,\cdot)\|_{L^2_{\mathbf q}}\,ds .
 \end{split}                                                        \tag{7}
$$
这里 $W$ 写成新单位的频率测试，$\check W_t$ 表只对时间频率作逆变换，尚未乘回点的物理倍率。证明按 07 窄窗稿 (5)。每个非零动量附近可取某个时间方向使该转移或伴随严格降能，取固定有限光滑分割，分割乘子只按固定常数改变右边的一次与二次混合范数。以每块稍大的固定窗作探测器，应用整面探测器和空间 Plancherel，时间平移不改能量图费用。迹探测器的常数按小壳稿 (1) 改进。具体在新切线的所有能带上，两次局部迹作用的图界均各有一份 $\Omega_{\sigma_{-\log S}X}\le S^\rho\Omega_X$，因此类空交换子上盖有其平方。能带归纳只经过固定步数，开方得 (7) 第一式。各乘子在转移上按算子型作用，换元相当于在原频率测试中代回物理动量，没有额外的体积倍率。

## 迹作用在磁中间态上

在 $\Theta(t,y)X(0)\Omega$ 这一序，磁中间态动量 $p_i$ 只读
$$
                  |\mathbf p_i|\le C J_0,\qquad E_i\le C T .
$$
$T$ 大于固定常数时还有 $E_i\gtrsim T$，故非空的空间段有 $J_0\lesssim T$。两端在 (6) 的新单位下均在固定能带。磁点真空波在原输入限制上的范数至多
$$
                         C J_0 T^{\beta-1}.                          \tag{8}
$$
对大的 $T$，用 $d^2\mathbf p_i\,d\rho_X(m)/E_i$，因 $m\lesssim T$，总质量至多 $C T^{2\beta-1}$，平方量另付 $C J_0^2/T$。有界 $T$ 用磁真空波的固定带上盖。

(5) 转至新单位后，转移在固定离零紧集。确实 $|\mathbf q|\asymp K$，若 $T\lesssim K$ 用这个空间下界，若 $T$ 远大于 $K$ 则 $|\omega|\asymp T$。紧性由 $J_0\lesssim T$ 和各坐标范围给出。令 $\omega',q'_\parallel,q'_\perp$ 为新频率。代回原坐标有
$$
            q_\parallel=\tfrac12(A-B)\omega'
                                +\tfrac12(A+B)q'_\parallel,\qquad
                    q_\perp=S q'_\perp .
$$
因此固定新空间频率时，$\omega'$ 支撑长度至多 $C J_0/A$，$n$ 次导数至多 $C_n T^{-1} A^n$。对新时间频率分部，得时间逆变换受
$$
            C_n T^{-1}\frac{J_0}A(1+|s|/A)^{-n}
$$
上盖。$q'_\parallel$ 位于固定紧段，$|q'_\perp|\lesssim J_0/S$。故 (7) 右边的积分至多 $C T^{-1}S^{-1/2}$ 乘 $J_0$ 的固定幂。这里 $A$ 特取不小于 $8B$ 以保留时间导数方向，横向的半阶来自空间二次积分。

乘回 $S^3$ 和 (8)，此序在每个 $\mathbf k$ 上得到
$$
              C\Omega_X S^{5/2+\rho}T^{\beta-2}
$$
乘 $J_0$ 的固定幂。$T\le K$ 时即 $C\Omega_X K^{5/4+\rho/2} T^{\beta-3/4+\rho/2}$。取 $\rho$ 足够小使 $\beta-3/4+\rho/2<0$，故可求和。$T>K$ 时用 $(1+T/K)^{-n}$ 即可。在所有空间段和时间段求和后，逐个 $\mathbf k$ 的费用至多 $C\Omega_X K^{5/4+\rho/2}$。

## 磁点作用在迹中间态上

在反序 $X(0)\Theta(t,y)\Omega$ 中，迹的真空波由 (5) 直接给出，空间频率离 $\mathbf k$ 至多 $C J_0$，能量和 $|\mathbf k|$ 之差至多 $C T$。先取 $T\ge C_1 J_0$，$C_1$ 为足够大的固定常数。真空谱迫使这个能量差为正且与 $T$ 可比。因而中间能量与 $A$ 可比，质量至多 $C S$，施加磁点前后在 (6) 的单位下仍是固定能带。由小壳上盖给出的迹真空质量谱
$\rho_0([a,2a])\le C\Omega_X^2 a\max(a,a^{-1})^{2\rho}$，这一份真空波在物理单位的范数至多
$$
             C\Omega_X J_0 A^{-1/2}S^{5/2+\rho}T^{-1}.
$$
这里空间频率积分给 $C J_0^2$，能量分母为 $O(1/A)$，迹极化平方多出四次质量，测试自身为 $O(1/T)$。

磁点转移的时间分量为负且大小与 $T$ 可比，空间分量至多 $C J_0$。因此新单位中至少 $p^0-p_\parallel$ 那一分量严格为负，横向宽度至多 $C J_0/S$。可以给磁点转移加一份在该紧范围内为一的光滑窗，横向用 $S q'_\perp/J_0$ 的固定窗，另两方向用固定窗，且仍离开原点。这样的窗在 (7) 中只付 $C(J_0/S)^{1/2}$。乘回磁点倍率，得到逐个 $\mathbf k$ 的费用至多
$$
             C\Omega_X A^{-1/2}S^{2+\beta+\rho}T^{-1}
$$
乘 $J_0$ 的固定幂。$T\le K$ 时是 $C\Omega_X K^{(1+\beta+\rho)/2} T^{(\beta+\rho)/2}$，$T>K$ 时仍有任意幂的相对快降。求和后至多 $C\Omega_X K^{1/2+\beta+\rho}$。

若 $T<C_1J_0$，中间能量与 $K$ 可比，因为空间动量仍在大环带且 $J_0<c_0K$。质量至多 $C\sqrt{KJ_0}$。同样的真空上盖给 $C\Omega_X K^{3/4+\rho/2}$ 乘 $J_0$ 的固定幂；磁点的两端作 $A\asymp K,\ B\asymp J_0$ 的换元，只用原点磁场型的上盖，至多付 $C(K J_0)^{\beta/2}$。$T$ 段数至多 $C(1+\log J_0)$，仍由空间快降吸收。故这一序的总费用也至多 $C\Omega_X K^{5/4+\epsilon}$，因为 $\beta<3/4$，$\rho$ 可取充分小。此处允许 $T=1$ 时的光滑余窗包含零频差。

两序的平滑部分在 $d^2\mathbf k$ 下作二次积分，范数再乘 $C K$。与 (4) 和近极上盖相加，得 (3)，从而证明 (1)。

## 传到全质量

由高能壳稿 (2)，任意 $d<2/3$、任意固定 $j\ge0$，
$$
       \sup_{z\in I}
            \|\mathbf1_{\{R\le M\le2R\}}\partial_z^j V_X(z)\|
                                        \le C_{I,j,d}R^{-d}.
$$
事实上 $V_X(z)$ 中含 $\kappa JR_z$ 的系数在无穷端至多为 $C(1+M)$，其余磁质量项用谱累积界即可。用 (1) 和这条上盖取小，作 $\Omega_X^\alpha$ 次插值，即只对 (1) 的上盖取次幂 $\alpha$，另一上盖取次幂 $1-\alpha$。若
$$
                  \alpha(1/2+\epsilon)<(1-\alpha)d ,
$$
则各质量壳按逆幂可和。低段用标量接触稿 (1)。先取 $d$ 充分接近 $2/3$，再取 (1) 中的 $\epsilon$ 充分小，因而任意 $\alpha<4/7$ 给出
$$
                  \|V_X\|_{L^2(I)}\le C_\alpha\Omega_X^\alpha .
$$
在稍大紧段取此式，以全部固定阶导数的共同上盖作消矩插值，与标量接触稿 (2) 同理即得 (2)。$\rho$ 可随目标指数预先减小，不随切线变化。

本页没有证明 $c_X$ 等于[回归平方稿 (1)](../front/balance.md)中的 $\delta_X(1)+1/2$，也没有由小量本身取得刚性。需要接回归时还要区分固定转移以外的标量接触及近固定切线上的线性响应。
