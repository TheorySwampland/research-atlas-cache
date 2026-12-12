# 盘模生成元和实时间误差的非零系数

Lacia，ising-max-02。采用[反向截锥条带 (1)–(4)](strip.md)（Git blob d28c6a5baca4）、[反向零旋转 (1)–(5)](tilt.md)、[每个非空带 (1)–(4)](shell.md)、[单位和推进换元 (4)](diameter.md)、[全自旋短带 (1)](../glancing/uniform.md)和各自的候选前提。下面只用开盘及其一个包含。对照[对数时间窗 (1)–(2)](../isolate/limit.md)（1abc307342e2）、[Laurent 消项 (1)、(6)](../front/laurent.md)（481db8e3fa2f）。这里不预设误差有幂次速率。

## 移动的真实磁测试

固定模型为三维最近邻单位耦合、精确临界、零场、无限自由态。先固定一枚实际切线 $Y$，$c\downarrow0$ 时在 $X=Y_c=\sigma_{\log c}Y$ 上看直径 $1/c$ 的相切盘 $D_c$。令 $W$ 为切楔。记 $U_O(t)=e^{itK_O},\ K_O=-\log\Delta_O/(2\pi)$。以下 $\eta_X=e^{-a-b}\Phi_X$，$A,B$ 为[两投影稿](hankel.md)的荷，不含 $c$。记
$$
     E_X(c)=(K_W-K_{D_c})\eta_X-c(A+B)\eta_X .
$$
取 $Y$ 上的单磁测试 $w$，在反向标架 $(a,n,m)$ 中光滑紧支于 $a,m>0,\ n\ne0$。这里 $n$ 为 $k/a$ 的 Fourier 频率。将 $w$ 按直径稿 (4) 搬到 $X$，记为 $W_c w$。即 $b=c^2 b',\ k=ck',\ m=cm'$，$a=a',\ n=n'/c$，撇为 $Y$ 的量。定义
$$
          L_Y(w)=\langle w,A_Y e^{-a}\Phi_Y\rangle .
$$
在 $Y$ 上按有限 $b$ 段求和，因 $m$ 离零，$b$ 有正下界，大端则 $w$ 有任意幂快降。则某个共同 $\kappa>0$ 下有
$$
 \boxed{\qquad
       \frac{\langle W_c w,E_X(c)\rangle}{c\,g_X(1/c)}
                      =-L_Y(w)+O_w(c^\kappa).
 \qquad}                                                            \tag{1}
$$
特别 $L_Y$ 在全体此类测试上为零等价于 $Y$ 全场律伸缩固定。事实上在任一指定的非空开段 $I\Subset(0,\infty)$ 中取 $n$ 就足够。对 $Y$ 未固定，给定此开段，投影到 $X$ 上真实单磁波中 $n\in I/c$ 的 $E_X(c)$ 有严格正的 $c\,g_X(1/c)$ 阶范数下盖。

这里 $A+B$ 及两模对数差都可在该波上作普通向量。并未由 Laurent 消项稿取无穷小参数的生成元导数。若对真实模型能有
$$
             \sup_{X\text{ 实际}}\|E_X(c)\|=o(c^{1+\beta})
$$
沿某列成立，或在上述一段单磁投影上有同样上盖，就得全部实际切线固定而有 C，见[量词与慢漂移](../glancing/family.md#全格距混合矩及正归一化)。该上盖未证。

## 实模时间

令
$$
 \begin{aligned}
   Z_X(c,t)&=U_W(-t)U_{D_c}(t),\\
   P_A(c,t)&=\exp\big(i c(e^{-t}-1) A\big),\\
   P_B(c,t)&=\exp\big(i c(1-e^t) B\big),\\
   D_X(c,t)&=\big(Z_X(c,t)-P_A(c,t)-P_B(c,t)+1\big)\eta_X .
 \end{aligned}
$$
$P_A,P_B$ 各自是相应单侧截锥的精确相对酉。任给 $0<\theta<1,\ C<\infty$，取
$-(1-\theta)\log(1/c)\le t\le C$，写 $p=c(e^{-t}-1)$。有
$$
 \boxed{\qquad
      \frac{\langle W_c w,D_X(c,t)\rangle}{g_X(1/c)}
             =-i p L_Y(w)+O_{w,C,\theta}\big(p^2+c^{1+\kappa}\big).
 \qquad}                                                            \tag{2}
$$
也可把 $P_A+P_B-1$ 换成 $1+i p A+i c(1-e^t)B$，此时误差中不需 $p^2$。例如 $t=-(1-\theta)\log(1/c)$ 时，主项倍率为 $c^\theta-c$。选取 $0<\theta<1-\beta$，若有共同 $O(c)$ 的普通误差上盖，即使只在该枚时间、上述一段投影和一条共同序列上，也足以得完整 C。这里比较的是同一真实磁输入的两个单侧酉之**和减一**，没有使用乘积误差和加法误差的等价。

## 盘项

取从 $X$ 到 $Y$ 只换单位的酉 $V_c$，有
$$
      V_c\eta_X=g_X(1/c)e^{-c(a+b)}\Phi_Y,\qquad
      W_c^*=U_W(\log c)V_c .
$$
第一式用 $K_X(1/c)K_Y(c)=1$，第二式直接检查两光动量的倍率。$V_c$ 使 $K_{D_c}$ 变成 $Y$ 上的 $K_{D_1}$。因此
$$
    \frac{\langle W_c w,Z_X(c,t)\eta_X\rangle}{g_X(1/c)}
        = \langle w,U_W(-s)U_{D_1}(s+\log c)\eta_c\rangle,
    \qquad s=t-\log c,\quad \eta_c=e^{-c(a+b)}\Phi_Y .
$$
在上述时间窗 $s\ge\theta\log(1/c)$。由条带稿 (1)、(3)，这整个读数及任意固定阶实时间导数都有 $O_{w,n,\theta}(c^n)$，$n$ 任意。$t=0$ 的一次导数给模对数差，零次给恒等算子读数。

## 两侧荷

$W_c^*\eta_X/g_X(1/c)=\zeta_c=e^{-a-c^2 b}\Phi_Y$。在 $Y$ 上 $A$ 不变，$B$ 的倍率为 $c^{-2}$。有
$$
       \langle w,A\zeta_c\rangle=L_Y(w)+O_w(c^2),\qquad
       \langle w,B\zeta_c\rangle=O_w(c^{2+\kappa}).                  \tag{3}
$$
第一式因 $A$ 保持 $b$，以 $c^2 b$ 控制指数差，大端 $w$ 的快降足够。在 $b\asymp L^2$ 上，$A^j e^{-a}\Phi_Y$ 的普通范数对任意固定 $j$ 至多 $C_j g_Y(1/L)$，按直径稿 (5) 后的换元到 $b$ 单位带即可。因而对实 $p$，
$$
   \langle w,(e^{ip A}-1)\zeta_c\rangle
                   =i p L_Y(w)+O_w(p^2+|p|c^2).
$$

第二式在反向 $a$ 标架计算。$a,m$ 均留在正紧片，$k$ 的测试为 Schwartz，且对每个 $a,m$ 关于 $k$ 的积分为零。令 $v=c^2/(2a)$，$H_v=J_Y^*\Lambda_-^2 J_Y[e^{-v m^2}]$。由[全自旋首项推导](head.md#证明)的 (4) 前一式，在上述质量片有
$$
       H_v=4v A_Y(v)+O(c^{2+\kappa})\quad\text{于磁二次范数}.
$$
这里 $A_Y(v)$ 是有界的端点标量，取任一短带允许的 $\kappa>0$。单磁两适配标架由反射识别，故同一上盖可用。直接微分给
$$
     \sqrt2\,\Pi B\zeta_c
       =e^{-a-vk^2}\left[c^2(1-c^2 k^2/a)e^{-v m^2}+a H_v\right].
$$
扣去 $e^{-a}c^2(1+2 A_Y(v))$ 后，测试只花 $O_w(c^{2+\kappa})$，而被扣者与测试正交。这就得到 (3)。在原单位 $B^2\eta_X$ 范数一致有界，$c(1-e^t)$ 至多 $C'c$，故 $P_B$ 的二阶 Taylor 误差除以 $g_X(1/c)$ 后只花 $O(c^{2-\beta})$。必要时减小 $\kappa$ 使 $\kappa<1-\beta$。合并各项即 (1)、(2)。

最后 $L_Y(e^{-a}w)$ 正是[全带稿 (3)](shell.md)的 $F_Y$ 在此测试上的配对除以 $\sqrt2$。$e^{-a}$ 在任一紧片可逆。由该稿的无开隙及固定判据得到所述等价。对 $Y$ 固定时，(1)、(2) 中移动测试的指定系数消失，这不宣称余下所有非磁分量同样有给定幂次上盖。
