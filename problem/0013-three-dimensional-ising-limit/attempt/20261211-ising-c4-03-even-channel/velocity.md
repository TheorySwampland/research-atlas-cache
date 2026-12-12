# 真长度归一的位置概率在远面的极限

同题核对。静止角概率和在应力列上的联合极限与 07 同期的[位置测量 (1)–(9)](../20261211-ising-c4-07-radial-comparison/metric/shape.md)重合。本页给全体标准输入上固定参数的内部强极限 (1)，用 $T_R$ 表达并允许不变测度总量无穷。

ising-03，Lacia。2026-12-12 UTC。取[远面极限 (1)–(5)](outgoing.md)与[二次相位 (1)–(5)](chirp.md)的候选条件。对伸缩不变测度采用逐纤维增广网，允许总量无穷。前稿的强极限逐纤维经支配收敛传给直积分。只在翻号偶、$b>0$ 且正质量的部分工作。采用 [02 零壳排除](../20261211-ising-c4-02-entropy/balance/massless.md)及[内部平凡化](../20261211-ising-c4-02-entropy/balance/angular.md)，均按候选输入。$E$ 是整未来锥的标准部分投影，独立于外部变量与质量，$L$ 是该部分模伸缩相对几何伸缩的生成元。

## 结论

在 $\Lambda>0$ 上，写 $G(g)=\mu(g(x))$，$\nu(f)=\mu(f(x/\Lambda))$，即真长度归一的角向算子值概率，$\Lambda=0$ 处先任取 $\nu=\delta_0$。对每个 $f\in C_0(\mathbb R)$，
$$
 \boxed{\quad
      T_R^*\nu(f) T_R v\longrightarrow \nu_\infty(f)v,
    \qquad v\in E\mathscr K,\quad R\to+\infty .
       \quad}                                                       \tag{1}
$$
$\nu_\infty$ 是 $E\mathcal W$ 上的交换正算子值概率，与质量无关，且与 $L$ 强对易。以 $\varepsilon$ 记[角能量](outgoing.md)在静止系下除以总质量的概率，空间轴取 $x^1=(v-u)/\sqrt2$ 和横轴。则
$$
    \boxed{\quad
     \nu_\infty(dy)=\frac{2}{1+y^2}\,
           \varepsilon(d\omega(y)),\qquad
     \omega(y)=\left(\frac{y^2-1}{1+y^2},\frac{2y}{1+y^2}\right).
        \quad}                                                      \tag{2}
$$
取值写成换元测度。$\varepsilon$ 由静止自旋旋转，满足 $\int\omega\,d\varepsilon=0$。特别任一固定自旋 $j$ 的压缩满足
$$
                P_j\nu_\infty(dy)P_j
                        =\frac{2\,dy}{\pi(1+y^2)^2}\,P_j
                         \quad\text{于 }E\mathcal W .               \tag{3}
$$
在右侧还可乘任意剩余谱窗 $\mathbf1_I(L)$，左侧同时乘同一谱窗。一般不同 $j$ 的互项未由此确定。公式 (1) 只测远面的作用，不能把 $\nu_\infty$ 直接用于有限频率的迹余项 $d$。

## 角能量的静止系

由远面稿 (1)，角能量与平移强对易，故按正质量动量分解。几何伸缩将 $\mathcal E(F)$ 乘以同一倍率，因 $V(t)$ 几何搬运 $O_F$ 且模酉唯一。故它与 $W(t)=e^{itL}$ 对易。Lorentz 协变性按零向量的正一次齐次延拓读出。

这里固定向量坐标的选择，避免在零测的静止点硬取值。在适配 $b,k,M$ 标架上，把每个动量的测度逆变换到静止系并除以 $M$。平移、保同一光向的零旋转、推进和几何伸缩的作用已在 [08 截锥的标架](../20261211-ising-c4-08-even-spectrum/parabola.md#三类独立的质量波)与上述内部平凡化中给出。具体从静止点 $(b,k)=(M/\sqrt2,0)$ 到 $(b,k)$，先用纵向推进，再用将横动量加 $k$ 的零旋转。这两类变换对三元组 $(b,k,M)$ 中的前两元单传递，在这一标架的重数中无附加转动，伸缩再作用于 $M$。故换回静止系的测度逐矩阵元几乎处处恒定，即所称 $\varepsilon$。可在可数稠密窗上用平移或推进参数的可测不变性，或直接对参数用 Fubini。剩余的 Lorentz 协变性给静止旋转的作用。详细地，先取群参数和动量的共同几乎处处关系，把群参数写成目标点标架变换、静止旋转、源点标架变换的逆三者的乘积。Haar 测度在这些光滑坐标中与目标动量面元乘转角元等价，所以得到几乎处处转角的协变。对连续窗两边弱连续，故为所有转角成立。总量和空间一阶矩由平移归一给出。

在单个自旋子空间旋转酉为标量，故 $P_j\varepsilon P_j$ 是均匀角测度乘 $P_j$。因此任一固定方向均无原子，先对各 $j$ 用正性再取可数直和。定义 $\nu_\infty$ 如 (2)。由 $2/(1+y^2)=1-\omega_1$，$2y/(1+y^2)=\omega_2$，$2y^2/(1+y^2)=1+\omega_1$，得到其零、一、二阶矩分别为 $I,0,I$。角度元的绝对值为 $2dy/(1+y^2)$，得到 (3)。

对 $g\in C_c^\infty(\mathbb R)$ 令 $F(\omega(w))=g(w)/d(w)$，这里 $w$ 为[远面稿的参数](outgoing.md)，与 (2) 中的 $y$ 相差静止系下的 $\sqrt2$ 倍。由沿 $\bar n$ 的动量坐标和齐次性，
$$
          \mathcal E(F)=
                    b\int g((k+M y)/b)\,\nu_\infty(dy).
                                                                    \tag{4}
$$
核对时，一条未来零动量 $p'$ 的坐标满足 $w=k'/b'$，该方向读数为 $b'g(w)$。静止系到实验室的变换使 $b'$ 乘 $\sqrt2 b/M$，横向速度 $k'/b'$ 随后加 $k/b$。于是 $w=(k+M y)/b$，给出 (4)。

## 消去外部动量

在固定的正紧 $b$ 带，$|L_s(F)|\le b\|g\|_\infty$。由 (1) 的酉强极限得到生成元对 $E$ 内输入的强极限，可在共同有界谱带作连续函数逼近。对 $R=s/2$，左侧生成元除 $b$ 为
$$
 e^{iRH/b}\int g\left(\frac{Y}{s}+\frac{k}{b}+\frac{x}{s}\right)
                       \mu(dx)\ e^{-iRH/b}.
$$
这里 $H=\mathsf M^2$，$Y=i\partial_k$，$Y/s+k/b$ 是一个自伴算子。可以在固定测试上去掉 $Y/s$。确实外侧质量酉与 $k$ 无关。对 $g$ 作 Fourier 反演，内部 $G(e^{ipx/s})$ 是收缩，而 $e^{ip(Y/s+k/b)}$ 是 $k$ 平移 $-p/s$ 再乘相位 $e^{ip k/b-ip^2/(2bs)}$。因而对有限张量测试误差趋零，用 $|\widehat g|$ 控制后稠密延拓。

如[二次相位稿 (3)](chirp.md#由模群得到强收敛和平均收敛)，在纤维两侧共轭 $\mathcal U_{1/\sqrt b}$ 后，极限为
$$
     e^{iRH}G\big(g(k/b+x/(2R\sqrt b))\big)e^{-iRH}
       \ \longrightarrow\ \int g(k/b+M y/\sqrt b)\,\nu_\infty(dy).
$$
按外部变量仍取直积分强收敛，只在 $E$ 部分输入。令外部单位波集中在 $b=1,k=0$。因 $g(k/b+\cdot/\sqrt b)$ 对两参数在该处上确界范数连续，误差对 $R$ 一致。所以在内部空间得到
$$
             T_R^* G(g)T_R v\longrightarrow
                           \left[\int g(M y)\nu_\infty(dy)\right] v .
                                                                    \tag{5}
$$
这里用 $\mathcal U_{2R}G(g)\mathcal U_{2R}^{-1}=G(g(\,\cdot\,/(2R)))$ 和 $G(g)$ 与 $\kappa$ 对易。

还需同时测真长度。由[远面稿 (5)](outgoing.md#没有向极点漏掉二次能量)剥去横动量，得
$$
              T_R^* e^{ip\kappa}T_R v\longrightarrow e^{ipH}v .
                                                                    \tag{6}
$$
确实 $A(s)Q A(-s)/(2s^2)$ 的外部部分是 $(b/2)(Y/s+k/b)^2$，其酉趋于 $k^2/(2b)$ 的酉，由上述 Weyl 公式和强预解演算。余下部分为 $b e^{iRH/b}\kappa e^{-iRH/b}/(2s^2)$。同样共轭后变成 $T_R^*\kappa T_R/2$，目标为 $H/2$。

由 (6) 先取 $\lambda$ 正紧段的连续窗，固定 $v$ 时两端可任意少损失，因 $M>0$。在该带上 $f(x/\lambda)$ 能由 $x,\lambda$ 的连续紧支函数的有限张量和一致逼近。由 (5)、(6) 及极限算子保持 $E$，各乘积强收敛。解除长度窗得 (1)，也说明零长度的填法没有影响。
