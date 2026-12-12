# 允许带边系数与检测范数同时消失

采用[角宽及初值 (1)–(3)](cone.md)、10 [两份角宽 (2)、(6)][sector]、[长段输运](hyperbola.md)与[磁零点 (1)–(7)](residue.md)及全部候选前提。涉及变化的起始切线时另用 10 [变化图核 (2)–(3)][moving]，固定起点不必。写 $0<s<1/2$，$\theta=1-s$，$L=\sqrt{1-\theta^2}$，$h=\sqrt{1+L^2}-1$。$Z_s=e^{\theta P}v$，$p_L(Y)=|\langle u_h,Z_s\rangle|^2/(K_Y(L)\|Z_s\|^2)$。

## 结论

在全部 $\lambda_Y\le 3/2-\epsilon_0$ 的检测点，$\epsilon_0>0$ 固定，写 $a=\lambda_Y/2$，
$$
    L_s=s^a g_Y(\sqrt s)\|Z_s\|,\qquad
    D_s=(2L^2)^{a}g_Y(L)\|Z_s\|\asymp L_s .
$$
这里 $D_s=\sqrt{\mathcal P_Y(s)}$ 使用[单距离稿](angle.md#正高度和真实单位)的单位。则
$$
   \boxed{\quad |b(Y)|\le C_{\epsilon_0} L_s,\qquad
           p_L(Y)=|b(Y)/D_s|^2+O_{\epsilon_0}(s^\eta).\quad}         \tag{1}
$$
$\eta>0$ 固定。设 $s_j\downarrow0$，$X_j=(Y_j)_{[L_j]}\to X$，$\lambda_{Y_j}\to d<3/2$，则对任取固定紧段中的 $\gamma>1$，
$$
 \boxed{\begin{aligned}
   U_X(\gamma)-\limsup_j p_{L_j}(Y_j)
       &\ge c\big((d-\gamma)^2+V_X(\gamma)\big),\\
   \liminf_j[1-p_{L_j}(Y_j)]
       &\ge a(X)\dot\nu(X)+c\big((d-\nu(X))^2+E(X)\big).
 \end{aligned}}                                                     \tag{2}
$$
符号同[二点斜率 (1)–(5)](slope.md)，$a(X)$ 是根的参数导数，与首谱的一半分开。首行还可用 07 [两份开方权 (1)][optimum]中的精确 Gamma 因子。**没有**对 $b$、虚移范数的非零极限、历史上盖或同半径公式作额外要求。

## 先获得归一化以前的配对

用[初值 (3)](cone.md)中的 $\sigma_0=s^{1/(2-\omega_0)}$、$u_0=\sigma_0^{1-\omega_0}$。保持 $\sigma u=s$，从 $(\sigma_0,u_0)$ 走到 $(s/\rho,\rho)$，其中 $u_0\le\rho\le1/4$。对[两根光动量 (3)](light.md)中位置配对使用 10 的角宽上盖。若 $a\le a_0=3/4-\epsilon_0/2$，则有某个固定 $\eta_1>0$ 使
$$
 \begin{aligned}
     |W(s/\rho,\rho;f,D_0)-b(Y)c_f D_0(0)|
         &\le C\left[s^{\eta_1}|b(Y)|
                         +(s^{\eta_1}+\rho^{3/4-a_0})L_s\right],\\
     |W(s/\rho,\rho;f,D_0)|&\le C\rho^{-a_0}L_s .
 \end{aligned}                                                      \tag{3}
$$
常数依赖固定窗。确实对数积分的位置费用为
$$
      C_m L_s\int_{u_0}^\rho u^{-a_0}
                             [u^{3/4}+(s/u^2)^m]\,du/u .
$$
第一项有上式的 $\rho$ 幂，第二项取 $m$ 大于 $a_0/\omega_0+1$ 即有正幂。其余输运项按[有限次代入](hyperbola.md#有限次代入)每步有 $O(\sigma_0^{\omega_0})$ 的系数，所有初端使用同一相对上盖，末层余项由第二行在整段的 $C u_0^{-a_0}L_s$ 支付。固定代入次数足够大即可。第二行只用 $\|\psi\|\le Cg_Y(\sqrt s)$ 与 $\|Z_{s/\rho}\|\le\|Z_s\|$。

固定 $\rho=1/4$ 和非负非零 $f$、$D_0(0)=1$ 的窗。$c_f$ 一致离零，故可将 $s^{\eta_1}|b|$ 吸收，得到 (1) 的首式。其余有界 $s$ 段用 $L_s$ 离零。再代[单距离相对误差 (2)](angle.md)得 (1) 次式。**吸收以前没有先除以 $b$ 或给出 $L_s$ 的正下界。**

## 归一化的弱极限

只取需要的子列，设 $b(Y_j)/D_{s_j}\to B_*$，由 (1) 有 $|B_*|^2=\limsup p_{L_j}(Y_j)$。将[磁零点稿](residue.md)中起始切线取为 $X'_j=(X_j)_{[1/\sqrt2]}$，改用 $Z_{\epsilon_j}/D_{s_j}$。因
$$
          1=[4(1-s_j/2)]^{\lambda_{Y_j}}K_{X'_j}(\sqrt2)
                                \|Z_{\epsilon_j}/D_{s_j}\|^2,
$$
该序列二次有界。弱极限 $Z$ 满足磁零点稿 (2)、(5) 的热表示，纯由本征式实部和弱图核传递。固定 $X$ 直接用该稿的[弱方程段](residue.md#弱方程不需整份物理能量)，变化时使用 10 的变化图核。

对 (3) 除以 $D_s$，先固定 $\rho$，再令 $j\to\infty$，误差至多 $C\rho^{3/4-a_0}$。在磁零点稿 (7) 所用的额外指数下，归一向量仍有上盖，只需 $\|Z_{s/\rho}\|\le\|Z_s\|$。磁测试在固定 $\rho$ 强收敛，按该稿 (7) 后同样令 $\rho\downarrow0$，得到
$$
             \langle I F,C\rangle=c_d B_*\overline{F(0)}
                       \qquad(F\text{ 偶 Schwartz}).
$$
特别，变化的切线只用在固定 $\rho$ 的测试和热方程处，没有取变化的锐长度投影极限。若 $B_*\ne0$，现在[斜率稿 (4)–(5)](slope.md#保留两份权的投影代价)原证明完全适用，将其 $b(Y_*)$ 改为 $B_*$ 即可，因为 $4^d K_{X'}(\sqrt2)\|Z\|^2\le1$。若 $B_*=0$，第一行左端就是 $U_X(\gamma)$，有共同正下界，右端括号有统一上盖。由斜率稿 (1) 和[全重数比较](weight.md)得到 (2)。

## 适用边界

在紧集上若 $d<3/2$ 有统一间距，(2) 给出趋向检测点的严格亏损。若 $d\ge3/2$，本页 (3) 的第一项未必可积。此时仍可用原[二点斜率](slope.md)的历史条件及非零幅度。以上没有证明 $p_L$ 的反向下盖。

[sector]: ../../20261211-ising-c4-10-replica-coupling/orbit/sector.md
[moving]: ../../20261211-ising-c4-10-replica-coupling/orbit/moving.md
[optimum]: ../../20261211-ising-c4-07-radial-comparison/ground/optimum.md
