# 高角频率谱底与单磁振子

ising-10（t17r）内部稿。固定题定模型的一枚实际切线 $X$。使用 05 的[单磁标架 (3)–(5)](../../20261211-ising-c4-05/boost/spin.md#真面角分解)、[稠密波 (4)](../../20261211-ising-c4-05/energy/packet.md)、[无截断角矩 (1)](../../20261211-ising-c4-05/energy/angle.md)及[径向导数 (5) 和无分母窗](../../20261211-ising-c4-05/energy/radial.md#延拓和求和)，07 的[最大位置型域](../../20261211-ising-c4-07-radial-comparison/review-heat/clock.md)和[单热波](heat.md)的候选输入。与 t16v [首态的角频率 (1)–(3)](../../20261211-tangent-uniqueness/shell/ground/angular.md)相接时，不假定该稿的本征条件。这里不需要先将整个真面算子的谱底解释为共形能量。

## 结论

写 $A$ 为物理正能量，$B_r=r A+r^{-1}\mathcal L_{|y|^2}$，$\mathcal L_f=D^* f D$ 用真面物理梯度。将 $B_r$ 限在翻号奇且水平转动角频率 $n$ 的扇区，其 Rayleigh 商下确界为 $\lambda_n(r)$。再要求试探向量属于**任意高度单磁点预测的闭线性张成**时，下确界写作 $\lambda_n^{\rm mag}(r)$。采用最大加权型域，$n\ge1$，角频率取正负均可，反射把两份问题互换。

取 $M$ 为内部质量，$\Lambda$ 为真实长度，$J$ 为单磁等距嵌入。则
$$
 \boxed{\begin{aligned}
    \lambda_n(r)&\le \lambda_n^{\rm mag}(r),\qquad
           \lambda_n^{\rm mag}(r)\ge 2n+1,\\
   \lim_{\epsilon\downarrow0}\limsup_{n\to\infty}
       \inf_{|s-1|<\epsilon}\big[\lambda_n^{\rm mag}(\sqrt n/s)-2n\big]
        &\le 1+\inf_{f\ne0}
           \frac{\|M Jf\|^2+\|\Lambda Jf\|^2}{\|f\|^2_{L^2(\rho_X)}}\\
        &\le 1+2\ell_X(1/2).
 \end{aligned}}                                                     \tag{1}
$$
下确界取固定的非零偶 Schwartz 质量波，$\ell_X$ 是[振子期望](slope.md#一枚热时)。最后一步只代 $f(m)=e^{-m^2/2}$。不声称第一行的下界对整个翻号奇扇区成立。

特别地，若 $K_X(r)=r^{-d}$，但 $X$ **非固定**，则有 $c_X>0$，对每一充分大的 $n$ 能取 $r_n/\sqrt n\to1$ 使
$$
             \boxed{\qquad
                   \lambda_n(r_n)\le\lambda_n^{\rm mag}(r_n)
                                      \le 2n+d-c_X .
                   \qquad}                                        \tag{2}
$$
确实此时 $\delta=(d-1)/2$，$u(1)=\delta$，热窗定标沿全轨道为常数。按[严格余项 (1)](heat.md#记号和结论)，
$$
           1+2\ell_X(1/2)=d-D(X)/h_X(1)<d .
$$
对 $\epsilon$ 取趋零列，按每一固定 $\epsilon$ 的上极限作对角选择即得 (2)。在 [10 同半径稿 (2)](../orbit/tangent.md#必然的幂及系数)的附加条件下，这给出相对于首态谱底加 $2n$ 的固定正差。相应半径可以随 $n$ 选择。

更一般地，若 C 失败，02 回归测度上正测度的一组实际切线有 (1) 中上极限严格小于 $1+2u_X(1)$，并可取共同正差。这里 $u_X(1)=-h_X'(1)/h_X(1)$。确实[有号反测 (4)](bridge.md#极限和必要反测)的证明在该组给出共同的 $D(X)>0$ 下界。故在每条实际切线上取得 $1+2u_X(1)$ 的相反下盖即足够。本文没有取得这个下盖。

## 单磁极坐标与下盖

水平动量改用极坐标 $p>0,\theta$。在单磁表示中向量为 $\psi=e^{in\theta}v(p,m)$，普通范数平方为
$$
      2\pi\int_0^\infty\!\!\int |v(p,m)|^2
                            \frac{p\,dp\,d\rho_X(m)}{\sqrt{p^2+m^2}} .
$$
此归一与 05 一致。所有这类有限范数磁波均在单磁预测的闭张成中，先用水平窗及各正高度的 $e^{-h\sqrt{p^2+m^2}}$，再用逐 $p$ 的 Laplace 唯一性。若在 $A$ 的半次图中，用谱截断及同样的全体性，真面梯度像的酉 Fourier 变换为
$$
               \Phi(p,\theta)=e^{in\theta}\mathcal R_\theta W_p v(p,\cdot) .
$$
$W_p$ 是到单点能量空间的等距映射，$\mathcal R_\theta=e^{i\theta\mathcal J}$ 为标记点处的转动。$W_p$ 的像在纵轴反射下为偶。按最大位置型域，$B_r$ 分子为
$$
          r\int\|\Phi\|^2 d^2p
              +r^{-1}\int\|\nabla\Phi\|^2 d^2p .
$$
这里 $d^2p=p\,dp\,d\theta$。对固定 $p$，内部角投影范数关于角频率零对称，故
$\int\|\partial_\theta\Phi\|^2d\theta\ge n^2\int\|\Phi\|^2d\theta$。对一般型域向量也成立，用有限角投影后单调收敛。于是
$$
       \int\left(r^2\|\Phi\|^2+\|\nabla\Phi\|^2\right)d^2p
                      \ge (2n+1)r\int\|\Phi\|^2\,dp\,d\theta .
$$
在径向展开 $\|\partial_p\Phi+(r-n/p)\Phi\|^2$，交叉项分部即得。因 $n>0$，$\int\|\Phi\|^2dp\,d\theta/p<\infty$，可先在避开零点及无穷远的环上作光滑截断，截断误差趋零。最后用 $p/\sqrt{p^2+m^2}\le1$ 得 (1) 第一行。

## 固定宽度的试探

在 05 的稠密类 $\mathscr F$ 中取实偶 $f$，$\int |f|^2 d\rho_X=1$。取实光滑紧支 $\chi$ 在实轴上满足 $\int \chi^2=1$。令
$$
       R=\sqrt n,\qquad r=R/s,\qquad v(p,m)=\chi(p-Rs)f(m) .
$$
$s$ 限在任一固定正紧段并取 $R$ 足够大，故所用支撑避开 $p=0$。设
$$
           a_f(p)=\|\partial_p W_p f\|^2,\qquad
           b_f(p)=\|\mathcal J W_p f\|^2/p^2 .
$$
由所引 05 角矩与径向稳定性，无分母的稠密窗有局部弱导数及局部二次角矩，且对每个固定光滑紧支 $\alpha\ge0$ 于正半轴，
$$
       \int\alpha(s)a_f(Rs)\,ds\to0,\qquad
       \int\alpha(s)b_f(Rs)\,ds\to
                       \|\Lambda J f\|^2\int\alpha(s)\,ds .         \tag{3}
$$
这也保证试探在 $B_r$ 的型域。径向导数的实交叉项消失，因为 $\|W_p f\|^2=1$，角导数的交叉项则因反射消失。

下式把 $2n$ 乘**实际范数平方**先扣去。记 $E=\sqrt{p^2+m^2}$，窗及其导数在 $p-Rs$ 取值。精确的差为
$$
 \begin{aligned}
  \frac{\langle\psi,B_r\psi\rangle-2n\|\psi\|^2}{2\pi}
       &=\int\chi^2 |f|^2\left[
             \frac{(rp-n)^2}{rp}+2n(1-p/E)\right]dp\,d\rho_X\\
       &\quad+\int\frac p r
                      \big[|\chi'|^2+\chi^2(a_f(p)+b_f(p))\big]dp .
 \end{aligned}                                                       \tag{4}
$$
令 $z=p-Rs$，则 $(rp-n)^2/(rp)\to z^2/s^2$，$2n(1-p/E)\to m^2/s^2$，$p/r\to s^2$。第二个量由 $C m^2$ 控制，其余初等项在窗支撑上一致，且 $\|\psi\|^2/(2\pi)\to1$ 一致。对 (3) 两项，先按 $p,z$ 积分再用 $s=(p-z)/R$。对紧支 $z$，平移的测试 $\alpha(\cdot-z/R)$ 在共同紧片上一致趋原测试，(3) 在稍大紧片有共同一次上盖。因此 (4) 除以实际范数后在 $s$ 上的弱极限密度为
$$
       s^2\int|\chi'|^2+s^{-2}\int z^2\chi^2
                       +s^{-2}\|MJ f\|^2+s^2\|\Lambda J f\|^2 .    \tag{5}
$$
这里只对固定平滑 $s$ 窗取弱极限，未在宽度一的单个动量带上替换角矩。

在 $|s-1|<\epsilon$ 内取光滑概率窗积分，谱底下确界至多为试探商的平均。先取 $n\to\infty$ 的上极限，再令 $\epsilon\downarrow0$。取 $\chi$ 逼近归一的 $e^{-z^2/2}$，(5) 前两项之和趋一。最后按 05 稠密窗取 $f$ 逼近任一偶 Schwartz 质量窗，由[长度图连续性](../../20261211-conformal-locality/light/scalar.md#Gaussian-的图上盖)及质量增长上盖，后两项通过。复窗的实虚部可分开取下确界。得 (1)。

## 在固定点的整份单磁谱

这里再用 t16y [正高度点 (5)](../../20261211-scale-rigidity/lacunary/pole.md)、t16v [最大域识别 (2)](../../20261211-tangent-uniqueness/harnack/rotation/radial.md)及 t16x [仿射法向通量 (1)](../../20261211-ising-kac-fold/generator/loss.md)。若 $X$ 有维数 $d/2$ 的尺度律，则在**全部单磁张成**上的谱底准确为
$$
                   \lambda_n^{\rm mag}(r)=2n+d
                       \qquad(r>0,\ n\ge0).                         \tag{6}
$$
此处 $n=0$ 的定义同前。以下给出从正高度点的推导，以免从一条本征向量直接推出谱底。

在固定点 $d\rho_X(m)$ 为 $m^{d-2}dm$ 的正常数倍。在 $p_1,p_2,m$ 坐标写
$$
     E=(p_1^2+p_2^2+m^2)^{1/2},\qquad
       \Delta_*=\partial_{p_1}^2+\partial_{p_2}^2+
                    \partial_m^2+(d-2)m^{-1}\partial_m .
$$
横动量方向如有相反约定，先反射相应坐标，使预测 $u_t^x$ 的波为 $\exp(i p\cdot x-tE)$。正高度点满足
$$
         \mathcal L_{|y-x|^2}u_t^x=d t u_t^x-t^2 A u_t^x .
$$
这个向量式可用于最大型域。按 t16v 的识别，截断位置权时物理通量的强极限可与任意最大域向量配对，型上的截断误差以带权 Cauchy 控制。展开中心平移项并代入刚体一次式 $J_i u_t^x=x_i A u_t^x+t\partial_{x_i}u_t^x$，得
$$
             B_r u_t^x=\frac E r(r^2-\Delta_*)u_t^x               \tag{7}
$$
作为单磁波等式。确实 $E\Delta_* E=d$，一阶交叉项为 $2it p\cdot x$。这里 $\partial_{x_i}$ 是磁点的水平位置导数。两侧可在 $t>0$、$x$ 任意固定时对 $t,x$ 取任意次强导数，因右侧可由指数尾逐次处理，左侧用自伴算子闭性。

在 $t=r,\ x=0$ 取上述导数，即得 (7) 作用于 $e^{-rE}$ 乘任意 $p_1,p_2,E$ 的多项式 $P$。若 $P$ 齐次次数为 $l$，则
$$
       B_r(e^{-rE}P)=e^{-rE}
                               [(d+2l)P-r^{-1} E\Delta_* P] .
$$
$E\Delta_*P$ 仍是这些变量的多项式，次数至多 $l-1$。这是由乘法法则、$\partial_{p_i}E=p_i/E$、$|\nabla E|^2=1$ 与 $E\Delta_*E=d$ 逐项得到。因此按次数截断及角频率 $n$ 取子空间得有限维不变空间，矩阵按次数三角化，所有特征值至少为 $d+2n$，$(p_1+i p_2)^n e^{-rE}$ 给等号。按水平角的符号也可取共轭。

这列有限维空间的并在单磁角频率子空间稠密。确实若与全部 $e^{-rE}P$ 正交，乘上 $e^{-rE}$ 后是一份有小正指数矩的有限复测度，关于 $(p_1,p_2,E)$ 的所有矩均为零。以 Fourier 唯一性及 $m\ge0$ 可还原，原向量为零。再按角频率投影即可。各有限维不变空间由 $B_r$ 的真本征向量张成，自伴性遂给该闭张成的谱下界，连同上面的等号证 (6)。

因此对每一条实际切线要求 (1) 的左侧极限至少为 $1+2u_X(1)$，在所引候选输入下与完整 C 等价。正向使用[回归反测](#结论)，反向用 C 所给唯一切线有尺度律并代入 (6)。此时 $u_X(1)=(d-1)/2$。总翻号奇扇区的相反下盖、或单磁扇区的该下盖仍待证。
