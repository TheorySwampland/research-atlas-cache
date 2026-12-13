# 两个分开的入射方向使吸收角函数越过非实端点

用[指定动量形状 (1)–(3)](production-shape.md)、[上壳延拓 (1)–(5)](production-angle.md)及[双腿约化 (2)](local-polar.md)的条件。记 $w=P^2/4$，$m=1$。令 $\lambda_*=\operatorname{arsinh}\sqrt{2/7}$，$b(w)=\gamma(U(w),w)$，故 $b(8)=2\lambda_*$。$J$ 是八旁的小开能段。以下先取一枚固定的角距 $0<\varphi_0<\pi/2$。则 $J$ 充分小时存在 $d>0$ 使
$$
 \boxed{\quad
     \sum_{j\in2\mathbb Z} I_{|j|}(w)\,e^{j(b(w)+\zeta)}
       \quad\text{在 }\quad
     |\operatorname{Re}\zeta|<d,\quad
         \operatorname{dist}(\operatorname{Im}\zeta,\pi\mathbb Z)>\varphi_0
            \quad\text{有 } L^1(J,dw)\text{ 值全纯延拓}.
                  \quad}
 \tag{1}
$$
原和先在实部严格负的小带内使用。延拓沿虚方向以 $i\pi$ 为周期，稍缩内域有共同范数上盖。对[高侧余项](cross-moment.md)的 $\mathcal E(w,b(w)+\zeta)$ 同样成立，因为[比较函数 (3)](cross-density.md)是两份实切口的 Cauchy 核，离开这两个方向分母有正距。$\operatorname{Im}\zeta$ 等于 $\pi/2$ 时在实角的中间方向，两份分母仍离零。

## 保留一个方向的四体投影

令 $\mathcal D=W_+-W_-$ 限在两枚最低壳，按[两粒子测度 (4)](vacuum-lsz.md)取酉坐标 $(P,\theta)$，角为静心系的方向，$\theta$ 与 $\theta+\pi$ 对称。用光滑紧支的 $g(P)$，在 $P_*=(4\sqrt2,0)$ 旁为一，支撑可取充分小。记
$$
         V_j=\mathcal D(g(P)e^{ij\theta}),\qquad
               V(z)=\sum_{j\in2\mathbb Z} e^{-ijz} V_j .
$$
对任一 $\delta>0$ 充分小，将总动量支撑缩小，$V$ 是 $|\operatorname{Im}z|<\lambda_*-\delta/2$ 中的实际 Hilbert 空间值全纯函数。确实由[真空带 (4)](vacuum-lsz.md)在更宽的严格内带有绝对范数收敛。

固定实 $\theta_0$，$n=(\cos\theta_0,\sin\theta_0)$。以 $Q_n$ 表[静心四体投影](production-shape.md)中将方向固定为 $n$、保留排序最小化的条件，即四动量中的空间部分各距 $(n,n,-n,-n)$ 的相应项小于 $\epsilon$，容许重排。只需该投影约化真实平移，可以不约化旋转。对每个固定 $\epsilon>0$，$g$ 支撑充分小时，
$$
               (1-Q_n)V(z)
                  \quad\text{全纯延拓到}\quad
                         |z-(\theta_0+i\lambda_*)|<r_0
 \tag{2}
$$
且有共同范数上盖。重要的是 $r_0$ 可先于 $\delta$ 固定，虽上盖本身可依赖所选 $g$。

说明 (2) 的两个细节。第一，[指定形状 (3)](production-shape.md)用到的两个实际动量球，原本就以纵轴的两个单位方向为中心。在 $\theta_0$ 附近一片固定小实角上，选球半径为 $\epsilon$ 的足够小倍数，再取总动量近 $P_*$，就全都在 $Q_n$ 内。故对 $\Psi\perp\operatorname{ran}Q_n$，在该实角片上[实时间估计](production-cut.md)和[角延拓](production-angle.md)原封成立，得到 $B_A$ 在所需复角片上的上盖。其它实角无需使用这个投影。

第二，这里要恢复的是**没有附加单壳振幅**的输入。取[生产证明](production.md#一枚有界的面源)的径向实源 $A=\sin(c M(f))$。其最低壳波函数 $a(p)$ 在实圆 $|p|=\sqrt7$ 附近实解析。事实上 $A\Omega$ 在种子空间有指数位置尾，由[正向局部性 (1)](boost-local.md)，故其锚 Fourier 向量实解析。配[实际磁相位的解析截面 (4)](merge.md#低奇壳的局部解析截面)即得所需实解析性，测度变更只乘常数。因旋转对称与实性，$a(p)=a_0(p\cdot p)$，在七旁 $a_0$ 为实解析且不为零。在 $K=0,w=8$ 时，复角片上两枚 $k_i$ 都有 $k_i\cdot k_i=7$，按**双线性**平方。故总动量在充分小的实片上，可以用同一 $a_0$ 在复角上除回 $a(k_1)\overline{a(-k_2)}$，第二项取实轴值的解析延拓。未要求 $a$ 在一般复动量大域全纯。

于是用[有界源约化 (2)](local-polar.md)，在实角片内测试任一光滑角函数，取酉换元后的有序波包，除以 $\sqrt2$ 及这两份振幅，作对称投影。实角分布恰给 $V(\theta)$ 的配对，因为按 $d\theta/(2\pi)$ 积分的偶数频率核即对称投影。右边为实角附近的解析函数及其上述延拓，按总动量测试有统一上盖，复角处 Jacobian 同样可取。对任一单位 $\Psi$ 在相应补空间得到这一上盖，即给实际 Hilbert 值的 (2)，可用 Cauchy 系数和 Riesz 表示。先有实角芽的相合，延拓只沿该角片，$g$ 的进一步缩小不影响盘半径。

## 混合求导

对任一有界可测 $a(P)$，模至多一，考虑
$$
       G(z_1,z_2)=\langle V(\overline{z_2}),
                             a(\mathbf Z)V(z_1)\rangle .
$$
在共同内带，由[旋转分解](angular.md#弹性算子与分片)及 $\mathcal D^*\mathcal D$ 的乘子，
$$
  \begin{aligned}
       G(z_1,z_2)&=G_0\big(i(z_2-z_1)\big),\\
       G_0(\lambda)&=\int dP\,|g(P)|^2 a(P)
                    \frac{2}{\sqrt w}
                       \sum_{j\in2\mathbb Z} I_{|j|}(w)e^{j\lambda}.
  \end{aligned}
 \tag{3}
$$
测度 $dP$ 在所选片内等价于 $dw\,d^2K$ 且密度光滑正。选两个实角 $\theta_1,\theta_2$ 之差离 $\pi\mathbb Z$ 至少 $\varphi_0$。可固定足够小的 $\epsilon$，使 $Q_{n_1}Q_{n_2}=0$。取
$$
           z_1^0=\theta_1+i(\lambda_*-\delta),\qquad
           z_2^0=\theta_2-i(\lambda_*-\delta).
$$
将 (3) 左边按 $1-Q_{n_1}$ 及 $Q_{n_1}$ 分成两项。第一项在第一变量有 (2) 的大盘，第二项在第二变量有大盘，因为 $Q_{n_1}=Q_{n_1}(1-Q_{n_2})$ 且两投影与 $a(\mathbf Z)$ 对易。于是在两项之一可取半径 $(r,\delta/4)$ 的闭双盘，另一项可取 $(\delta/4,r)$，$r>0$ 先固定，仅须 $\delta$ 小到两中心分别在 (2) 大盘内区。各自上盖允许依赖 $\delta$。

两项本身不必是差变量的函数，不能各自任意重新分配两个虚角。只在**中心取混合导数**，由 (3) 与 Cauchy 估计，
$$
   \begin{aligned}
       |G_0^{(2k)}(\lambda_0)|
         &=|\partial_1^k\partial_2^k G(z_1^0,z_2^0)|
                        \le C_\delta(k!)^2 (4/(r\delta))^k ,\\
       |G_0^{(2k+1)}(\lambda_0)|
                        &\le C'_\delta(k+1)!k! (4/(r\delta))^k,
                   \qquad \lambda_0=i(z_2^0-z_1^0).
   \end{aligned}
 \tag{4}
$$
故 Taylor 半径至少 $\sqrt{r\delta/4}$，$\delta$ 足够小时严格超过 $2\delta$，即穿过 $\operatorname{Re}\lambda=2\lambda_*$。这一步不使用一般多复变量包络定理。

## 还原能量的可积上盖

(4) 对单位 $a(P)$ 一致，因而同样控制 (3) 中被测的 $L^1(dP)$ 值 Taylor 系数。确实这些系数在起始盘由绝对收敛的角级数给出，$L^1$ 范数就是上述测试上确界。限制在 $g=1$ 的小片并对一枚固定小 $K$ 球积分，可除去严格正光滑的标量权，得到 $L^1(dw)$ 值延拓。对所需的虚部方向取有限覆盖，由共同内带的唯一性粘合。将 $w$ 段再缩小，使 $b(w)$ 靠近 $b(8)$，在各自较小盘中的 Taylor 系数乘 $(b(w)-b(8))$ 的各次幂即可作平移，按 $L^1$ 正常收敛。得 (1)。正余量可依赖 $\varphi_0$，没有给 $\varphi_0\downarrow0$ 的统一宽度。
