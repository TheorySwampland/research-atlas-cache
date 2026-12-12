# 点源有界变换后的能量值与固定域解析型

固定实际切线和一处面点。取[主端的有界变换 (1)–(4)](../line/domain.md)、[压强 (1)–(4)](../line/pressure.md)与[复短时 (1)–(2)](complex.md)及其候选输入。内积对第二项线性，$\mathcal H=L^2(\pi)$，$H$ 为无源时间生成元。写
$$
      \mathcal H^s=\operatorname{Dom}(I+H)^s,\qquad
      R=\int_0^\rho B_x(u,u)\,du,\qquad J_b=I-bR,\qquad D_b=J_b^{-1}.
$$
对偶为 $\mathcal H^{-s}$，由 $\mathcal H$ 的内积配对。预定 $M>0$，截断 $0<\rho\le1$ 足够小使 $M\|R\|<1$。下文 $|b|<M$，对实 $b$ 用 $\mathcal E_b(u,w)$ 表有源能量型 $\langle H_{x,b}^{1/2}u,H_{x,b}^{1/2}w\rangle$。

## 固定型域

任取
$$
                    \max(\beta/2,2\beta-1)<\gamma<1/2 ,
$$
其中 $1/2<\beta<3/4$ 为滑动幂上端。有算子范数全纯的族 $L_b:\mathcal H^\gamma\to\mathcal H^{-\gamma}$，$L_{\bar b}=L_b^*$，满足
$$
 \boxed{\begin{aligned}
   \mathcal E_b(D_b v,D_b w)&=\mathcal E_0(v,w)+\langle v,L_b w\rangle
          &&(b\text{ 实},\ v,w\in\mathcal H^{1/2}),\\
   L_0&=0,\qquad L'_0=-B_x(\rho,\rho).
 \end{aligned}}                                                     \tag{1}
$$
$D_b$ 恰把 $\mathcal H^{1/2}$ 送满有源型域。特别
$$
 \boxed{\quad
    P_X(b)=
     \inf_{0\ne v\in\mathcal H^{1/2}}
             \frac{\|H^{1/2}v\|^2+\langle v,L_b v\rangle}
                  {\|D_b v\|^2}
                             \qquad (b\text{ 实}).
       \quad}                                                       \tag{2}
$$
分母必须保留。$\langle v,L_bv\rangle$ 对无源能量是一致无穷小型扰动，因为 $2\gamma<1$。这没有给原来两份未变换的能量域一个非零公共向量，也未断言下确界随强度解析。

## 由半群二幂差恢复能量

定义
$$
   G_t(b)=(I-S_b(t))D_b,\qquad
   F_t(b)=D_b(I-S_b(t))D_b/t,\qquad
   U_t(b)=F_t(b)-F_t(0).
$$
以下各式对任一较小闭强度盘一致。取 $\delta$ 满足
$$
        \beta-\gamma<\delta<\min(\gamma,1-\beta).
$$
此区间非空正是 $\gamma$ 的要求。由[有界变换](../line/domain.md)，$R:\mathcal H\to\mathcal H^\delta$ 有界，故 $D_b=I+b R D_b$ 从 $\mathcal H^\gamma$ 到 $\mathcal H^\delta$ 有界。对 $0<t<\rho/2$ 有
$$
 \begin{aligned}
     G_t(b)-G_t(0)
       &=\big[b((I-P_t)R-A_x(t))-
                           (S_b(t)-P_t-bA_x(t))\big]D_b ,\\
     \|G_t(b)-G_t(0)\|_{\mathcal H^\gamma\to\mathcal H}
       &\le C |b|\, t^{1-\beta+\delta},\\
     \|G_t(b)\|_{\mathcal H^\gamma\to\mathcal H}
       &\le C t^\gamma .
 \end{aligned}                                                      \tag{3}
$$
第二行用该稿 (4) 的一次消去和[复短时 (1)](complex.md)，有 $a(t)^2\lesssim t^{2-2\beta}$，且 $2-2\beta>1-\beta+\delta>1/2$。第三行再用无源谱定理。为套用复短时只须 $t$ 足够小，固定正时间的紧区间由 (2) 的算子上盖补足。

现在用精确恒等式
$$
  F_t(b)-F_{2t}(b)
     =\frac{G_t(\bar b)^*G_t(b)}{2t}.
$$
由 (3)，在 $\mathcal H^\gamma\to\mathcal H^{-\gamma}$ 范数下，
$$
       \|U_t(b)-U_{2t}(b)\|
            \le C |b|\, t^\eta,\qquad
               \eta=\gamma+\delta-\beta>0 .
$$
对任意足够小的 $T>0$，定义
$$
 \boxed{\quad
 L_b=U_T(b)+\sum_{n=1}^\infty
    \frac{G_{t_n}(\bar b)^*G_{t_n}(b)-G_{t_n}(0)^*G_{t_n}(0)}{2t_n},
                    \qquad t_n=2^{-n}T .
     \quad}                                                        \tag{4}
$$
级数按上述算子范数绝对收敛，且紧盘上一致，故全纯。截断在 $t_n$ 给出的误差至多 $C|b|t_n^\eta$。实 $b$ 时 $D_b\mathcal H^{1/2}=\operatorname{Dom}H_{x,b}^{1/2}$。对 $v,w\in\mathcal H^{1/2}$ 用两次谱定理得 (1) 首行。因此对任意两个 $T$ 值，实轴上所得 $L_b$ 在稠密的 $\mathcal H^{1/2}$ 上配对相同，随即对整个复盘相同。以 $T=t$ 或在二幂列间变动首项，得到 $\|U_t(b)-L_b\|\le C|b|t^\eta$。由[压强稿](../line/pressure.md)的全空间谱底识别得 (2)。

## 一阶精确值

对零点求导，得到
$$
     t F'_t(0)=R(I-P_t)+(I-P_t)R-A_x(t).
$$
前两项的和恰为
$$
       R-P_t R P_t + (I-P_t)R(I-P_t)
       =\int_0^t B_x(u,u)\,du-\int_\rho^{\rho+t}B_x(u,u)\,du
                      +(I-P_t)R(I-P_t).
$$
先在 $P_s\mathcal H$ 中两向量上配对，$s>0$。按[有界变换 (1)](../line/domain.md)中 $B_x$ 的拼接与范数连续性，第一段和 $A_x(t)=\int_0^t B_x(u,t-u)\,du$ 之差除以 $t$ 趋零。末项除以 $t$ 后同样趋零。余下恰为 $-B_x(\rho,\rho)$。由 (4) 的紧盘一致性及此类向量在 $\mathcal H^\gamma$ 中稠密，得 (1) 次行。

## 对比不同截断

将 $R,J_b,D_b,L_b$ 的上截断写在括号内。若 $0<\rho,\sigma$ 均可用，置 $T_b=J_b(\sigma)D_b(\rho)$，则 $T_b-I=b(R(\rho)-R(\sigma))D_b(\rho)$。因两个正截断之间的积分保留正时间，$T_b-I$ 从 $\mathcal H$ 有界映入每个 $\mathcal H^s$。在 $\mathcal H^{1/2}$ 上
$$
     \mathcal E_0(v,w)+\langle v,L_b(\rho) w\rangle
        =\mathcal E_0(T_{\bar b}v,T_b w)
                        +\langle T_{\bar b}v,L_b(\sigma)T_b w\rangle .
$$
对实 $b$ 这是同一能量值的两种坐标，再按强度全纯延拓。此式可在每个固定的截断处使用，不要求 $R$ 在零点对 $\mathcal H^{1/2}$ 范数连续。
