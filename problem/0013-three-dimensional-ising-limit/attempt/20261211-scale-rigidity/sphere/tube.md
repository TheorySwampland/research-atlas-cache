# 复半径下的水平指数矩

用[位置权的 Fourier 梯度表示 (1)](../lacunary/trap.md)、07 [水平乘子 (2)–(3)][profile]及相应候选前提。设 $\zeta=a+i c$，$a>0$，$\gamma>0$ 实，$w$ 为共同最大型域中去掉常数后的非零向量，满足
$$
                     (Q+\zeta^2 A)w=\gamma\zeta\, w
$$
于型对偶。正实半径下可直接取 $w=v_a,\gamma=\lambda_a$，**不需要**首谱恒定。非实半径在首谱恒定时可用[圆盘延拓 (3)](disk.md)。水平动量为 $\mathbf P$，$p=|\mathbf P|$，$A\ge p$。

## 一份不含复角损失的恒等式

对水平动量上的有界实 Lipschitz 函数 $\phi$，置 $g=e^{\zeta\phi(\mathbf P)} w$，$F=\widehat{Dw}$，$G=\widehat{Dg}=e^{\zeta\phi}F$。积分使用相同的 Plancherel 单位。则
$$
 \boxed{\qquad
        \frac{a}{|\zeta|^2}\|\nabla G\|^2
         +a\int(1-|\nabla\phi|^2)\|G\|^2\,d\bar p
                                      =\gamma\|g\|^2 .
          \qquad}                                                   \tag{1}
$$
证明时以 $e^{2a\phi(\mathbf P)}w$ 为第一槽，$w$ 为第二槽，方程除以 $\zeta$ 后取实部。位置项正是
$$
      \frac1\zeta \langle\nabla G+\bar\zeta\,G\nabla\phi,
                              \nabla G-\zeta\,G\nabla\phi\rangle .
$$
交叉项纯虚，平方项实部给 (1)。水平平移与 $D$ 的交织使一切有界 Lipschitz 乘子保留型域，因为位置平方就是水平 Fourier 的一阶 Sobolev 范数。复相位用 $\zeta$ 本身才给出此消去。

## 精确指数与幂上盖

对 $0\le t<1$，令
$$
        N(t)=\|e^{a t p}w\|^2,\quad
        g_t=e^{\zeta t p}w,\quad G_t=\widehat{D g_t}.
$$
则
$$
 \boxed{\begin{aligned}
     N(t)&\le \left(\frac{1+t}{1-t}\right)^\gamma N(0),\\
     \frac d{dt}\log\!\left[
        \left(\frac{1+t}{1-t}\right)^\gamma\frac{N(0)}{N(t)}
                       \right]
       &=\frac{2a}{N(t)}
        \left(\frac{\|\nabla G_t\|^2}{|\zeta|^2(1-t^2)}
                       +\langle g_t,(A-p)g_t\rangle\right)\ge0 .
 \end{aligned}}                                                     \tag{2}
$$
先在 (1) 取 $\phi=t(p\wedge L)$，记相应平方范数 $N_L$。则
$$
       N_L'\le2a\langle g,A g\rangle
                        \le 2\gamma N_L/(1-t^2).
$$
积分并单调去截断得第一行。型域的极限也成立。由 (1) 在每个较大 $t'<1$ 的统一上盖，先得 $e^{a t' p}F$ 平方可积，$e^{\zeta t' p}F$ 的分布梯度也平方可积，进而 $e^{a t' p}\nabla F$ 平方可积。故在 $t<t'$ 时截断在型域强收敛。应用 (1) 及 $N'=2a\langle g_t,p g_t\rangle$ 得第二行。此式的两份余量分别度量位置能量和偏离零质量锥的代价，不能舍掉后再倒推取等。

若 $w$ 水平径向，对任意水平单位向量 $e$ 有
$$
 \boxed{\quad
     \|e^{a t\, e\cdot\mathbf P}w\|^2
       \le C_\gamma (1-t)^{1/2-\gamma}\|w\|^2
                   \qquad(\gamma>1/2).
        \quad}                                                       \tag{3}
$$
常数可取在 $\gamma>1/2$ 的每个紧段上一致。确实，$ap$ 的谱测度记为 $m$。由 (2) 在 $t=1-1/L$ 取值，
$\int_0^L e^{2s}\,dm(s)\le C_\gamma L^\gamma\|w\|^2$ 对 $L\ge2$。角平均
$\int_{-\pi}^{\pi} e^{2ts\cos u}du\le C(1+s)^{-1/2}e^{2ts}$ 对 $t\ge1/2$ 成立，按 $s$ 的二幂带求和即得。圆盘稿中的任意核向量都径向，因为实参数各向量径向，旋转作用连续，核线由实参数张成。

## 只读系数的角频率代价

正实半径取一，单位首态 $v$，$\gamma=\lambda$。令 $I_j=\langle v,A p^j v\rangle$，$N_j=\langle v,p^jv\rangle$，$j\ge0$。有
$$
        I_{2n}-\lambda N_{2n} +\|\nabla(p^n F)\|^2
                      = n^2 I_{2n-2} \qquad (n\ge1),               \tag{4}
$$
由 (1) 用 $\phi=\log(p^n)$ 的截断或直接用[水平乘子 (2)][profile]。因此 t16v [角频率 (1)][angular]的射线商 $h_n=2n^2 I_{2n-2}/N_{2n}$ 满足
$$
        \boxed{\qquad h_n\ge
                 \sqrt{\lambda^2+4n^2}-\lambda .\qquad}             \tag{5}
$$
确实 $N_{2n}\le I_{2n-1}\le\sqrt{I_{2n-2} I_{2n}}$，用 (4) 给 $1\le u(\lambda+n^2 u)$，$u=I_{2n-2}/N_{2n}$。保留径向梯度有进一步加强，见[径向外区](radial.md)。以上都还没有给出首态的真实推进等式。特别 (3) 在 10 的[同半径条件][tangent]下可直接改用精确的 $(1-t^2)^{-d/2}$，一般情况下未证该指数。

[profile]: ../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md
[angular]: ../../20261211-tangent-uniqueness/shell/ground/angular.md
[tangent]: ../../20261211-ising-c4-10-replica-coupling/orbit/tangent.md
