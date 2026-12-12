# 远隔真实反向谱的变差上盖

固定[二维坐标稿][chart]的实际磁切线 $X$ 与体窗 $f,g$，令 $g_R$ 为 $g$ 沿第一轴平移 $R$，$K_X(R)$ 为该轴二点，$\tau=\sqrt{K_X(R)}$。除坐标稿条件外还用[两团酉块 (1)–(3)][scatter]、[严格次二次增长 (5)][growth]。以下均按条件使用。记 $A_f=\int f,A_g=\int g$。则
$$
   \boxed{\quad
      \int_0^\infty
        \frac{|d\rho_{X;f,g_R}(u)-(A_f+u A_g)\,du|}{(1+u)^3}
                     \ \le\ C_{X,f,g}\,\tau\log(e/\tau)
                  \qquad(R\text{ 充分大}).
         \quad}                                                       \tag{1}
$$
证明对[坐标稿 (3)][chart]的两项平方可去对数，交叉项保留一份对数。全律选择所需的[两场差小量][profile]尚未得到。

## 酉块的路径长度

先给一般估计。$U$ 是[坐标稿][chart]的酉矩阵，$U^0$ 是独立版本。给定开上半圆内的固定闭角段 $I$，另取稍大且仍在该半圆内的角段 $I_+$。假设
$$
      \|U_{12}\|_2+\|U_{21}\|_2\le\tau_0,\qquad
      \|U_{jj}-U^0_{jj}\|_2\le\epsilon \quad(j=1,2).
                                                                    \tag{2}
$$
算子下标 $2$ 表 Hilbert–Schmidt 范数。设 $0<\tau_0,\epsilon<1/2$ 且 $\epsilon$ 足够小。令 $n\ge1$ 为 $U^0_{11}$ 在 $I_+$ 内的特征值数加一，按重数计。该角段上只有有限个。置 $\ell=\tau_0\sqrt n+n\epsilon$。

**引理。** 若 $\ell$ 足够小，存在开集 $H$ 及一条在 $I$ 上连续且分段光滑的酉矩阵路径 $\widehat S$，使
$$
 \boxed{\begin{aligned}
       |H\cap I|&\le C\ell,\qquad \widehat S=S\quad(I\setminus H),\\
       \operatorname{Var}_2(\widehat S;I)
               +\sup_I\|\widehat S-U^0_{22}\|_2&\le C\ell,\\
       \int_{I\setminus H}\|R(e^{it})U_{12}\|\,dt
                        &\le C\tau_0\sqrt n\,\log(e/\tau_0)
                                + C n\epsilon .
 \end{aligned}}                                                       \tag{3}
$$
这里 $R(z)=(z-U_{11})^{-1}$，$S(t)=U_{22}+U_{21}R(e^{it})U_{12}$，变差按 Hilbert–Schmidt 距离计算。常数可依 $I,I_+$。

写 $P_j$ 为 $U^0_{11}$ 在 $I_+$ 内的各不同特征角 $t_j$ 的正交投影，定
$$
      a_j=\|P_j U_{12}\|_2+\|U_{21}P_j\|_2,\qquad
      H=\bigcup_j\big(t_j-C_*(a_j+\epsilon),\ t_j+C_*(a_j+\epsilon)\big).
$$
$\sum a_j^2\le 2\tau_0^2$，故总长度至多 $C\ell$。取 $C_*$ 充分大。在 $I\setminus H$ 对 $z=e^{it}$，令 $R_0=(z-U^0_{11})^{-1}$，$\Delta=U_{11}-U^0_{11}$。则 $\|\Delta\|\|R_0\|\le1/2$。设
$$
       h(t)^2=\tau_0^2+\sum_j a_j^2/|t-t_j|^2 .
$$
圆周距离与角距离可比，未列谱与 $I$ 有正距，故
$$
 \begin{aligned}
        \|R U_{12}\|_2+\|U_{21}R\|_2&\le C h(t),\\
        \|S'(t)\|_2&\le C h(t)^2,\\
        \|S(t)-U_{22}-U_{21}R_0 U_{12}\|_2&\le C\epsilon h(t)^2 .
 \end{aligned}                                                       \tag{4}
$$
第一行对 $R_0$ 直接按正交和，换到 $R$ 只需 Neumann 级数。第二行求导，第三行用 $R-R_0=R_0\Delta R$。另外 $\|S-U_{22}\|_2\le C\tau_0 h(t)$。

有 $\int_{I\setminus H} h(t)^2dt\le C(\tau_0^2+\sum a_j)\le C\ell$，于是洞外路径长度已满足 (3)。为估计一次幂积分，可用
$$
  \int_{I\setminus H} h(t)\,dt\le
          C\tau_0+C\sum_{a_j>0} a_j\log(e/a_j)
     \le C\tau_0\sqrt n\,\log(e/\tau_0).
$$
最后用凹性及 $\tau_0\sqrt n\le\ell\le1$，从而 $\log n\le 2\log(1/\tau_0)$。

还要支付每个洞两端的距离。记 $\mathcal E$ 为完全在 $I$ 内的洞分量的端点表，每个分量长度至少 $2C_*\epsilon$，故任一长 $\epsilon$ 的区间内至多有两个这样的端点。对每个 $j$，端点均在 $|t-t_j|\ge C_*(a_j+\epsilon)$，按长 $\epsilon$ 的区间求和有
$$
        \sum_{t\in\mathcal E}\epsilon h(t)^2
               \le C\left(\tau_0^2+\sum_j\frac{a_j^2}{a_j+\epsilon}\right)
               \le C\ell .
$$
由 (4) 第三行，只须估计 $U_{21}R_0 U_{12}$ 的跨洞端点差之和。远离 $I$ 的谱给一条导数至多 $C\tau_0^2$ 的路径。第 $j$ 个局部谱项为 $U_{21}P_j U_{12}/(e^{it}-e^{it_j})$，分子范数至多 $a_j^2$。在包含 $t_j$ 的洞外，所有跨洞差之和由积分导数上盖，至多 $C a_j^2/(a_j+\epsilon)$。包含 $t_j$ 的洞直接比两端值也是同一上盖。对 $j$ 求和得所需费用。

把每个内洞的两端 $W_1,W_2$ 以最短角相连。具体把 $W_1^* W_2$ 的特征角取为 $[-\pi,\pi]$ 中的实数后线性插值，路径长度至多 $(\pi/2)\|W_1-W_2\|_2$，因 $\operatorname{Arg}$ 在此对一的差受弦长的 $\pi/2$ 倍控制。触及 $I$ 边缘的洞按另一端值常延拓。$\ell$ 充分小时洞外有一点 $h(t)^2\le C\ell$，从该点到 $U^0_{22}$ 的距离至多 $\epsilon+C\tau_0\sqrt\ell$。加上总路径长度得 (3)。

## 对角两项的变差

在[坐标稿 (2)][chart]中令 $\theta_1=t,\theta_2=w$。取支持在固定开角段内的光滑函数 $\chi(t,w)$，允许在共同有界 $C^1$ 范数下变化，角段闭包取前节 $I$。固定 $b>0$，对任意 $|\phi|\le1$ 的光滑测试，令
$$
         F(t,w)=\chi(t,w)\phi(b\tan(t/2)/\tan(w/2)).
$$
固定 $t$ 后，按 $w\mapsto e^{-iw}$ 将 $F$ 看作圆周函数，段外为零。置 $P(t,w)=\int_{\inf I}^t F(a,w)\,da$。则
$$
       \|P(t,\cdot)\|_\infty+\operatorname{Lip}(P(t,\cdot))\le C .    \tag{5}
$$
常数不依赖 $b$ 及 $\phi$ 的导数。确实在积分内把作用于 $\phi$ 的 $\partial_w$ 换为 $-(\sin a/\sin w)\partial_a$ 再分部，端点与剩余项均有统一上盖。

对任意两枚恒等加紧的酉矩阵 $V,W$，有
$$
          \|P(t,V)-P(t,W)\|_2\le C\|V-W\|_2 .                       \tag{6}
$$
在 $V,W$ 的两套特征基之间取矩阵元，分别等于同一基变换矩阵元乘函数差或特征值差，逐项平方即可。若 $\widehat S$ 是 (3) 的路径，则
$$
    \left\|\int_I \big[F(t,\widehat S(t))-F(t,U^0_{22})\big]\,dt
                \right\|\le C\ell .                                \tag{7}
$$
为此先以分段常数代替路径，每段沿 $t$ 求原函数，端点按 (6) 望远镜求和。内端由路径变差支付，末端用到 $U^0_{22}$ 的距离支付。对固定光滑测试，分段常数逼近的积分按算子范数收敛，见圆周三角多项式一致逼近。

由[坐标稿 (4)][chart]，将 $\widehat S$ 换回 $S$ 的误差至多 $C\|v_2\|^2|H\cap I|$。若 $\|v\|+\|v^0\|\le C$，则
$$
      \left|\int F\,d(\eta_2-\eta_2^0)\right|
                    \le C(\ell+\|v-v^0\|).                         \tag{8}
$$
当 $\ell$ 不小时直接用边际上盖即可。另一块用同样的证明，角变量互换、对 $b\tan(t/2)/\tan(w/2)$ 取倒数并改测试，$n$ 相应改为第二块的局部谱数加一。

## 交叉项

取 $n$ 为两个局部谱数之和加一，第二块用下半圆对应的角段。若 $\ell$ 足够小，在第一坐标洞外用[坐标稿 (6)][chart]和 (3) 末行；第二坐标洞外交换两块。剩下同时落在两个洞内的区域，两份平方质量各由对方坐标洞长的固定倍上盖，用[坐标稿 (5)][chart]即得
$$
      |\eta_\times|(I\times I)\le
            C\big[\tau_0\sqrt n\log(e/\tau_0)+n\epsilon\big].         \tag{9}
$$
$\ell$ 不小时仍直接用两个边际上盖。式 (9) 在推前到比值前成立，比 (8) 的读数更强，但一次积分多付对数。

## 全部剂量片求和

在 $x,y$ 上分别取光滑二幂单位分割。每片写作 $\chi_0(x/\lambda)\chi_0(y/\mu)$，$\lambda,\mu$ 为任意二的整数次幂，$\chi_0$ 固定光滑且支在 $[1/2,2]$。由[坐标稿 (2)][chart]，除去系数
$$
          p_{\lambda,\mu}=
                 \lambda\frac{\lambda/\mu}{(1+\lambda/\mu)^3},
$$
剩余权满足 (5) 所用的共同支撑与一致 $C^1$ 范数。$\|v\|^2=Q(f/\lambda+g_R/\mu)\le C$ 用两固定盒硬荷上盖及次可加，独立版本同理。由 (4)–(5) 的边际上盖，此片不比较时的总代价至多 $C p_{\lambda,\mu}$。若 $\lambda,\mu$ 均大于某固定常数就完全无根，因 $\|T\|\le\|T\|_2$ 由两窗方差上盖。对 $m=\min(\lambda,\mu)$ 固定，$p_{\lambda,\mu}\asymp m^2/\max(\lambda,\mu)$，故对另一变量求和为 $O(m)$。先丢掉 $m<\tau$ 的片，总费用 $O(\tau)$。

对其余片，由[酉块 (2)–(3)][scatter]及证明中的分剂量导数有
$$
 \begin{aligned}
    \|U_{12}\|_2+\|U_{21}\|_2&\le C\tau,\\
    \|U_{jj}-U^0_{jj}\|_2&\le C\tau^2(1+\log^+(1/m)),\\
    \|v-v^0\|&\le C\tau(1+\log^+(1/m)).
 \end{aligned}                                                       \tag{10}
$$
这一步允许 $\lambda,\mu$ 不可比，分别将对应的另一块从零加到其给定剂量。对角算子导数是两个非对角 Hilbert–Schmidt 块的乘积，直接控制迹范数，故第二行可用下标 $2$。取 $\tau_0,\epsilon$ 为前两行统一上盖。在 $m\ge\tau$ 时 $\epsilon$ 一致趋零，且 $\tau_0$ 可取 $C\tau$。

$U^0_{11}$ 在固定稍大角段内的特征值对应 $f$ 的虚根高度在 $\lambda^{-1}$ 的固定倍内。由[严格次二次增长 (5)][growth]和 Jensen 公式，根数至多 $C(1+\lambda^{-4/3})$。$U^0_{22}$ 同理，故 $n\le C(1+m^{-4/3})$。因此把 (8) 的两式、(9) 乘 $p_{\lambda,\mu}$ 并求和时，所需上盖只剩
$$
 \begin{aligned}
   \sum_{\tau\le m\le C} m\left[
       \tau(1+m^{-2/3}+\log^+(1/m))
       +\tau^2(1+m^{-4/3})(1+\log^+(1/m))\right]&\le C'\tau,\\
   \sum_{\tau\le m\le C} m\tau(1+m^{-2/3})\log(e/\tau)
        &\le C'\tau\log(e/\tau).
 \end{aligned}
$$
两式均按二幂求和。这给出 (1)，光滑紧支测试已足以读取有限 Radon 测度的总变差。独立版本的基准密度见[坐标稿末段][chart]。证明不需不同距离的矩阵表示相容，也不需全体根的间距下盖。

[chart]: chart.md
[scatter]: ../sector/scatter.md
[growth]: ../rayleigh.md
[profile]: ../sector/profile.md
