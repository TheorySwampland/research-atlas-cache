# 窄角响应逃到高角频时的对数上界

见[本目录的结论范围](README.md)及[随尺度变化的相位校正](carrier.md)。本页只估计未作相位校正的远角频。

采用 07 的[窄角读数 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md)与[角频尾 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/massless/angle.md)的候选输入。极限的反向限制另用该端[普通角投影消失 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/massless/vanish.md)。使用同一条实际切线 $X$ 为源，$X_\delta=\sigma_{\log\delta}X$ 为目标。端点 $\delta\downarrow0$ 不是先在一份已知的尺度协变场中作变换。下文只需增广网的楔对偶、局域循环性、应力能量界及所引光线公式。若前件只在翻号偶空间中已知，以下取同一扇区。

## 结论

取未来零向量 $d=(1,1,0)/\sqrt2$，$n_0=(1,-1,0)/\sqrt2$，横向单位向量 $e$。坐标写为 $x=u d+v n_0+y e$，$a=P\cdot d$，$b=P\cdot n_0$，$k=-P\cdot e$。记 $W_\delta$ 为 07 的相似换元与推进的合成，从源到目标使
$$
            (a,b,k)\mapsto(\delta^2 a,b,\delta k),\qquad
            (u,v,y)\mapsto(\delta^{-2}u,v,\delta^{-1}y).
$$
取 $n_\theta=(1,\cos\theta,\sin\theta)/\sqrt2$ 和一份紧角片，其上 $d\cdot n_\theta$ 有严格正下界。$\eta$ 为此片内光滑紧支角窗，$g$ 为横向 Schwartz 窗。给定源 $\psi$ 在固定有界物理能带，定义
$$
      Z_\delta(\theta)=\delta^{-1/2}\eta(\theta)
                             H_{n_\theta,g} W_\delta\psi .
$$
角片外补零，$\widehat Z_\delta$ 指实轴上的酉 Fourier 变换。则任取 $\gamma>1$，
$$
 \boxed{\quad
     \int_{|\ell|\ge(\log(1/\delta))^\gamma}
                   \|\widehat Z_\delta(\ell)\|^2\,d\ell
                    \longrightarrow0 .\quad}                       \tag{1}
$$
特别若该源和横窗在[窄角读数 (2)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md#单点重复读数)右端给出非零值，则按[普通角投影消失](../../20261211-ising-c4-07-radial-comparison/massless/vanish.md)，对任意固定 $L$，区间
$$
                L<|\ell|<(\log(1/\delta))^\gamma
$$
仍须保留全部极限质量。此推论只需将普通角消去用于每一个固定 $\ell$ 的测试，再对有界区间支配收敛。使用 $n(t)$ 坐标时先取光滑换元和有界的光向倍率，角坐标对应的横轴只改动光向分量，不改整条光线读数。若 $g$ 随角在 Schwartz 拓扑连续，可用固定窗有限和一致逼近。

## 固定形状的近似

记 $D$ 为实验室能量。每一枚 $\psi$ 的
$$
             \|\eta H_{n_\theta,g} W_\delta\psi\|_{L^2_\theta}
                         \le C\sqrt\delta\,\|g\|_2\|(1+D)^2\psi\|
                                                                       \tag{2}
$$
一致于 $\delta\le1$。确实在源 $D\le L,\ L\ge1$ 的情况下，目标上的 $b_\theta=P\cdot n_\theta$ 至多为 $C L$，而 $k_\theta=-P\cdot e_\theta$ 在固定 $b_\theta$ 下只占宽 $C\delta L$ 的段。这里 $e_\theta=(0,-\sin\theta,\cos\theta)$。用 $k_\theta-c_\theta b_\theta$ 即得，$c_\theta=(-d\cdot e_\theta)/(d\cdot n_\theta)$。按窄角稿的横频上确界，费用为 $C\sqrt\delta L^{3/2}$，再作源端能带的二幂求和即得 (2)。真空项为零，无需 $b$ 有正下限。

可以先将 $\eta$ 及 $g$ 的横向 Fourier 窗取为紧支 Gevrey $\sigma$，其中 $1<\sigma<\gamma$，并让横频离零且只有一种符号。用 (2) 和一致角窗逼近、横频二次逼近恢复原窗。选一枚小尺度的实法向近似单位 $h$，其 Fourier 变换也为 Gevrey $\sigma$ 紧支，$h$ 本身允许为 Schwartz。令
$$
    A_\theta=\eta(\theta)\int h(s)e^{is a_\theta}
                         H_{n_\theta,g}e^{-is a_\theta}\,ds,
              \qquad a_\theta=P\cdot\bar n_\theta ,
$$
其中 $\bar n_\theta$ 是相反空间方向的未来零向量。可用 $\delta^{-1/2} A_\theta W_\delta\psi$ 一致逼近 $Z_\delta$。输入位移去掉时，$a_\theta$ 在原输入共同有界能带上有界，不改变窄带，故误差至多 $C|s|$。输出位移用[窄角读数 (1)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md#一次密度与法向能量)中 $A_n=a_\theta-c_\theta k_\theta+c_\theta^2 b_\theta/2$ 的半阶上盖。由前向谱 $a_\theta\le C(A_n+b_\theta)$，$b_\theta$ 带保持，故误差至多 $C\sqrt{|s|}$。如有需要先对源取 $b$ 离零的截断，由 (2) 解除。固定近似后，(2) 对 $A_\theta$ 仍成立，常数多乘 $\|h\|_1$，因为平移前后谱支撑及范数不变。

## 角频局域化

取紧支 Gevrey $\sigma$ 窗 $\chi$，其支撑在正或负的紧带内，分别选到在 $[1,2]$ 或 $[-2,-1]$ 上恒一。考察
$$
             B_{\theta,R}=\chi(-i\partial_\theta/R)A_\theta,
                        \qquad R\ge1 .
$$
按[角频尾 (2)](../../20261211-ising-c4-07-radial-comparison/massless/angle.md#使用的光线公式)，$B_{\theta,R}=T(F_{\theta,R})$，转移在固定的紧类空片内，故 $B_{\theta,R}\Omega=0$。允许有限个片的并。忽略固定常数，时空窗为
$$
  F_{\theta,R}(x)=R\int
       e^{i\{Rr(\theta-\phi)+(\lambda n_\phi+q e_\phi)\cdot x\}}
         \chi(r)\eta(\phi) n_\phi^{\otimes2}
                   h_\sharp(\lambda)g_\sharp(q)\,dr\,d\phi\,d\lambda\,dq .
                                                                    \tag{3}
$$
$h_\sharp,g_\sharp$ 表前述两 Fourier 窗，允许按约定反号。所有参数均在固定紧集，$r,q$ 各自离零且各有固定符号。相位关于 $\lambda,q,\phi$ 的三份导数为
$$
        n_\phi\cdot x,\qquad e_\phi\cdot x,\qquad
                -Rr+(\lambda n'_\phi+q e'_\phi)\cdot x .
$$
它们同时为零时 $x=v_\phi n_\phi$，$q v_\phi/\sqrt2=Rr$。记 $\Sigma_R$ 为这样得到的点的紧集。特别
$$
        |v_\phi|\asymp R,\qquad
        \varsigma v_\phi>0,\qquad\varsigma=\operatorname{sgn}(r/q).
$$
三份导数关于 $x$ 的线性部分的逆矩阵一致有界，因 $q$ 离零。故其向量模至少为 $c\,\operatorname{dist}(x,\Sigma_R)$，这里用欧氏距离。

记 $s_R=\min(R,\delta^{-2})$。取支在 $\operatorname{dist}(x,\Sigma_R)\le\epsilon s_R$、在距离 $\le\epsilon s_R/2$ 恒一的光滑截断 $\omega_R$，$\epsilon>0$ 稍后固定。可将一个略小邻域的指标作半径 $\epsilon s_R/10$ 的卷积，各固定阶导数上盖独立于 $R,\delta$。对每个固定 Schwartz 半范数 $p$ 及任意固定 $m$，在 $1\le R\le\delta^{-3}$ 有
$$
 \begin{aligned}
  p\big((1-\omega_R)F_{\theta,R}\big)
   &\le C_p(1+|\theta|)^{-m}\,
       R^{C_p}\exp(-c_p R^{1/\sigma}) &&(R\le\delta^{-2}),\\
   &\le C_p(1+|\theta|)^{-m}\,
       R^{C_p}\exp(-c_p\delta^{-1/\sigma})
                                  &&(\delta^{-2}\le R\le\delta^{-3}).
 \end{aligned}                                                       \tag{4}
$$

核对 Gevrey 估计。$|x|\le C_0 R$ 时，相位的各阶导数从一阶起至多为 $C^{j+1}j! R$，这里只对 $\lambda,q,\phi$ 微分。记 $\Gamma$ 为三导数的向量。非零截断误差处 $|\Gamma|\ge c_\epsilon s_R$。分部算子用系数 $\Gamma_j/(i|\Gamma|^2)$。在固定实参数周围半径 $c s_R/R$ 的复邻域中，把分母换成 $\sum\Gamma_j^2$，以相对扰动小于 $1/2$ 使分母离零。故系数的 $l$ 阶导数上盖为
$$
                  C^{l+1}l!\,s_R^{-1}(R/s_R)^l .
$$
分部 $n$ 次所得模至多为 $C^{n+1}(n!)^\sigma(R/s_R^2)^n$ 乘固定多项式权。具体每次添一枚系数和一枚导数，最后各因子总导数次数为 $n$，给定分配次数的项数至多相应多项式系数乘 $3^n$。各阶乘与该系数相消后还剩 $n!$ 和原窗导数的至多 $(n!)^{\sigma-1}$，次数分配只有指数多个。优化 $n$ 得 $\exp[-c(s_R^2/R)^{1/\sigma}]$。当 $R\ge\delta^{-2}$ 而 $R\le\delta^{-3}$，$s_R^2/R\ge\delta^{-1}$。当 $|x|>C_0R$，$C_0$ 充分大，$\Gamma$ 的下盖可改为 $c|x|$，原导数界中 $R$ 改为 $|x|$。同法得到 $\exp(-c|x|^{1/\sigma})$。固定阶时空导数只添固定 Gevrey 因子。$|\theta|$ 大时可预先对 $r$ 积分分部 $m$ 次，出现 $(R(\theta-\phi))^{-m}$，此因子的 $\phi$ 导数仍满足统一的解析界。由此得 (4)。

## 一侧源及类空分离

只为估计符号 $\varsigma$ 的这一批角频，选源端局域有界元 $C$，在一枚紧菱形中 Poincaré 光滑，且支撑内所有点的 $u$ 满足 $\varsigma u\ge c_0>0$。这些元的真空波在 $\operatorname{Dom}(1+D)^2$ 图中复张成稠密。确实先在稍小菱形用循环性，再以固定小支撑平移卷积进入图域，最后送卷积趋于单位。可先对每个算子作更小的 Poincaré 磨光。$C$ 在目标中的搬运记为 $C_\delta$。其任一支撑点为
$$
                  x_\delta=\delta^{-2}u d+v n_0+\delta^{-1}y e
$$
且 $u,v,y$ 有固定上盖。对任意 $v_\phi n_\phi\in\Sigma_R$，
$$
        (v_\phi n_\phi-x_\delta)^2
          =x_\delta^2-2v_\phi n_\phi\cdot x_\delta
          \le C\delta^{-2}-c R\delta^{-2}.
$$
因为 $d\cdot n_\phi$ 有正下界，$\varsigma u\ge c_0$，而 $x_\delta^2=O(\delta^{-2})$。当 $R$ 充分大、$\delta$ 充分小时，若 $v_\phi n_\phi$ 在欧氏距离上改动 $\epsilon s_R$，平方差的变化至多 $C\epsilon s_R(R+\delta^{-2})\le C'\epsilon R\delta^{-2}$。故可固定 $\epsilon$ 使 $\omega_R F_{\theta,R}$ 与 $C_\delta$ 全体类空。

由应力的从属性、局域性和 $B_{\theta,R}\Omega=0$，
$$
 \begin{aligned}
  B_{\theta,R} C_\delta\Omega
     &=T((1-\omega_R)F_{\theta,R}) C_\delta\Omega
             - C_\delta T((1-\omega_R)F_{\theta,R})\Omega .
 \end{aligned}                                                       \tag{5}
$$
按 08 的[实时间应力能量界 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/operator.md)，右侧受 (4) 的固定半范数控制。$C_\delta\Omega=W_\delta C\Omega$ 的任意固定能量图范数一致有界，因为两个正动量中只缩小了 $a$。这里必须用转移完全类空的 **整份** $B_{\theta,R}$ 杀掉真空，截断后的应力本身无需有这项性质。

## 求和与换回原源

取 $R$ 遍历二幂带，起点与 $(\log(1/\delta))^\gamma$ 可比，终点与 $\delta^{-3}$ 可比。按 (4)–(5)，$m$ 充分大，在 $d\theta$ 中积分平方后除以 $\delta$，总和仍趋零，因为 $\gamma/\sigma>1$。因此此角频范围的整份 Fourier 投影作用在 $\delta^{-1/2} A_\theta W_\delta C\Omega$ 上趋零。严格说可取终点的最后一个二幂 $R\le\delta^{-3}$，覆盖到 $2R$。

对每个符号单独用 $C\Omega$ 的有限和逼近固定 $\psi$。原整份 Fourier 投影是收缩，故用 (2) 对该累计范围只付**一次**源逼近误差，不能逐带相加这份误差。于是得到原源的同一结论。两个角频方向可用不同的紧局域逼近，因为最终估计的是两个确定的正交投影。

在 $R>\delta^{-3}$ 的二幂带直接对原有界能带源用[角频尾 (1)](../../20261211-ising-c4-07-radial-comparison/massless/angle.md)，除以 $\delta$ 后平方和至多
$$
                C_\epsilon\delta^{-1}(\delta^{-3})^{-1/2+\epsilon}
                       \longrightarrow0\qquad (0<\epsilon<1/6).
$$
最后恢复法向窗、横频窗及角窗，得 (1)。这份上盖不排除发散得比任意给定对数正幂都慢的角频，也未从普通角压缩推回原始角平方范数。
