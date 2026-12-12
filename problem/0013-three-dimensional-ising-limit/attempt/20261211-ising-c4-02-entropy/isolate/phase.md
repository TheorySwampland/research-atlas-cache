# 不含近端相位的一阶读数

ising-02（t17d），Lacia。使用[单腿稿 (1)–(10)](leg.md)同一原模型、单枚实际磁切线 $X$ 和候选前提。另用本端[一阶角读数 (1)–(6)](../front/profile.md)（`2f9987bc`）、[完整换轴 (3)](../balance/vector.md)（`d1fd14a0`）、[图全纯 (4)](../review/chirp.md)（`2a1c32ac`）、[长度传播 (1)](../heat.md)（`32d4d6a4`）及 t16w [半圆式 (1)–(4)](../../20261211-conformal-locality/midpoint/arc.md)（`a14442a3`）。$\theta=2\beta-1<1/2$，$\beta$ 是滑动磁上幂。以下均不对 $X$ 作轨道平均。

## 结论

采用[一阶角稿 (2)](../front/profile.md)的符号，
$$
   C_X(\eta)=-\int\overline{\eta(y,z)}\,r\int_0^1 P_X(r,w)\,dw\,dy\,dz,
   \qquad r=z-y,\quad \ell=Y-y,\quad w=\ell/r .
$$
取 $I<J,\ I_*$ 如单腿稿。实光滑 $f$ 紧支在 $I_*$，于 $\overline I$ 邻域为一。$R\ge2$，$D_R=(1+M^2/R^2)^{1/2}$，置
$$
  U_R=\frac{R^2}2\,\Lambda^2 Z_R,\qquad
  c_\nu(k)=\int e^{-ikY} e^{i\nu y}(Y-y)\eta(y,z)
                                    \zeta_{y,z}(Y)\,dy\,dz\,dY .
$$
$k$ 是 $Y$ 对偶变量，$M$ 是内部质量。$c_\nu$ 在负阶图域按[端点角谱 (3)–(4)](../front/mode.md)取值。记
$$
    A_R(\nu)=\int \widehat f(k-\nu)
       \left\langle c_\nu(k),
         \mathscr R(k)\frac{k^2+M^2}{R^2+M^2} U_R\right\rangle
                                                    \frac{dk}{2\pi}.
$$
对任意固定 $C_0<\infty$，
$$
 \boxed{\quad
       A_R(R)=C_X(\eta)+O(R^{\theta-1/2}),\qquad
       \sup_{|\nu|\le C_0 R}|A_R(\nu)-A_R(0)|\le C R^{\beta-1}.
       \quad}                                                       \tag{1}
$$
特别地可只用无相位的 $A_R(0)$ 检验一阶符号。下式只含两枚不同的磁腿以及压力波。取实 $\alpha_0\in C_c^\infty((b_-,b_+))$ 满足 $\int\alpha_0(b)db/(4\pi b)=1$，其中正 $b$ 带事先固定。以 $\Phi_y$ 表 $u=v=0$ 的磁点型，$a_z$ 是 $z$ 腿的 $u$ 动量，$b$ 是**输出**的 $v$ 动量。按单腿稿的配对规范有
$$
 \boxed{\quad
    A_R(0)=\lim_{\epsilon\downarrow0}
       \overline{\int_I
          \Phi_y\left(\alpha_0(b) f(Y)\frac{2b}{R^2+M^2}U_R,\
                a_z e^{-\epsilon a_z}
                    \int r\eta(y,z)\phi(0,0,z)\Omega\,dz\right)dy}.
       \quad}                                                       \tag{2}
$$
$e^{-\epsilon a_z}$ 是沿零方向的阻尼，$b_z$ 大端照单腿稿解限。$R$ 先固定。式 (1) 还允许在 (2) 右边两槽分别加 $e^{i\nu Y}$ 和 $e^{i\nu y}$，得到 $A_R(\nu)$。没有把 $2a_z b$ 换成输入腿的质量平方。两个动量不在同一条腿上。

## 先验证高频值

$|\nu|\le C_0 R$，用[端点角谱 (3)–(4)](../front/mode.md)乘固定光滑的 $\ell$ 窗，有
$$
       \|D_R^{-1} c_\nu(k)\|\lesssim (R+|k|)^\theta,\qquad
          \|D_R U_R\|\lesssim\sqrt R .
$$
$\widehat f$ 迅降，故 $A_R(R)$ 中可将 $(k^2+M^2)/(R^2+M^2)$ 换成一，误差 $O(R^{\theta-1/2})$。同样误差下可将 $U_R$ 换成 $U_k$。这是因为 $R/2<k<3R/2$ 时由图全纯与剪切校正的有理式，
$$
          \|D_R(U_k-U_R)\|\le C|k-R|/\sqrt R .
$$
其余部分用 $U_k$ 图界的多项式增长，取 $k<0$ 时用实结构。

由完整换轴 (3) 在两枚真实剪切标签上直接化简，
$$
   \mathscr R(k) U_k=N_k-V_k,\qquad
    N_k=(1-\mu(e^{ikx}))Z,\qquad
    V_k=\frac{k^2}{M^2+k^2}v_k .
$$
亦见 07 [剩余转动 (4)](../../20261211-ising-c4-07-radial-comparison/wave/gram.md)（`55a268a6`），其此处所需代数已用单枚切线的换轴式给出。$V_k$ 可换成 $V_R$，仍在上述误差阶，由两列的有理式和质量线性上盖即可。

对 $N_k$ 用剪切正规化 $Z^{(e)}=J_t H_0(eM)$，其中 $H_0$ 为固定紧支光滑偶窗的 Fourier 变换且 $H_0(0)=1$。按一阶角稿 (6) 的图估计和端点替换，将 $k$ 积分先作。$N_k$ 部分给出的测试为
$$
       \ell\left[f(Y)e^{iR\ell}
                      -(1-w) f(y)-w e^{iRr} f(z)\right] .
$$
它在 $\ell=0,r$ 均为零。$f(z)=0$，且 $f(y)=1$。由一阶角稿 (6) 的分布
$A_r=-\tfrac r2\partial_\ell^2(\mathbf1_{0<\ell<r}P_X(r,\ell/r))$，
$-\ell(1-w)$ 一项恰给 $C_X(\eta)$。余项连同 $-V_R$ 的贡献为
$$
      \lim_{e\downarrow0}\int \overline{\eta(y,z)}
                   e^{iR(Y-y)}(Y-y) f(Y)
             \left\langle\zeta_{y,z}(Y),Z^{(e)}-V_R\right\rangle
                                                   \,dY\,dy\,dz .
$$
在这个测试中，按半圆式以 $\Lambda^2/(z-Y)$ 代替 $Y-y$，分母在 $f$ 支撑上有正下界。半圆式先允许真长度的固定大截断，覆盖所有 $0\le\Lambda\le \sup r$。$\Lambda^2(Z^{(e)}-V_R)$ 在这个截断后趋于 $\Lambda^2(Z-V_R)$ 的相应截断，至少在每个低于一阶的质量图中强收敛。确实短长度处用 $Z^{(e)}$ 的 $O(e^{-1/2})$ 与源的 $O(e^{-5/2})$ 范数，乘 $\Lambda^2$ 后按调和能量式取一阶图上盖，长于 $Ce$ 处已有稳定值。

对 $\mathcal E_R=(Z_R+Z_{-R})/2,\ \mathcal O_R=(Z_R-Z_{-R})/2$，由两列有理函数，
$$
            Z-V_R=\mathcal E_R+\tfrac12\mathcal O_R
                                              -\tfrac R2 \partial_R Z_R
                            \qquad (\Lambda>0).
$$
乘过 $\Lambda^2$ 后由图全纯有 $\|D_R\Lambda^2(Z-V_R)\|\le C R^{-3/2}$。取 $\theta<s<1/2$，配 $e^{iRY} f(Y)/(z-Y)$ 的 $\mathcal H_*^s$ 范数至多 $C R^{s-3/2}$，$e^{-iRy}$ 吸入磁测试，不影响其二次范数。对光滑系数 $f(Y)/(z-Y)$ 可在固定紧盒作 Fourier 展开，逐项上盖求和。由此余项为 $O(R^{s-3/2})$，证明 (1) 首式。

## 反向谱和一阶导数

对 (2) 的右侧连同两槽的相位，先固定 $\epsilon>0$，用单腿稿 (2)。在 $a$ 标架，第二槽是
$$
       aP'e^{-\epsilon aP'}\zeta_{r e^{i\nu y}\eta}.
$$
这里 $P'$ 作用在 $a$ 标架，按该标架的质心取端点份额。换轴后再取复共轭，恰得到双磁波在第一槽的配对。送 $\epsilon\downarrow0$ 时，可先在总能量紧带上用光滑乘法，$rP'$ 作用在双磁核上换成 $Y-y$。取 $da/a=db/b$ 的无向测度换元，$2ab=k^2+M^2$，即可得到 $A_R(\nu)$。

为核对解限，$x e^{-t x}$ 在 $0\le x\le1,t\ge0$ 具有一致的 $C^1$ 界。故 $P'e^{-\epsilon a P'}$ 在正负一阶及中间图上有一致界，按 t16w 半圆稿 (3)–(4) 的乘法估计。在 $a\asymp T^2,\ T\ge1$ 上，第一槽的 $b$ 正紧带使 $K_*\asymp T$。在 $\mathcal H_*^{-s}$ 的图配对中把因子 $a$ 合并到输出槽。$a/(R^2+M^2)\le C_{b_-}(1+k^2/R^2)$，而 $\widehat f(k-\nu)$ 迅降，故此段的配对绝对值至多
$$
                  C_{R,\nu} T^{s-1}\|(1+M^2)^{1/2}U_R\| .
$$
这里先用 $K_*^s$ 的带内上盖，再将 $T$ 的一次幂付给质量图或 $\widehat f$ 的横动量衰减，$da/a$ 每段总量有界。$a\le1$ 的各带按显式 $a$ 因子可和。得 (2)。

## 校验质量窗的长度范围

用平滑非负偶单位分解 $\sum_{j\ge0}\rho_j(M)=1$，$\rho_0$ 支在 $|M|\le2R$，其余 $\rho_j$ 支在 $q_j/2\le |M|\le 2q_j$，$q_j=2^j R$，以 $M/q_j$ 为变量各阶半范数一致。记
$$
           V_j=\frac{q_j^2\rho_j(M)}{R^2+M^2} U_R .
$$
$V_j$ 可分解为 $V_{j,l}$，$l=1,2,4,\ldots$，满足
$$
       \operatorname{supp}_\Lambda V_{j,l}\subset[0,C l/R],\qquad
         \|D_{q_j} V_{j,l}\|\le C_N l^{-N}\,2^{-j}\sqrt R
                                         \quad(N>0).                 \tag{3}
$$
先不分长度，用 $\|D_R U_R\|\le C\sqrt R$ 和 $M$ 带即得右边不带 $l^{-N}$ 的版本。乘一组 $\Lambda\lesssim1/R$ 及 $\Lambda\asymp l/R$ 的光滑截断，图范数有界，因长度导数至多 $C R/l$，而 $q_j\ge R$。$l$ 大时将原 $U_R$ 以光滑窗拆成 $\Lambda\ge c l/R$ 与离所测长带至少 $c l/R$ 两部分。第一部分的 $D_R$ 范数上盖由单腿稿 (10) 的证明带 $C_N l^{-N}$。对于第二部分，将质量乘子作余弦表示。其频率 $|t|<c l/R$ 的部分由有限传播不给贡献，其余的 Fourier 一次范数为 $O_N((2^j l)^{-N})$，用 $D_{q_j}$ 与余弦对易即可。这证明 (3)。

这里给出从长度传播稿 (1) 到有限传播的细节。取两枚单位向量，分别支在相距 $d>0$ 的两条有序长度带，记 $L(z)$ 为 $e^{-z M^2}$ 的矩阵元。长度传播式给实 $z>0$ 时 $|L(z)|\le e^{-d^2/(4z)}$。于是 $\Re w>0$ 有 $|L(1/(4w))|\le e^{-d^2\Re w}$。确实在右半面的每一象限对 $e^{d^2 w} L(1/(4w))$ 用最大模，第一象限可先乘 $e^{-\epsilon e^{-3\pi i/8}w^{3/2}}$ 再去掉，第四象限用共轭参数。边界虚轴只用谱酉的上盖，原点处由收缩给上极限。以 $C(t)$ 记 $\cos(tM)$ 的相应矩阵元，有
$$
       \int_0^\infty e^{-w x}x^{-1/2} C(\sqrt x)\,dx
                      =\sqrt{\pi/w}\,L(1/(4w)).
$$
在 $0<x<d^2$ 的紧支光滑测试上按竖直线反演，令 $\Re w\to\infty$，右端的指数上盖使配对为零。具体地，测试的最高支撑 $d'<d^2$，其逆向 Laplace 窗只有 $e^{d'\Re w}$ 乘多项式及关于 $\Im w$ 的任意次逆幂。因此 $C(t)=0$ 于 $|t|<d$。

## 逐带移动并删相位

固定偶光滑紧窗 $\omega$，在 $|s|\le C_*$ 为一，$C_*$ 充分大。置 $F_*(s)=s^2\omega(s)$。考虑
$$
   A_{R,j}^*(\nu)=
     \overline{\mathcal L_{q_j}
        \big(e^{i\nu Y}\alpha_0(b)b f(Y)V_j;\
                  r e^{i\nu y}\eta,\ F_*\big)} .
$$
则对任意 $n$ 一致有
$$
                   A_R(\nu)=\sum_{j\ge0} A_{R,j}^*(\nu)+O_n(R^{-n}).
                                                                    \tag{4}
$$
事实上，按反向谱公式，$F_*(\sqrt{2aP'}/q_j)$ 中的窗在 $|k|\le C' q_j$ 恒为一，因 $2ab=k^2+M^2$、$M\le2q_j$、$P'\le1$。此处在每个 $a$ 先读输出谱支撑，实际要求 $2a\le C_*^2 q_j^2$，故无需交换 $P'$ 和输出质量。在该区剩下的 $2aP'/q_j^2$ 和 $b V_j$ 恰给 $A_R(\nu)$ 的 $\rho_j$ 部分。取 $C'>2C_0+2$，$C_*$ 再依 $C',b_-$ 选。在余区 $|k-\nu|\ge |k|/2$。第一槽的 $\widehat f(k-\nu)$ 快速衰减，$K_*\asymp |k|$。按反向谱一节的图界，$P'\omega(\sqrt{2aP'}/q_j)$ 也有一致乘法界，因为 $x\omega(\sqrt{2a x}/q_j)$ 在 $[0,1]$ 的一阶导数一致有界。因此带误差为 $O_n(q_j^{-n})$，给 (4)。

还要在 $q_j$ 的尺度上使用单腿稿 (7)，而相位本身仍只有 $O(R)$。将 $V_j$ 按 (3) 分解，将 $\widehat F_*$ 按参考长度 $T=1,2,4,\ldots$ 分片，所得 $F_T$ 的任意固定半范数有 $C_N T^{-N}$ 上盖。对每个 $j,l,T$，单腿稿 (3) 以外波长度 $C l/R$ 和磁输入长度 $T/q_j$ 给
$$
       b_z\le A/R^2,\qquad
       |\Delta_y|\le A/R^2,\qquad A=C(1+l^2+T^2).
$$
此处常数与 $j$ 无关。图范数用 $\|\cdot\|_{(q_j)}$。单腿稿 (6) 中对 $k_z$ 积分用 $\|\widehat h_y\|_2$，可删去该式右端前面的 $q=q_j\sqrt{b_z}$。确实把质量积分上盖取到整个 $k_z$ 轴一致即可。于是对截断后的 $W_*$ 有
$$
           \|W_*\|_{(q_j)}\le C_N T^{-N}(1+A)^m\,2^{j\delta_+},
                                \qquad \delta_+=\beta-1/2 .
$$
各次 $\Delta_y$ 乘入按单腿稿 (9) 仍只多 $C^{n+1}(1+n)(A/R^2)^n$，因为 $q_j\ge R$。对外波仍用宽 $1/R$ 的 $Y$ 窗，故单腿稿 (9) 第一式在当前图中的上盖为 $C^{n+1}C_N l^{-N}2^{-j}$，前提仍是 $A\le R$。点型代价是 $C(1+A)^m q_j^\beta$。因此相位误差至多
$$
    C_N (1+A)^{m'} l^{-N}T^{-N}
                      R^{\beta-1}\,2^{-j(1-\beta-\delta_+)} .
$$
若 $A>R$，如单腿稿 (7) 的证明直接分别估计两个相位，用 $1+A$ 的固定幂支付 $R^{3/2}$ 即可。取充分大的 $N$，因 $1-\beta-\delta_+=3/2-2\beta>0$，可对三列求和，(4) 给 (1) 次式。相同估计不删相位时只需将 $R^{\beta-1}$ 换成 $R^\beta$，故每个固定 $R$ 的各配对也是绝对可和的。

## 尚缺的符号

在上述候选前提下，若每枚实际切线及一切分离横窗的非负实 $\eta$ 均使 (2) 的实部有非负上极限，则 (1) 给 $\int_0^1 P_X(r,w)\,dw\le0$ 于每个 $r>0$。按一阶角稿 (2) 所用的 t16w 选择链，即得完整 C。这里没有取得非负号。两槽各只涉及一枚磁点，第二槽另有一阶光向导数。外波仍含 $\Lambda^2$ 作用在剪切波上，不能视为纯自旋二。
