# 一波长的联合谱下界

接[分宽 (1)–(6)](aperture.md)及其全部候选前提，尤其是 t16v [磁预测的单梯度公式 (2)–(4)][one]、[旋转伸缩联合谱][joint]及 05 [有限质量截断 (3)、(6)][cut]。记 $R\ge1$，
$$
 g_X(r)=\sqrt{K_X(r)},\qquad h_X(R)=R^{-1/2}g_X(1/R),
 \qquad \delta_+=\beta-1/2,\quad\delta_-=\alpha-1/2,
$$
其中 $0<\delta_-\le\delta_+<1/4$。本页 $\mu$ 始终指单点能量向量的联合谱。

## 结论

若完整 C 失败，则对每个非空有界开区间 $S\Subset(0,\infty)$，有与 $R$ 无关的有限正回归测度片 $E$，使得对 $0<d<3/2$，
$$
 \boxed{\quad
   R\int_{j/R\in S}(1+|\lambda|)^{-2d}\,d\mu(j,\lambda)
                 \ \ge\ c_{S,d}\int_E h_X(R)^{-4}\,d\pi(X)
                 \ \gtrsim_{S,d}\ R^{-4\delta_+}.
       \quad}                                                       \tag{1}
$$
只要求 $R$ 充分大。由 t16v [角带首项 (2)][shell]，左式去权后有界。故对任意 $\sigma>4\delta_+/3$ 及 $c>0$，可将左式改成 $R\mu\{j/R\in S,|\lambda|\le cR^\sigma\}$，右式仍保留真实磁因子。此时只须 $2d\sigma>4\delta_+$。本页未给左式的小量上界。

证明中的三个窗都只有一波长宽。左磁窗还选取非零的水平动量下沿，先预测到一张留有余量的中间面，所得指数衰减可以积掉换面角，无需把倾角截断在常数倍波长。

## 一波长窗

取三段 $I<U<J$，右段稍增厚为 $J'$，要求某个 $0<a<1/10$ 满足
$$
        [1-a,1+a]\cdot(\overline{J'}-\overline U)\Subset S.
$$
用三个分离窗，记 $r=z_1-y_1$ 在极限中的距离，$\ell$ 为中点相对左端的位移。另记 $\ell_{\rm tr}=M^{-2}\Theta$ 为逆质量迹。选光滑实紧支的 $l,\chi,r_0$ 分别支在这三段，选一维 Schwartz 窗 $F,G,B$，其中 $\widehat G$ 光滑紧支于 $(1-a,1+a)$，$\widehat F$ 光滑紧支于严格负半轴，$B$ 光滑紧支。用双线性配对及 Fourier 反演号 $e^{ipx}$。置
$$
 \begin{aligned}
     g_R(x)&=\chi(x_1)G(Rx_2),\\
     P_R&=\xi_0(l(y_1)F(Ry_2))\,\xi_0(r_0(z_1)B(Rz_2)),\\
     f_R(t,x)&=R\psi(Rt)\chi(x_1)G_{Rt}(Rx_2),\qquad
       \widehat G_u(\omega)=\omega e^{u\omega}\widehat G(\omega),
       \quad \int\psi=1,\quad \psi\in C^\infty_c(1,2).
 \end{aligned}
$$
为使用固定分离矩形的输入，$G,G_u,F$ 缩放后均乘第二坐标上的固定光滑紧截断，零附近取一。下文在水平频率上用未截断者时，差在任意固定阶 Schwartz 半范数中为 $O_N(R^{-N})$。法向时间窗 $\psi$ 与 $u$ 的有界取值不影响此点。

设 $\theta_0>0$ 充分小且固定，$n_\theta=n\cos\theta+e_1\sin\theta$。对上述各窗可作选择，使某个有限正测度片 $E$ 上有
$$
 \begin{aligned}
   &\|P_R\|_2\le C R^{-2}h_X(R)^2,\\
   &\left|E_X[(Q_{X,n}-Q_{X,n_{\theta_0}})(f_R)P_R]\right|
                                      \ge c R^{-3}\qquad(X\in E).
 \end{aligned}                                                       \tag{2}
$$
第一式在每条实际切线上成立。单磁窗取绝对值后，任意固定 $p$ 次范数至多 $C_p R^{-1}h_X(R)$。确实二点在距离小于 $1/R$ 处用 $g_X(1/R)^2(Rr)^{-2\beta}$，大于 $1/R$ 处用 $C g_X(1/R)^2(Rr)^{-2\alpha}$。沿长轴积分在大端可和，小端两维可积，故方差上盖为 $C R^{-3}g_X(1/R)^2$。再用 Wick。对原时间的正概率小平均也一样。

证明第二式，按[线段式 (1)](../shellflux/segment.md)将两个短坐标乘 $R$，得到
$$
 \lim_{R\to\infty}2R^2 E_X[w_{I\cup J}(g_R)P_R]
  =\left\langle\Lambda_a(r,\ell),\
     \int l(y)\chi(y+\ell)r_0(y+r)dy\ \mathcal B(\ell/r)
                                              \right\rangle ,
$$
这里 $I\cup J$ 作为下标指增厚成的面矩形，
$$
 \mathcal B(w)=\iint F(v)B(z)G((1-w)v+wz)\,dv\,dz
  =\int\widehat G(\omega)\widehat F(-(1-w)\omega)
                  \widehat B(-w\omega)\frac{d\omega}{2\pi}.
$$
换元时原 $r\,de$ 与 $dy_2$ 分别给 $R^{-1}$，其余因子按[窄条式 (2)](../shellflux/strip.md)在紧内段各阶收敛。无界的缩放坐标由 Schwartz 窗支付。可选 $\widehat G$ 非负非零、$B$ 偶且足够窄、$\widehat F$ 在所需紧负频段为一，使 $\mathcal B$ 在所取份额区间严格正。于是用 t16v [固定角带 (3)][band]的选片及可数乘积测试，得到极限模有严格共同下界的正测度集。

在原法向用 $W=\chi_0(M)\ell_{\rm tr}$ 作 05 的固定质量截断。平滑余项对 $G_u(Rx_2)$ 的积分为任意逆幂，因为所有矩为零，截断外快降。谱乘子在 $p_2/R\in[1-a,1+a]$ 上满足
$$
 \left|\frac{p_2}R e^{u(p_2-A)/R}-\frac A R\right|
       \lesssim (p_1^2+m^2)/R^2,\qquad A=\sqrt{|p|^2+m^2}.
$$
故 $Q_n(f_R)$ 在所用配对中可换成 $R^{-1}AW(g_R)$，质量截断后的二次范数误差 $O(R^{-3})$ 由 $\|W(g_R)\|_2=O(R^{-1})$ 及同阶质量、第一坐标动量矩得到。再按 05 (3) 换为 $-R^{-1} w_{I\cup J}(g_R)$。终角两侧高度均有固定正下界，t16v [正高度核 (4)][kernel]光滑，沿第二坐标消矩得任意逆幂。缩到公共起始 $R$ 的有限正测度片，得 (2)。例如先用收敛和严格余量取可数有理 $R$，再由连续性补齐。
## 磁腿先在中间面预测

在斜坐标中沿用[分宽稿](aperture.md#三段梯度)的 $s,g_{\theta,s},w,J_g,V_s$。原时间先作正概率小平均，右预测保留空档，凡涉及 $\|V\|_{L^2(ds)}$ 均指在 $g_{\theta,s}$ 的时间支撑上、空档趋零时的上极限。记
$$
                 \tau=1+R\sin\theta,\qquad 0\le\theta\le\theta_0 .
$$
左磁片和全部 $s$ 的间隔至少 $c\tau/R$，右点若在未来，高度至多 $C\tau/R$，且 $s$ 的范围长至多 $C\tau/R$。在左片与全部 $s$ 之间插入一张面 $s_0$，与左片也留至少 $c'\tau/R$。左磁读数在 $s_0$ 的预测 $u_0$ 满足
$$
        \|u_0\|_p+\sup_s\|u_s\|_p
           \le C_{p,N} R^{-1}h_X(R)\tau^{-N}
           \qquad (2\le p<\infty).                                 \tag{3}
$$
去掉第二变量固定截断，原窗在 $e_2$ 方向的频谱支在 $|p_2|\ge cR$，转动不混合该坐标。先预测到离 $s_0$ 尚有 $c''\tau/R$ 余量的面，其二次范数由原变量控制，且预测与沿 $e_2$ 的平移交织。再用 $A\ge |P_2|$ 使二次范数多 $e^{-c'''\tau}$。截断差用 Wick 和快降。以原变量的高矩插值即得 (3)，也适用于原时间小平均。

由 Markov 性，$s$ 上的左预测可将原变量换成 $s_0$ 上的 $u_0$。故 t16v 单梯度稿的预测鞅估计仍可用在 $u_0$ 乘原右磁读数上。这一步只用在 $s_0$ 时已知的变量，可先截成有界变量再取极限。所得为
$$
        \|V\|_{L^2(ds)}\le C_N R^{-2} h_X(R)^2\tau^{-N}.             \tag{4}
$$
这里原右读数保留在整个概率空间，含已在 $s$ 之前的部分。具体对已知的左槽 $U$，右槽为 $B_*$ 时，$s\ge s_0$ 的鞅是 $U E[B_*\mid\mathcal F_s]$，梯度平方的上盖正由它的增量给出。用 $\|u_0 B_*\|_2\le\|u_0\|_4\|B_*\|_4$ 即可。

令 $W_0=\{w_1\in J',\ |w_2|\le C_0\}$，$C_0>1$ 固定。任取 $0<\kappa<\min(1/2,3/2-d)$，则
$$
 \begin{aligned}
  \|\mathbf1_{W_0}(1+R|w_2|)^d V\|_{L^2(ds)}
        &\lesssim_N R^{-2}h_X(R)^2\tau^{-N},\\
  \|\mathbf1_{W_0^c}(1+|w|) V\|_{L^2(ds)}
        &\lesssim_N R^{-2}h_X(R)^2\tau^{-N}R^{-3/2+\kappa}.
 \end{aligned}                                                       \tag{5}
$$
第一式在 $R|w_2|\le C\tau$ 直接用 (4)。其余按到各右点投影的距离 $l$ 分环，取 $l\gtrsim\tau/R$。单梯度稿 (4) 证明中的两份环界，保留点磁壳因子 $g_X(t)$，插值为
$$
   \|Z_{l,t}\|_q\lesssim_\kappa g_X(t)t^{3/2-\kappa}l^{-2+\kappa}
          \lesssim_\kappa h_X(R)R^{-1+\kappa}
                                   \tau^{3/2}l^{-2+\kappa}
$$
对某 $q>2$，$0<t\le C\tau/R$。对 $l\le1$ 固定 $w$ 后可用的右点面积至多 $Cl/R$，全部右点面积至多 $C/R$。先在右点积分用 Cauchy 后交换积分得 $\sqrt l/R$，再用 (3) 配 $1/2=1/p+1/q$，并乘 $\sqrt{C\tau/R}$。得到每环的无权 $L^2(ds)$ 范数至多
$$
             C_N R^{-2}h_X(R)^2\tau^{-N}(Rl)^{-3/2+\kappa}.
$$
$1+R|w_2|\lesssim Rl$，故可和。对 $l\ge1$ 直接以 $1/R$ 代 $\sqrt l/R$，再付一次位置权仍可和。第二式只用 $l$ 有固定正下界的环。可事先缩小 $\theta_0$ 使这些环都远于点高固定倍数，保留 $J'$ 的增厚余量。

## 从位置权到伸缩频率

记 $D_g=\mathcal D_X g$。对 $g=g_{\theta,s}$ 或 $x_1g_{\theta,s}$，令
$$
                     B_R=\int_{j/R\in S}
                                   (1+|\lambda|)^{-2d}\,d\mu(j,\lambda).
$$
有
$$
 \begin{aligned}
    \|D_g\|_{L^2(ds\,d\pi)}&\le C\sqrt R,\\
    \|\mathbf1_{W_0}(1+R|w_2|)^{-d}D_g\|_{L^2(ds\,d\pi)}
          &\le C(1+\tau)^C\sqrt{R B_R}+O_N(R^{-N})
                          \qquad(\tau\le R^{1/8}).
 \end{aligned}                                                       \tag{6}
$$
第一式用 $\int ds\,\|g\|_2^2\le C$ 和一阶面导数的同类界 $CR$。第二式可撤去 $G_u$ 的固定截断，并在 $|p_1|\le2R^{1/3}$ 作平滑截断，误差任意逆幂。对 $j/R\notin S$ 按固定角带稿 (5) 固定 $\rho=|p|$ 沿 $p_1$ 分部，$p_2/R$ 已在 $[1-a,1+a]$，故相位导数有 $c(1+|j|/R)$ 下界。具体可先对第二坐标作 Fourier 变换，此时无 $x_2$ 积分，振幅在 $p_2/R$ 上光滑，保留 $x_1$ 积分在外即可。每阶至少省 $R^{-1/3}$，$\lambda\log\rho$ 不动。这部分仍为任意逆幂。

对留下的 $j/R\in S$，放开 $w_1$ 作 Plancherel，令 $\omega=p_2/R$，$v=Rw_2$。关于 $\omega$ 的反演相位为
$$
         v\omega-j\arctan(p_1/(R\omega))
                         +\tfrac\lambda2\log(p_1^2+R^2\omega^2).
$$
若 $|\lambda|\ge C_S(1+|p_1|)$，在 $|v|\le c|\lambda|$ 时导数绝对值 $\gtrsim|\lambda|$，任意正阶导数为 $O_k(|\lambda|)$，可任意分部。在 $|v|>c|\lambda|$ 时位置权已给所需因子，用 Plancherel。若 $|\lambda|\le C_S(1+|p_1|)$，直接丢掉位置权，至多多付 $C(1+|p_1|)^d$。为明确范数，去掉乘子中的 $R^{1/2}$ 后，振幅是
$$
        (p_1^2/R^2+\omega^2)^{1/4}\widehat g(p_1,R\omega)
$$
乘第一坐标截断。在 $ds\,dp_1\,R\,d\omega$ 的二次范数中，它的任意固定阶 $\omega$ 导数及 $p_1$ 多项式权都只付 $C(1+\tau)^C$。确实 $\omega$ 导数对应 $Rx_2$ 权，第一坐标导数作用于 $\psi(Rt)$ 及 $G_{Rt}$ 的参数只多 $R\sin\theta$。故每对 $j,\lambda$ 的范数至多
$C\sqrt R(1+\tau)^C(1+|\lambda|)^{-d}$，其中分部区的 $v$ 区间长度由多做两次分部支付。取谱平方积分得 (6)。

## 合并

以 $h_X(R)^{-2}$ 乘 (2) 后取 $L^2(E,d\pi)$，按单梯度公式及 (4)–(6)，在 $\tau>R^{1/8}$ 全用无频带的上盖。在其余部分对 $W_0$ 用相反的两份权，对补集把 $w_1$ 权给磁梯度，得
$$
 c R^{-3}\left(\int_E h_X(R)^{-4}\,d\pi\right)^{1/2}
       \le C R^{-3}\big(\sqrt{R B_R}+R^{-1+\kappa}\big)+O_N(R^{-N}).
$$
这里 $d\theta\lesssim d\tau/R$，(3)–(5) 的任意逆幂足以积分。可先作光滑时间平均并在各切线上去空档，取上极限和 Fatou 如[分宽稿](aperture.md#合并)。因 $2\delta_+<1/2$，补集代价可吸收，得到 (1)。

[one]: ../../20261211-tangent-uniqueness/field/wedge/transverse.md
[joint]: ../../20261211-tangent-uniqueness/field/wedge/mellin.md
[cut]: ../../20261211-ising-c4-05/globe/frequency.md
[shell]: ../../20261211-tangent-uniqueness/field/wedge/shell.md
[band]: ../../20261211-tangent-uniqueness/field/wedge/band.md
[kernel]: ../../20261211-tangent-uniqueness/field/wedge/magnetic.md
