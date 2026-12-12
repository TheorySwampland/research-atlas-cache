# 临界热磁波把速度缺口压到零

本端 ising-c2-08，Lacia。2026-12-12 UTC，条件证明。沿用[共同速度纤维](front.md)的模型和输入，另用 t16y [径向支撑及热尾 (1)–(4)](../../20261211-scale-rigidity/traceprobe/radon.md)、02 [磁质量累积及热时 (1)、(8)](../../20261211-ising-c4-02-entropy/front/infrared.md)。保留全部上游候选。$X$ 为任一实际磁切线，轴距一磁二点归一，$K(t)$ 为轴距 $t$ 的二点。以 $1/2<\alpha\le\beta<3/4$ 表滑动的共同下、上幂，特别 $s^{2\alpha}\lesssim K(1/s)\lesssim s^{2\beta}$ 于 $s\ge1$。

## 读数

记
$$
        \psi_t=e^{-tE}X(0)\Omega,\quad
        F=1-4V_0,\qquad
        w_s=s^{-1}e^{(s-1)P}\psi_{1/s}\quad(s\ge2).
$$
$E$ 是物理时间能量，$P$ 是所有方向二次光荷的共同谱序上界。$V_0$ 是以 $\sqrt P$ 作相位时 $E$ 的二次项。$0\le F\le1$ 且与 $P$ 强对易。下文 $S\ge2$，$\mathcal I_S$ 表 $s\in[S,2S]$ 上的 $ds/S$ 积分。对任意 $f\in C_c^\infty(0,\infty)$ 有
$$
 \boxed{\begin{aligned}
       \|w_s\|&\le C s^{2\beta-1},\\
       \mathcal I_S\|\sqrt{F} f(P)w_s\|^2
          &\le C_f S^{4\beta-3}\longrightarrow0 .
 \end{aligned}}                                                      \tag{1}
$$
第二行亦可将 $F$ 换成 $1-|D|^2$。没有先把 $w_s$ 除以它的范数。由于 $4\beta<3$，以这份绝对误差还可从高能端读出整条单磁质量带。

具体令 $\mathcal A$ 表先投影到单磁子空间的普通角零，再作径向 Hankel 等距，核和规范均取 t16y 径向稿 (3)。输出空间是
$$
             L^2(2\pi\,dh\,d\rho_X(M)),\qquad h,M>0 .
$$
若 $\gamma>0$，置 $L_\gamma=e^{\gamma h}\mathcal A e^{-\gamma P}$。这是收缩，证明见下。任取 $0<\delta<3-4\beta$，定义
$$
                   R_s=\mathbf1_{\{F\le s^{-\delta}\}} .
$$
则
$$
 \boxed{\quad
     \mathcal I_S\big\|
         L_{s-1} R_s f(P)w_s-f(h)e^{-h-M/s}
                      \big\|^2
       \le C_{f,\delta}\big(S^{4\beta-3+\delta}+S^{4\beta-4}\big)
       \longrightarrow0 .
        \quad}                                                       \tag{2}
$$
特别，同一式可在每边加任何质量乘子 $g_s(M)$，只需模至多一。这同时包括固定正紧质量段和 $M\asymp s$ 的深段。$R_s$ 还可取成对 $F$ 和 $1-|D|^2$ 两者的同时小量投影，阈值只改固定倍数。

## 有界权的微分

先取 $c>0$ 固定，$\sigma(t)=1/(t+c)$。以 $Z=\sqrt P$，选非负有界光滑函数 $G_j(z)$，在 $0\le z\le j$ 等于 $z^2$，在充分大处为常数，并有
$$
                 G_j(z)\le z^2,\qquad |G_j'(z)|^2\le4G_j(z) .
$$
可以把导数截为零的增函数 $z\mapsto\int_0^z\chi(u/j)du$ 平方，$0\le\chi\le1$，在 $[0,1]$ 上为一，支在 $[0,2]$。令 $\Phi_j(t)=e^{\sigma(t)G_j(Z)}\psi_t$。相位的双对易子给出实函数 $g$ 的公式
$$
        \|\sqrt E g(Z)\psi_t\|^2
          =\Re\langle E\psi_t,g(Z)^2\psi_t\rangle+
                              \langle\psi_t,g'(Z)^2V_0\psi_t\rangle .
$$
$g$ 可取这里的指数，因它与常数只差一枚紧支光滑函数，可在负半轴光滑延拓。若先只用正半轴内支的链式，亦可直接用 02 [相位 (2)](../../20261211-ising-c4-02-entropy/front/velocity.md#链式与强极限) 对实轴光滑紧窗作 Fourier 积分，保型域上盖只需 Fourier 核的前两阶绝对矩。

由 $\partial_t\psi_t=-E\psi_t$，
$$
 \begin{split}
  -\partial_t\|\Phi_j(t)\|^2
     &=2\|\sqrt E\,\Phi_j(t)\|^2+
           2\sigma(t)^2
               \langle\Phi_j,(G_j-G_j'^2 V_0)\Phi_j\rangle\\
     &\ge2\|\sqrt E\,\Phi_j(t)\|^2+
           2\sigma(t)^2\|\sqrt{G_j(Z)F}\,\Phi_j(t)\|^2 .
 \end{split}
$$
任意有限正时间段先积分。由 t16y 热尾，$\Phi(t)=e^{\sigma(t)P}\psi_t$ 存在，$\Phi_j(t)\to\Phi(t)$ 强。左端两时刻用范数收敛，右端用型下半连续及 Fatou，得
$$
 2\int_\tau^T\left[
       \|\sqrt E\,\Phi(t)\|^2+
       \sigma(t)^2 \|\sqrt{PF}\,\Phi(t)\|^2\right]dt
                 \le \|\Phi(\tau)\|^2-\|\Phi(T)\|^2
                        \quad(0<\tau<T).                           \tag{3}
$$
因此这里无须断言临界无界权在所有时刻都可微。

## 选取接近临界的时间

对 $0\le b<1/t$，用
$\|(1-P_\lambda)\psi_t\|^2\le C K(2t)(1+\lambda/t)^{2\beta-1}e^{-2\lambda/t}$
按层积分，有
$$
             \|e^{bP}\psi_t\|^2
                    \le C K(2t)(1-bt)^{-2\beta}.                   \tag{4}
$$
取 $t=1/s,\ b=s-1$ 得 (1) 首行。对 (3) 取
$$
         \tau=1/(2S),\qquad T=1/S,\qquad c=1/(8S^2).
$$
由 (4)，$\|\Phi(\tau)\|^2\le C S^{4\beta}$。在所用区间内，$s=1/t$ 有
$$
              0\le s-\sigma(t)=\frac{cs^2}{1+cs}\le\tfrac12 .
$$
故 $f(P)w_s=s^{-1} f(P)e^{-(1-s+\sigma(t))P}\Phi(t)$。用 $P$ 在 $f$ 支撑上的正下盖与 $\sigma(t)\asymp S$，由 $ds/S=s^2|dt|/S$ 得
$$
       \mathcal I_S\|\sqrt F f(P)w_s\|^2
          \le C_f S^{-3}\int_\tau^T\sigma(t)^2
                       \|\sqrt{PF}\Phi(t)\|^2dt
          \le C_f S^{4\beta-3}.
$$
给定 $f$ 后，还可在该式的右端把 $S^{4\beta-3}$ 改成 $C K(1/S) S^{2\beta-3}$。对速度模，写 $u=4V_0,\ v=4\mathbf V,\ m=(u^2-|v|^2)^{1/2}$。由 [08 速度 (2)](../rotation/speed.md#上盖) 及 12 [比较 (1)](../../20261212-ising-12-scale-flow/combination.md#定向比较)，$m\le1-u,\ |D-v|\le1-u$。故
$$
            1-|D|^2\le 2(1-u+u-|v|+|v-D|)\le6F .
$$
亦有 $|D-4\mathbf V|\le F$。于是同一波的两个速度界适用。

## 带支撑的指数共轭

令 $E_h(\lambda)=\mathbf1_{\{h\le\lambda\}}$。径向稿 (3) 给
$$
                    (1-E_h(\lambda))\mathcal A P_\lambda=0
                                      \qquad(\lambda>0).
$$
所以对任何 $v$，
$\|(1-E_h(\lambda))\mathcal A v\|\le\|(1-P_\lambda)v\|$。对指数平方按层积分即知 $L_z=e^{zh}\mathcal A e^{-zP}$ 于 $\Re z\ge0$ 是收缩。开半面上它有界全纯，在紧谱两端的测试上先作普通乘子微分，再用一致有界与稠密性。于是
$$
      \|L_{\gamma+it}-L_\gamma\|\le C |t|/\gamma
                    \qquad(\gamma>0).
$$
这里对半径 $\gamma/2$ 的圆盘作 Cauchy，再沿竖直线积分。由 $L_{\gamma+it}=e^{ith}L_\gamma e^{-itP}$ 及 Fourier 积分，
$$
             \|L_\gamma f(P)-f(h)L_\gamma\|
                      \le C_f/\gamma.                              \tag{5}
$$
本式只用一个方向的谱带包含，未假设 $\mathcal A$ 约化 $P$。

利用 $\mathcal A\psi_t=t^{-1}e^{-tm-h/t}$，这里 $m$ 表质量变量 $M$，有精确的
$$
                  L_{s-1} w_s=e^{-h-M/s}.
$$
将 (5) 乘 $w_s$，误差范数至多 $C_f s^{2\beta-2}$。去掉 $1-R_s$ 的费用平方至多 $s^\delta\|\sqrt F f(P)w_s\|^2$。代入 (1) 即为 (2)。

## 深质量仍有下盖

存在只依赖共同输入的 $0<c_1<c_2<\infty$，使
$$
      \int_{c_1s}^{c_2s} e^{-2M/s} d\rho_X(M)
                    \asymp K(1/s)/s .                              \tag{6}
$$
全正轴的积分等于 $K(2/s)/(\pi s)$，按径向稿的轴距规范。小端用 $\rho_X([0,c_1s])\le C K(1/(c_1s))/(c_1s)$，相对上盖 $C c_1^{2\alpha-1}$。大端用 $e^{-c_2}\int e^{-M/s}d\rho_X(M)$。故可选共同的两端。给定非零 $f$，(2) 在此带上的主项平方范数与 $K(1/s)/s$ 同阶，趋于无穷。于是 (2) 的相对平方误差还可在 $0<\delta<2-2\beta$ 内趋零，使用 (1) 之后保留 $K(1/S)$ 的版本即可。

**范围。** (1) 的无权误差可以在 (2) 穿过一个随 $s$ 改变的收缩。$w_s$ 自身不一致有界，$L_{s-1}$ 也没有本稿已知的强逆。因而还不能由 (2) 推出 $\mathbf1_{\{F=0\}}$ 非零，更没有把所有近极值向量当成精确取等向量。
