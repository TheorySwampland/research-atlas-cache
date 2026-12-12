# 双楔代表与两磁点共同的法向一阶作用

固定一枚实际切线。采用[两横窗 (1)–(3)](pair.md)、[剖面 (1)–(5)](profile.md)、[点型的保图性](point.md#剖面保持的域)、02 的[双代表 (3)–(13a)](../../20261211-ising-c4-02-entropy/audit/disjoint.md)、[双楔复核](../../20261211-ising-c4-02-entropy/review/pair.md)和[有限轨道上的通量](../../20261211-ising-c4-02-entropy/balance/ward.md)为候选前提。小动量输入 (2) 来自[双磁软输出 (1)](../light/vertex.md)。内积右线性，$2du\,dv-dy^2$，平移相位为 $au+bv-ky$，$E=1+a+b$，$\mathcal E_s=\operatorname{Dom}E^s$，负指标按反对偶。

## 结论与输入

实横窗 $f,h$ 光滑紧支，支撑相距正。记 $B$ 为在 $u=v=0$ 对这两窗取中心化双磁读数，$Z=B\Omega$。这是负阶向量，下文不单独定义 $B$ 的算子域。在适配的零轴标架，$Z(b)=\zeta_{f\otimes h}$。设 $g$ 实光滑紧支，在两窗的邻域为零，$H_g=bG_g$ 为该轴的光面位移生成元。

取 $W=\{u<0,\ v>0\}$ 中的紧局域有界 Hermitian 测试 $A_*$，取翻号偶部、以真空期望中心化、经紧支 Poincaré 磨光。设 $A$ 为 $A_*$ 关于原点的实纵向推进 Gaussian 卷积，宽度固定任意正数，$\xi=A\Omega$。则在 (2) 成立时，存在 $\gamma>0$ 使
$$
 \boxed{\qquad
        |\langle \xi,H_g e^{-\epsilon a} Z\rangle|
                            \le C\epsilon^{1+\gamma},\qquad
                                   0<\epsilon\le1 .
       \qquad}                                                       \tag{1}
$$
$H_g$ 在配对中按保图性作用在光滑端。结论也适用于这些测试的有限复线性组合。常数允许依赖测试及实推进 Gaussian 宽度。

小动量输入为下式。设 $D'=J_W\alpha_{i\pi}(A)J_W$，$\alpha_t$ 是上述推进的共轭，$J_W$ 是楔模共轭。要求对 $C=A,A^*,D'^*$ 都有某个 $\theta>0,m\ge0$ 使
$$
       \|\mathbf1_{\{0<b\le d,\ a\le D/d\}}C Z\|
                 \le C_0(1+D)^m d^\theta,\qquad
                  0<d\le1,\quad D\ge1.                              \tag{2}
$$
这里 $C Z$ 用保平移图的有界算子在负阶图上的作用。$C$ 的局域截断能移过两枚横窗，故也可用两磁点作用在 $C\Omega$ 上来证 (2)。真空分量必须排掉，且输入 $C$ 须中心化。若 $A_*$ 为常数，不能将 (2) 用于未中心化的 $A$。在 (1) 中常数测试本身无贡献，因 $H_g\Omega=0$。对这里选取的三种 $C$，[双磁软输出 (1)](../light/vertex.md) 直接给出 (2)，包括中心化读数。事实上每个固定推进参数上，原测试与模反射后的测试分别在两侧开楔，均和 $u=v=0$ 的两点严格类空。所需的固定阶几何费用随参数至多指数增长，推进 Gaussian 即使作固定虚移也能支付。

## 未涂抹纵坐标

取
$$
                   2\beta-1<s<1/2 .
$$
有 $Z\in\mathcal E_{-s}$。事实上用 $p$ 为沿纵轴的空间动量，通常时间能量 $E_0=(p^2+K_*^2)^{1/2}$，$K_*^2=M^2+k^2$。对 $K_*\ge1$，
$$
      \int_{\mathbb R} (1+E_0)^{-2s}\,\frac{dp}{E_0}
                                   \le C_s K_*^{-2s}.
$$
由[两横窗 (2)](pair.md)可积。对 $K_*<1$ 且 $|p|\le1$ 的部分，用同稿 (3) 在固定正时间的二次范数上盖，因 $e^{-E_0}$ 有固定正下界。$|p|>1$ 的部分直接积分。用实光滑紧支近似单位将共同等时纵坐标收至零，物理读数的真空向量因而在 $\mathcal E_{-s}$ 强趋于 $Z$，只需支配收敛。

由[剖面 (4)](profile.md)有
$$
         \langle H_g w,Z\rangle=0,\qquad w\in\mathcal E_{3/2}.       \tag{3}
$$
具体先限制 $b$ 在正紧带，在带上 $\mathcal E_s$ 的图给出 $K_*$ 的 $2s$ 阶，可使用任一 $2\beta-1<s'<\min(2s,1/2)$。再由 $H_g$ 从 $\mathcal E_{3/2}$ 到 $\mathcal E_{1/2}$ 有界去掉带限制。这个保图估计可由[点稿](point.md#剖面保持的域)中 $K_*e^{itG_g}$ 的界，用紧谱乘子对 $G_g$ 作 Fourier 反演再乘 $b$ 得到。

## 法向薄层

以下 $\lambda$ 为实紧支窗，支在 $(-1,1)$，Gevrey 阶 $\sigma\in(1,2)$。允许 $\lambda$ 取自有共同紧支和共同导数上盖 $C R^j(j!)^\sigma$ 的族，不要求积分为一。写
$$
       F_\delta=\int\lambda_\delta(w)e^{iwa}H_g e^{-iwa}\,dw,
         \qquad \lambda_\delta(w)=\delta^{-1}\lambda(w/\delta).
$$
用 $\omega$ 为偶的紧支光滑截断，在 $[-1,1]$ 为一，支在 $[-2,2]$。置 $L=d_0/\delta$，$d_0>0$ 足够小，令
$$
        F^{\rm loc}
          =\int\lambda_\delta(u)\omega(v/L)g(y)
                       T_{vv}(u,v,y)\,du\,dv\,dy .
$$
取 $4d_0<\operatorname{dist}(\operatorname{supp}g,\operatorname{supp}f\cup\operatorname{supp}h)^2$，则此紧流的支撑与两横窗严格类空。

以 $r_\pm$ 为上述应力涂抹改用纵窗
$\mathbf1_{\{\pm v>0\}}(1-\omega(v/L))$ 的真空向量。定义为先作纵向大截断再去截断，与[双代表稿 (6)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#真空向量的远尾)相同。全流的真空波为零，故
$$
        F^{\rm loc}\Omega=-r_+-r_- .
$$
且有
$$
 \begin{aligned}
    \|r_\pm\|&\le C\delta,\\
    \|E^s r_\pm\|&\le C_s\delta^{1-s},\\
    \|E^s\mathbf1_{\{b>U\delta\ \text{或}\ a>U/\delta\}}r_\pm\|
                   &\le C_{s,n}\delta^{1-s} U^{-n},\qquad U\ge1 .
 \end{aligned}                                                       \tag{4}
$$
确实真空系数在 $b>0$ 上至多 $C_N b(1+b/\delta+\delta a+|k|)^{-N}$。在 $db\,dk\,d\rho_j(M)/b$ 中取 $b=\delta B_0$，$\delta a=(M^2+k^2)/(2B_0)$，每个偏振 $\rho_j([0,t])\le Ct$。在 $B_0\le1$ 上 $dk\,d\rho_j$ 的积分由 $C B_0$ 控制，在大端可取任意逆幂。乘 $E^s$ 只再付 $C_s\delta^{-s}(1+B_0+\delta a)^s$。这也说明只须实际切线上的累积上盖，不用单纤维的质量密度。

## 移动的两楔代表

沿用 02 [双代表稿](../../20261211-ising-c4-02-entropy/audit/disjoint.md#两种有界代表)的正端记号，在下标补上 $\delta$。以 $(4\delta,-4\delta)$ 为顶点推进 $A_*$，用同一实 Gaussian 得 $A_\delta$，$D'_\delta$ 是该扩楔中的对应反侧代表。$A_{0,\delta}$ 是在实推进参数 $|t|\le\tfrac12\log(1/\delta)$ 处作该稿的 Gevrey 截断，$x_{0,\delta}=A_{0,\delta}\Omega$。对每个 $N$，
$$
       F_\delta x_{0,\delta}
           =F^{\rm loc}x_{0,\delta}
                   +D'_\delta r_+ + A_\delta r_- +O_N(\delta^N)
                              \quad\text{于 }\mathcal E_s .          \tag{5}
$$
这是该稿 (12) 减去 (13a)。其 Hilbert 范数误差有任意高幂。把局部流右端的 $A_\delta\Omega$ 换成 $x_{0,\delta}$，用同稿 (8) 的任意平移图余项和紧流的能量上盖即可，所需 Schwartz 半范数对 $\delta^{-1}$ 只有多项式增长。各项 $\mathcal E_{1/2}$ 范数均有多项式上盖，分别由 $H_g$ 保图、局部应力能量界和 (4) 得到。插值即为 (5)。双代表证明中真空系数的固定阶能量估计可逐纤维如 (4) 算，通量输入采用[有限轨道窗](../../20261211-ising-c4-02-entropy/balance/ward.md#推进荷和通量的积分核验)。对指定切线的紧测试，通量等式亦可先把测试及剖面逐纤维按实际单位换元搬到一个有限轨道段，再搬回，等式两边用同一固定尺度因子。对 $\lambda$ 用的是该稿 (11) 的统一 Gevrey 上盖，(12) 不用 $\int\lambda=1$。复窗可分实虚部。

有
$$
 \begin{gathered}
     \|E^j(x_{0,\delta}-\xi)\|=O_j(\delta),\\
     \|A_{0,\delta}-A\|_{\mathcal E_{\pm s}\to\mathcal E_{\pm s}}
       +\|A_\delta-A\|_{\mathcal E_{\pm s}\to\mathcal E_{\pm s}}
       +\|D'_\delta-D'\|_{\mathcal E_{\pm s}\to\mathcal E_{\pm s}}
                                                       =O(\delta).
 \end{gathered}                                                       \tag{6}
$$
各伴随同样成立。事实上顶点平移在实推进 $t$ 下只添一份 $O(\delta e^{|t|})$ 的平移。在模共轭中是几何反射和顶点平移，反侧代表另有 Gaussian 核的固定虚移。对测试的共轭平移微分作一次中值上盖，再对平移交换子作同样估计，每阶只付 $C_j e^{C_j|t|}$。由 Gaussian 的可积性及截断外任意幂小得各整阶上盖，插值及对偶得 (6)。这些估计也保证 $A,A^*,D'^*$ 都保所需图。

## 局部流的配对

有精确等式
$$
       \langle F^{\rm loc}x_{0,\delta},Z\rangle
                        =\langle A_{0,\delta}Z,F^{\rm loc}\Omega\rangle .
                                                                    \tag{7}
$$
确实 $A_{0,\delta}$ 的局域截断支撑在 $\{u<-\delta,v>\delta\}$，与两横窗严格类空。固定 $\delta$，用上文的等时近似单位作 $B_j$，其两个面片仍与 $F^{\rm loc}$ 和 $A_{0,\delta}$ 均类空。先对实面读数作有界谱截断。局部应力从属于其区域，故它和 $A_{0,\delta}$ 各与截断读数交换。于是
$\langle F^{\rm loc}x_{0,\delta},B_j\Omega\rangle=\langle A_{0,\delta} B_j\Omega,F^{\rm loc}\Omega\rangle$
在去掉谱截断后仍成立。两端的真空向量以 $\mathcal E_{-s}$ 取极限，另两槽有任意平移图，得 (7)。这里未交换 $F^{\rm loc}$ 与 $A_{0,\delta}$。

对 (5) 与 $Z$ 配对，代入 (7)，再用 (4)、(6) 换回固定的代表，得到
$$
 \begin{split}
    \langle F_\delta x_{0,\delta},Z\rangle
     =-\langle A Z,r_++r_-\rangle
         +\langle r_+,D'^* Z\rangle+\langle r_-,A^*Z\rangle
                                   +O(\delta^{2-s}).
 \end{split}                                                         \tag{8}
$$
特别没有把 $D'$ 视作自伴。每项形如 (2) 与 (4) 的配对。令 $U=\delta^{-q}$，$0<q<1$，在 $0<b\le U\delta,\ a\le U/\delta$ 用 (2) 的 $d=U\delta,\ D=U^2$。在补集用 (4) 和 $C Z\in\mathcal E_{-s}$，真空分量无贡献。所得费用为
$$
            C\delta^{1+\theta}U^{2m+\theta}
                         + C_n\delta^{1-s}U^{-n}.
$$
取 $q$ 充分小、$n$ 充分大，(8) 为 $O(\delta^{1+\gamma})$，可以使 $0<\gamma<1/2-s$。

## 去掉代表的平移和法向平均

对 $w\in\mathcal E_{3/2}$ 有
$$
       \|(e^{ita}H_g e^{-ita}-H_g)w\|_{\mathcal E_s}
                        \le C |t|^{1/2-s}\|E^{3/2}w\| .
$$
将左端差写为两项，左侧平移作用于 $H_g e^{-ita}w$ 后用 $\mathcal E_{1/2}$ 的上盖。右侧平移在 $H_g$ 前作用，需用 $H_g:\mathcal E_{1+s}\to\mathcal E_s$，由 $\mathcal E_1\to\mathcal E_0$ 与半阶估计插值可得。因此由 (3)、(6) 可把 (8) 的 $x_{0,\delta}$ 换为 $\xi$，只损失 $O(\delta^{3/2-s})$。再把积分中 $e^{-ita}\xi$ 换为 $\xi$，误差同阶。具体将
$e^{ita}H_g(e^{-ita}-1)\xi$
中的 $e^{ita}$ 换为 $e^{ita}-1$，因扣去的项与 $Z$ 配对为零。两次差依次给 $|t|^{1/2-s}$ 和 $|t|$。最终得到
$$
     \left|\int\lambda_\delta(t)
            \langle \xi,H_g e^{-ita}Z\rangle\,dt\right|
                          \le C\delta^{1+\gamma}.                    \tag{9}
$$

固定整数 $l\ge3$，令
$$
         q(x)=-\frac{(-2i)^l}{2\pi i(x+i)(x-i)^l}.
$$
对 $\nu\ge0$，下半平面顺时针积分得 $\int q(x)e^{-i\nu x}dx=e^{-\nu}$。因 $e^{-ita}$ 在 $\mathcal E_{-s}$ 是等距群，(1) 的配对等于用 $\epsilon^{-1}q(t/\epsilon)$ 代替 (9) 的核。取实 Gevrey 截断 $\chi$，支在 $(-1,1)$，在零附近为一。先用 $\chi(t/\epsilon)$，再用
$\chi(t/(2^j\epsilon))-\chi(t/(2^{j-1}\epsilon))$
分段，$j\ge1$。第 $j$ 段取 $\delta=2^j\epsilon$，对应的尺度一窗为 $2^{-jl}$ 乘
$$
       2^{j(l+1)}q(2^j x)\big(\chi(x)-\chi(2x)\big).
$$
因支撑离零有固定正距，括号前的有理函数在共同复邻域一致有界，故这些窗有共同 Gevrey 上盖。对 $\delta$ 足够小的段用 (9) 求和，$l>1+\gamma$。余段用 $\|E^s H_g \xi\|\,\|E^{-s}Z\|$，合计 $O(\epsilon^l)$。这证明 (1)。

**范围**　(1) 给每枚固定的双楔测试，使用了 (2) 的低动量输入。此处未把该幂次估计扩到整个半阶图的单位球，也未说明由共同导数可以消去逆质量迹的线段内段。
