# 沿光线平移能量中心的平面极限

Lacia，ising-max-02。固定题定的一枚实际磁切线，正质量。另在零质量系数投影的陈述中取翻号奇逆权。用[矩阵极限 (1)–(6)](matrix.md)、[任意短带生成 (1)–(2)](wave.md)（8a8892d3）所列候选前提，03 [转轴公式 (1) 后][law]（Git blob bcefcad01490）及 t16w [频格 (2)–(6)][packet]（0bd55484）的纵窗办法。这里保留放大后**固定宽度**的纵横动量，没有取普通角行。

## 酉坐标与极限

取 $a=(E+p_1)/2,\ b=(E-p_1)/2,\ k=p_2,\ 4ab=k^2+M^2$，$Q=b(Y^2+\Lambda^2)$，$Y=i\partial_k$。$\mathcal K$ 是全内部空间，在相应场合取逆权直积分。取 $R\to\infty$，用适配标架的酉
$$
         (\mathcal T_R v)(x,k)
            = R^{-1/2}v^\sharp(R e^{x/R},k)
                   \quad \text{到 } L^2(dx\,dk;\mathcal K).
$$
用 $e^{i(Hx+Yk)}/(2\pi)$ 作二维 Fourier 核，记变换为 $\mathcal F$。定义
$$
  \begin{aligned}
    G(H,Y,\Lambda)&=\lambda_{\max}
         \begin{pmatrix} H^2& H Y\\ HY&Y^2+\Lambda^2\end{pmatrix},\\
    \mathcal D_l&=\{H^2+Y^2<l\},\qquad
    \rho_l(H,Y)^2=l-\frac{l Y^2}{l-H^2}\qquad ((H,Y)\in\mathcal D_l).
  \end{aligned}
$$
对任意 $l_R\to l>0$，有
$$
 \boxed{\begin{aligned}
   \mathcal F\mathcal T_R P_{R l_R}\mathcal T_R^*\mathcal F^*
       &\longrightarrow\mathbf1_{\{G\le l\}}
               =\mathbf1_{\mathcal D_l}\mathbf1_{\Lambda\le\rho_l},\\
   \mathcal F\mathcal T_R p_{R l_R}\mathcal T_R^*\mathcal F^*
       &\longrightarrow\mathbf1_{\mathcal D_l}\,
         \begin{cases}
          |z_{\rho_l}\rangle\langle z_{\rho_l}|/(B\rho_l^{2\delta}),
                                                        & B<\infty,\\
          0,                                             & B=\infty .
         \end{cases}
 \end{aligned}}                                                      \tag{1}
$$
都是强收敛。$P_l$ 是全方向二次光荷 $P$ 的低谱，$p_l$ 是该低谱内全部先积分系数的 Riesz 投影。第一行也逐切线使用，第二行只在[锥读数 (1)–(3)](trace.md)的逆权规范下使用。因 $H,Y$ 都有 Lebesgue 测度，二维公式中不再有单个门槛原子的例外。

## 固定方向的检验

方向由 $c=\cos(\theta/2),\ d'=\sin(\theta/2)$ 给出，取 $c\ne0$。转轴动量为
$$
      b_\theta=b c^2+a(d')^2-k c d',\qquad
      k_\theta=k(c^2-(d')^2)-2 c d'(a-b).
$$
从 $x,k$ 换到
$$
     X=b_\theta-Rc^2,\qquad K=k_\theta-2Rcd'
$$
并用权 $b_\theta^{-1/2}$ 化平 $db_\theta dk_\theta/b_\theta$。从 $\mathcal T_R$ 空间去此空间的换元等距及其伴随，强趋于线性换元的酉及其逆。极限坐标为
$$
       X=c^2 x-cd' k,\qquad
       K=2cd'x+(c^2-(d')^2)k,\qquad
       \det\frac{\partial(X,K)}{\partial(x,k)}=c^2 .
$$
证明先取紧质量、有限静止角及紧支光滑外波。位置和雅可比局部一致收敛，Wigner 相位由 03 角律稿中的
$((2bc-kd'+iMd')/(2bc-kd'-iMd'))^S$ 或其共轭给出，强趋一。这里 $b\sim R$。在稠密表上先得弱收敛，范数给强收敛，逆向用极限满射。角律稿的 $2ab$ 规范已换成 $4ab$。

在新坐标里
$$
       Q_\theta/R=(c^2+X/R)\big((i\partial_K)^2+\Lambda^2\big),
                                      \qquad X>-Rc^2 .
$$
其低谱强趋于将前因子换成 $c^2$ 的低谱，先在 $K$ 做 Fourier 变换即可。回到原平面并施 $\mathcal F$，所得为
$$
              \mathbf1_{\{(d'H+cY)^2+c^2\Lambda^2\le l\}} .
$$
故第一行中任何有界列的弱极限受所有这些约束，用可数稠密方向即得 $G\le l$。在极限算子中才作联合谱，尚未在任何有限 $R$ 上交换两根轴。对 $Z_{R l_R}=P_{R l_R}-p_{R l_R}$，若 $B<\infty$，则原适配坐标上另有逐点正交于 $z_{\sqrt{l_R e^{-x/R}}}$，见[普通角 (3) 后](shell.md)。弱极限正交于 $z_{\sqrt l}$。做 $\mathcal F$ 后再投到允许长度带，此即正交于 $z_{\rho_l}$。

## 在平面取小矩形

令 $\eta>0$ 小，取 $\chi$ 为一维 Schwartz 函数，其频率按核 $e^{2iut}$ 支在 $(-\eta,\eta)$，不要求偶。定义
$$
        D_R(b')=\chi(\sqrt{R b'}-R)+\chi(-\sqrt{R b'}-R).
$$
按逐轴传播，$D_R$ 在 $\sqrt P$ 上增加至多 $\eta\sqrt R$。$U_t$ 为 $U_t Q U_t^*=R Q$ 的推进，$t=\log R$。对在 $b=1$ 附近以 $L^2(dk;\mathcal K)$ 连续的固定输入 $v$，
$$
     \mathcal T_R\sqrt R D_R(b') U_t^* v
               \longrightarrow \chi(x/2)v^\sharp(1,k)
                                  \quad \text{强}.                   \tag{2}
$$
确实在输出 $b'=R e^{x/R}$ 时，推进前 $b=e^{x/R}$，$\sqrt{R b'}-R\to x/2$。在 $b$ 固定小邻域，$|\sqrt{R b'}-R|\gtrsim|x|$，第二项也有快降支配。邻域外可直接用 $\sqrt R$ 乘窗在该处的一致小量和 $v$ 的普通范数。若 $\chi$ 前乘固定标量相位或对 $v$ 加收敛于零的图范数误差，仍有相应的渐近式。这里所需图范数仅是普通范数加 $1/2\le b\le2$ 的外波二次范数上确界。

在 (2) 的波上再乘[矩阵稿 (3)](matrix.md) 的 $A_{\alpha,R}$，参数取固定 $h\ne0,w,\sigma$ 和 $\lambda=h+\alpha/R$。在固定 $x,k,M$ 上
$$
     2\operatorname{sgn}(\lambda)\sqrt R\sqrt{H_{\rm mat}
                                  \pm\lambda\sigma M}
       =2hR+2\alpha+h x+w k\pm\sigma M+o(1)
$$
其中 $H_{\rm mat}$ 是该稿的 $H$。因为 $b'=R+x+o(1)$，$a'=O(1/R)$。于是取 $\alpha=0,\pi/4$，合成为
$$
        e^{-2ihR}(A_{0,R}-i A_{\pi/4,R}),
$$
所给额外因子强趋于 $e^{i(hx+wk)}\cos(\sigma M)$。只用有界乘子支配收敛。换成相同组合的 $C_{\alpha,R}$ 时余弦换成一，$A-C$ 给余弦减一且保持零质量系数全消。用矩阵稿 (4) 后的预算，若输入 $v$ 有有限共同上端、单轴 $Q\le q$ 且
$$
           \eta+\sqrt q+g(h,w,\sigma)<\sqrt l,\qquad
         g(h,w,\sigma)=\left\|\begin{pmatrix}h&0\\w&\sigma\end{pmatrix}
                                                          \right\|_{\rm op},
                                                                    \tag{3}
$$
则这些波最终属于 $P_{R l_R}$。若输入系数为零或用了 $A-C$，则最终属于 $Z_{R l_R}$。这里 $D_R$ 是 $\sqrt{b'}$ 的偶整窗，有限共同带上的系数相乘见 t16w 标量纤维稿的证明。

## 先取纵迹再用任意短带

在 $\widehat v(1,Y)$ 这一槽取 $|Y|<\eta'$ 内的光滑标量窗乘一个内部向量 $u\in L_a$，其中 $a^2+(\eta')^2<q$。要系数为零时取 $u\in N_a$，见[短带生成 (2)](wave.md)。先在 $b=1$ 附近乘取值一的光滑截窗，仍保严格预算。在第二种情形，该波属于 $\mathcal Z_{Q,q}$，因 $N_a$ 在较大带的系数核内。对普通波用 12 锐带，对核用 t16w 两个递增空间，先得普通范数的逼近。为使 (2) 可用，按[频格稿 (6)][packet]先在纵推进群作小光滑卷积。卷积将普通误差控制到 $\log b$ 的一次 Sobolev 误差，门槛稍放宽，保全零系数及各项共同有限谱。对原截窗波撤卷积有图范数收敛。全过程费用在 (3) 留严格余量，不需先对 $u$ 施质量截断。

因此以 $(-h,-w)$ 为中心的足够小矩形上，可用普通直积标量窗，乘内部 $\cos(\sigma M)u$，$u\in L_a$。对核可用 $u\in N_a$ 的同类测试，以及 $u\in L_a$ 的 $(\cos(\sigma M)-1)u$。两个坐标窗都可任意缩小，负号来自所取 Fourier 核。

在 $\mathcal D_l$ 任一中心 $(-h,-w)$ 且 $h\ne0$，取 $r'<\rho_l(-h,-w)$。则 $|\sigma|\le r'$ 时 (3) 中的 $g$ 严格小于 $\sqrt l$，且余量统一。故可固定一枚小矩形及共同正数 $a$，再使用短带生成 (1)、(2)。在此矩形上可强逼近全部标量二次函数乘 $L_{r'}$ 或 $N_{r'}$ 的向量。对有理 $r'$ 用可数开覆盖，$\{H=0\}$ 是零测集。令 $r'$ 从内逼近各点的长度上端，得全部目标空间。于是 $P$ 与 $Z$ 分别有强逼近和弱上盖，按普通角稿末段取正交投影强极限，再相减即得 (1)。

[law]: ../../20261211-ising-c4-03-even-channel/shell/law.md
[packet]: ../../20261211-conformal-locality/disk/packet.md
