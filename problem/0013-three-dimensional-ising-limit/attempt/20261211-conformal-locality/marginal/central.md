# 质心窄窗与同一概率的远端

Lacia。取三维临界最近邻自由态的一枚实际磁切线 $X$，单位距二点归一。采用 02 [有界磁点近似 (2)–(7)](../../20261211-ising-c4-02-entropy/pencil/tally.md)、[两个楔窗 (2)–(5)](../../20261211-ising-c4-02-entropy/pencil/aperture.md)、[预解式的参数恢复](../../20261211-ising-c4-02-entropy/pencil/magnetic.md#消去参数平均和矩条件)、[角零点 (1)](../../20261211-ising-c4-02-entropy/front/angular.md)、[磁质量图 (2)](../../20261211-ising-c4-02-entropy/front/variance.md)及 07 的[乘子二重对易子](rotation.md#所用输入)在[奇扇区的版本](../midpoint/direction.md#转动的支撑性质)。所引上游均为候选。下面只用单磁预解波测试位置，不需要无原子假设。

## 读数

$J$ 为磁嵌入，$m$ 为磁质量变量，$M$ 为全空间正质量，$S$ 为静止自旋，$\mathcal J=MS$，$D=\sqrt{1+M^2}$。写 $R_z(m)=(m^2+z)^{-1}$，$z$ 属于固定正紧段，$j$ 是固定正整数。记
$$
     u=J R_z^j,\qquad P_t=\mu(\mathbf1_{[-t,t]}),\qquad
                       B=\mu(\min(1,x^2)).
$$
$x$ 是减去质心的横位置，$P_t$ 为概率乘子，通常不是投影。对每个 $0<\lambda<1$ 有
$$
   \boxed{\qquad
         \langle u,P_t B^2 u\rangle\le C_{\lambda,j} t^\lambda,
                               \qquad 0<t\le1 .
         \qquad}                                                     \tag{1}
$$
常数可对 $X$ 一致。特别对任意 $r>0$，若只保留 $\mu(\{|x|>r\})\ge r$ 的位置谱，质心窄窗内样本概率有同一幂。这里用的是同一份条件位置概率上的三次取样。若全部质量都聚到质心，(1) 本身不能给出同样的未加权估计。

## 保留固定频窗的转动图

令 $g_0$ 为实偶 Schwartz 函数，Fourier 密度光滑非负、支在充分靠近零但避开零的两枚紧段，$g_0(0)=1$。取 $g=1-g_0$，$G=\mu(g)$。则
$$
       c\min(1,x^2)\le g(x)\le C\min(1,x^2).
$$
这由零点 Taylor、非单点连续 Fourier 权和无穷远极限得出。频段可依赖 $z$ 所在紧区间。以下证明
$$
       \boxed{\quad
           \|D^{-r}\mathcal J G u\|\le C_{r,j},
                                  \qquad 1/2<r<1 .
           \quad}                                                    \tag{2}
$$

先取 $A,T\ge1$ 为二幂，在 $1+M^2\in[A,2A)$、$1+|\mathcal J|\in[T,2T)$ 取谱投影 $E_{A,T}$。对任意 $\epsilon>0$ 有
$$
    \|E_{A,T}\mu(g_0)u\|
       \le C_{\epsilon,j} (AT)^\epsilon A^{-3/4}\min(1,A/T).
                                                                    \tag{3}
$$
关键在于不对 $\mu(x^2)$ 的各远横环直接求和，而保留一份固定带限窗。

先以 $J f_\omega$ 代 $u$，$f_\omega(m)=\int\omega(c)R_c(m)\,dc$。$\omega$ 支在共同的正紧段，头 $h$ 个矩全消，$h$ 依赖精度。令 $L\ge1$，把剖面 $g_0$ 也换成 $g_0(x/L)$。在有界磁点近似稿 (2) 中以 $\epsilon$ 取代任意小损失，在两个楔窗稿 (5) 的外带上剥去外变量，得到对任一环带剖面 $p_R=R^2 p(x/R)$ 的低频截断 $\widetilde p_R$，
$$
 \left\|E_{A,T}\mu(\widetilde p_R)J f_\omega\right\|_{L^2(dt)}
      \le C_\epsilon (ART)^\epsilon A^{-3/4}
                            \min(1,AR/T)\|\omega\|_{C^k}.             \tag{4}
$$
此处 $R=1$ 可取中心片，$t$ 为有限轨道中心参数。$p$ 在相同支撑上变化时只需共同的固定阶导数上盖，见该稿 (5)–(7) 对真空波和阶跃的估计。也可在支撑稍大盒内对 $p$ 作 Fourier 展开，振荡后的固定环窗只给固定幂的半范数费用。

取一份中心窗和 $R\ge2$ 的二幂环窗分割一。将 $g_0(x/L)$ 按此分割，每份都为 $R^{-2}p_R$，因为在环带上 $p(y)$ 只多乘 $g_0(Ry/L)$，由 Schwartz 性所有固定阶导数对 $L,R$ 一致。选共同低频截断在全部 $g_0(x/L)$ 的频带上为一，因而加总截断后的各片仍恢复 $g_0(x/L)$。例如固定 $L$ 后先在 Schwartz 拓扑求和。用
$$
    \sum_{R=1,2,4,\ldots} R^{-2+\epsilon}\min(1,AR/T)
                               \le C_\epsilon\min(1,A/T)
$$
于 $0<\epsilon<1$ 即得 (3) 的此版本。

从有限轨道窗回到 $X$，取 $X_t=\sigma_t X$，$0<t<1$。在 $\omega_t(c)=\omega(e^{-2t}c)$ 的同时将剖面用 $g_0(e^t x/L)$。可一开始把频段取得足够小，使在 $t$ 的固定稍大区间内仍适用同一低频截断。各环归一后，对 $t$ 取任意固定阶导数仍有共同上盖。先将两个参数族乘固定中心平台分别展开 Fourier 级数，(4) 对各项可绝对相加。按[单磁预解窗 (7)–(8)](../../20261211-ising-c4-02-entropy/pencil/magnetic.md#剥去外变量)换元，$M_t=e^t M$、$\mathcal J_t=e^t\mathcal J$，谱段只需固定倍放宽，即得逐切线式，仍对所有 $L\ge1$ 一致。

现在保持 $g_0$ 不变，撤去 $\omega$ 的矩数要求。用[补偿稿](../../20261211-ising-c4-02-entropy/pencil/magnetic.md#消去参数平均和矩条件)中的 $\Theta_z$ 及高阶近似单位，先对 $J\partial_z^{j-1}(R_z-f_{\Theta_z})$ 用 (3)。具体地，近似单位宽 $(2AT)^{-\eta}$，(4) 的损失先取 $\epsilon/2$，再选 $\eta$ 充分小吸收固定阶半范数。底空间误差可取 $(2AT)^{-3}$，只需在选 $\eta$ 后增大近似单位的矩阶数，因为 $J R_z$ 在正紧段的每个固定阶参数导数均有共同范数上盖。误差小于 (3) 的尺度。

补偿差 $\partial_z^{j-1}(f_{\Theta_z^{(i)}}-f_{\Theta_z^{(i+1)}})$ 取 $L=2^i$。搬到 $X^{[L]}=\sigma_{-\log L}X$ 后，输入变为满足矩条件的 $J f_\omega$ 乘至多 $C L^{-2j+\delta_+}$，$\delta_+=\beta-1/2<1/4$，剖面正为 $g_0(x/L)$。新谱带可用有限份倍率
$$
      A'=\max(1,A/L^2),\qquad T'=\max(1,T/L)
$$
的带覆盖。对 $L\le\sqrt A$，$(A')^{-3/4}\le L^{3/2} A^{-3/4}$，且 $A'/T'\le A/T$，故补偿和收敛。对 $L>\sqrt A$，有 $A'=1$、$\min(1,1/T')\le\min(1,A/T)\max(1,L/A)$。于是这一段总成本在去掉 $(AT)^\epsilon\min(1,A/T)$ 后至多
$$
           C\sum_{L>\sqrt A} L^{-2+\delta_+}\max(1,L/A)
                          \le C A^{-1+\delta_+/2}\le C A^{-3/4}.
$$
末个补偿尾本身在底空间趋零。由 $\partial_z^{j-1}R_z=(-1)^{j-1}(j-1)!R_z^j$ 得 (3)。

当 $T>A^2$ 且 $T$ 足够大，另有
$$
           \|E_{A,T}\mu(g_0)u\|\le C_j e^{-c T/A^{3/2}} .
$$
事实上[角零点除法](rotation.md#乘子波的自旋图)在固定非零频带上、正紧的 $\sqrt z$ 段附近，使每份被除因子的模至多 $1-c/A$，且 $|S|\ge cT/\sqrt A$。先作有限质量、自旋截断，除法后的范数上盖与截断无关，按 $z$ 用 Cauchy 后积分 $g_0$ 的 Fourier 密度即可。因为 $\mathcal J u=0$，只需对 $T\le A^2$ 用 (3) 乘 $A^{-r/2}T$ 求和。每个 $A$ 费用至多 $C(AT)^\epsilon A^{1/4-r/2}$ 乘一个对数，其中 $(AT)^\epsilon\le A^{3\epsilon}$。选 $\epsilon$ 充分小即得 (2)。

## 小窗导数和二重对易子

取一份偶实光滑窗 $\varphi$，$0\le\varphi\le1$，在 $[-1,1]$ 为一，支于 $[-2,2]$。令 $H>4$ 为待固定的常数。取 $f_t$ 为奇实光滑紧窗，满足
$$
   |f_t|\le C t,\qquad
   f_t'(x)\ge\mathbf1_{[-t,t]}(x)-\frac C H\mathbf1_{[-CHt,CHt]}(x),
   \qquad |f_t'|\le C\mathbf1_{[-CHt,CHt]} .
                                                                    \tag{5}
$$
常数 $C$ 不依赖 $H$。另要求 $f_t$ 在 $[-CHt,CHt]$ 外为零，且有[转动图 (2)](rotation.md#乘子波的自旋图)所需的固定多个消矩。先对 $\int_0^x\varphi(v/t)dv$ 乘 $\varphi(x/(Ht))$。在变量 $x/(Ht)$ 上，除以 $t$ 后的各矩一致有界。在 $2<|x|/(Ht)<4$ 用固定奇窗的线性组合补奇次矩，系数一致有界，由 Vandermonde 矩阵的可逆性可取。故 (5) 成立。

写 $F_t=\mu(f_t)$、$Y_t=F_t G$。用 $\mathcal B$ 表[转动稿 (1)](rotation.md#所用输入)的乘子二次式，$Y_t$ 的导数按乘积法则。有
$$
      \langle u,\{G\mathcal B(f_t,g)+F_t\mathcal B(g,g)\}u\rangle
                 = 2\Re\langle Y_t u,\mathcal J G u\rangle .
                                                                    \tag{6}
$$
两槽按 $D,D^{-1}$ 图对偶读。确实 $\mathcal J u=0$，且 $F_tu,Gu$ 在共同图 $\operatorname{Dom}D\cap\operatorname{Dom}(D^{-1}\mathcal J)$，故[乘子链式 (3)](rotation.md#乘子波的自旋图)将双对易子用于 $Y_t,G$ 后两项相加即得。为使用紧支版本，可将 $g_0$ 先在大区间截断，再以固定远窗补足所需消矩。因 $g_0$ 的 Fourier 支撑离零，原各矩均零，修正与截尾都是 Schwartz 拓扑下的小量。按该稿 (2) 的多项式代价，含足够消矩的误差在 $D^{-1}\mathcal J$ 图中也趋零。$\mu(1)=1$ 的项可直接在恒等式中加入，$\mathcal B(1,f)=0$。固定 $H,t$ 时其余乘子在 $D$ 图按一阶导数和上确界逼近即可。

记 $T(t)=\langle u,P_tG^2 u\rangle$。因 $g(0)=0$，且 $|g|,|g'|,|x g'|$ 有界，(5) 给
$$
    \mathcal B(f_t,g)=\mu(f_t')G+O_H(t),\qquad
                      F_t\mathcal B(g,g)=O(t)
$$
于乘子范数。另一方面
$$
 \begin{aligned}
     \|Y_t u\|&\le Ct\sqrt{T(CHt)},\\
     \|D Y_t u\|^2&\le C(T(CHt)+t^2).
 \end{aligned}                                                       \tag{7}
$$
第一式用 $|F_t|\le Ct P_{CHt}$。第二式中的质量型导数平方不超过
$2G^2\mu(|f_t'|^2)+2F_t^2\mu(|g'|^2)$，由 (5) 得所需上盖。余下是 $\Re\langle (M^2+z)u,Y_t^2 u\rangle$。$j>1$ 时直接用普通范数，$j=1$ 时因 $Y_t^2$ 在单点零位置的概率上为零，由[质量图的源消去](../../20261211-ising-c4-02-entropy/front/variance.md#磁波的质量图恒等式)该项恰为零。$D^2$ 与 $M^2+z$ 的常数差由第一式吸收。

由 (2)、(6)、(7) 和谱插值，
$$
     T(t)\le \frac C H T(CHt)+C_H t
                             +C_H t^{1-r}\sqrt{T(CHt)+t^2}.
$$
选 $1/2<r<1-\lambda/2$。将末项含 $T$ 的部分用 Young 不等式再付 $H^{-1}T(CHt)$，余项为 $O_H(t^\lambda)$，于是
$$
            T(t)\le \frac{C+1}{H} T(CHt)+C_{H,\lambda}t^\lambda .
$$
取 $H$ 充分大，使 $(C+1)(CH)^\lambda/H<1$，在 $0<t\le1$ 上迭代，最后一项用 $T(s)\le C$。这证明 (1)。

## 高频平均

令 $\psi$ 为实偶 Schwartz 函数，$A_K=\mu(\cos Kx)$。由 (1) 直接得到
$$
   \left\|G\int_{\mathbb R}\psi(p) A_{Kp}u\,dp\right\|
                         \le C_{\psi,\lambda}K^{-\lambda/2},
                                    \qquad K\ge1 .                 \tag{8}
$$
确实对 $\mu$ 用概率 Cauchy 后只剩 $\langle u,G^2\mu(|\widehat\psi(Kx)|^2)u\rangle$，按 $|x|\le1/K$ 和二幂环求和即可。这里未将频率积分与平方范数交换。乘子 $G$ 去掉后一份核可能专门取到整团靠近质心的概率，故 (8) 仍未给出无权的高频幂率。
