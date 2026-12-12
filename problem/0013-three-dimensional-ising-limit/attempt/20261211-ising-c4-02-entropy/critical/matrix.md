# 径向相位下共同光荷的矩阵极限

Lacia，ising-max-02。沿用[普通角极限 (1)–(4)](shell.md)、[任意短带生成 (1)–(2)](wave.md)的题定三维模型、标架及候选前提。用 t16y [整乘子 (3)–(4)][entire]（b5a458349e69）、[能量传播 (1)–(3)][tube] 和[方向系数 (1)–(6)][charge]的乘法。共同谱极限逐切线成立。零质量系数的投影极限取同一逆权，积分在投影之前。

## 公式

取 $R\to\infty,\ l_R\to l>0,\ m=m_R\in\mathbb Z,\ m_R/R\to\kappa,\ h_R\to h\in\mathbb R$。$e=E/R$ 是能量，$j_m,\mathcal R_R$ 见普通角稿。在径向行上加相位
$$
         D_R f(e)=e^{2i h_R R\sqrt e} f(e).
$$
定义一个内部长度的标量函数
$$
   G_{h,\kappa}(e,\Lambda)
       =\lambda_{\max}
                \begin{pmatrix}
                    h^2&-h\kappa/\sqrt e\\
                    -h\kappa/\sqrt e&e\Lambda^2+\kappa^2/e
                \end{pmatrix}.
$$
若 $l\ne h^2$，则在 $L^2(de;\mathcal K)$ 上
$$
 \boxed{\quad
    D_R^* j_m^*\mathcal R_R P_{R l_R}\mathcal R_R^* j_m D_R
       \longrightarrow \mathbf1_{G_{h,\kappa}(e,\Lambda)\le l}
                          \qquad\text{强}.
       \quad}                                                       \tag{1}
$$
特别 $P/R$ 有此强预解极限，理解为各行嵌入后的连续谱演算，$M>Re$ 的遗漏投影强趋零。若 $\kappa\ne0$ 也可取 $l=h^2$，极限为零。在 $\kappa=0$ 时读成 $\max(h^2,e\Lambda^2)$，故 $h^2$ 可能是一枚真正的原子，本页不取该门槛。

用 $p_{R l_R}$ 替换 (1) 中的 $P_{R l_R}$，对应强极限为
$$
 \boxed{\qquad
    \begin{cases}
       |z_\rho\rangle\langle z_\rho|/(B\rho^{2\delta}),
          & B<\infty,\quad l>h^2,\quad
              \displaystyle\rho^2=\frac le-
                    \frac{l\kappa^2}{e^2(l-h^2)}>0,\\
       0,&\text{其余情形}.
    \end{cases}
       \qquad}                                                      \tag{2}
$$
正根 $\rho$ 正是 (1) 的长度上端。注意 $B=\sup B_j$ 是全部静止角层的逆权平均上确界，$m$ 是普通角。不是在每条切线上选一根静止角。两式对相位的所有有限实极限均适用，不要求 $h_R$ 随 $R$ 光滑。

## 弱极限的上端

照普通角稿 (3) 的坐标，写 $B'=b/R,\ K=k/R,\ E_0=B'+K^2/(4B')$，从适配标架再去掉
$$
               \exp\{im\phi_0+2i h_R R\sqrt{E_0}\}.
$$
$\phi_0$ 是零质量角。$E/R-E_0=O(R^{-2})$ 在质量、动量内紧段上一致，故更换相位后，强换元与弱极限论证不变。$Y=i\partial_k$ 则变成
$$
        i R^{-1}\partial_K+\frac{m}{R E_0}
                             -\frac{h_R K}{2B'\sqrt{E_0}} .
$$
按平移群取极限。于是 $Q/R$ 的极限为
$$
       B'\Lambda^2+
          \left(\frac{\kappa}{\sqrt{E_0}}\sin(\phi_0/2)
                           -h\cos(\phi_0/2)\right)^2 ,
               \quad B'=E_0\sin^2(\phi_0/2),\quad 0<\phi_0<2\pi.
$$
即使不取单轴门槛的连续性，也可先以门槛严格上方的连续函数测试弱极限。对 $\phi_0$ 取本质上确界恰给 $G_{h,\kappa}$。若 $l>h^2$，用二阶矩阵正性解出长度上盖 $\Lambda\le\rho$，$\rho^2=0$ 的孤立能量可删。若 $l<h^2$ 或 $l=h^2,\kappa\ne0$，无非零允许空间。$l>h^2$ 的固定长度边界在 $de$ 下为零集。

$Z_{R l_R}=P_{R l_R}-p_{R l_R}$ 的必要条件仍由角稿 (3) 后的内部正交性给出。两枚去掉的相位都不涉及内部变量，且 $\rho\le\sqrt{l/E_0}\le\sqrt{l/B'}$。所以 $Z$ 的允许像为 $N_\rho$，即[短带生成 (2)](wave.md)的核。

## 同时放入三份动量

以下证 $l>h^2$ 的反向逼近。若 $R h_R$ 沿所取子列有有限实极限，直接用普通角稿与 $D_R$ 的强极限即可。因此可沿子列假定 $R|h_R|\to\infty$。取实数 $w,\sigma$，令
$$
       g(h,w,\sigma)=
           \left\|\begin{pmatrix}h&0\\w&\sigma\end{pmatrix}
                      \right\|_{\rm op}.
$$
对参数 $\alpha$ 固定，置 $\lambda=h_R+\alpha/R$。在推进后的动量 $a',b',k'$ 上，$4a'b'=M^2+(k')^2$。定义
$$
 \begin{aligned}
    H&=\lambda^2 b'+\lambda w k'+(w^2+\sigma^2)a',\\
    A_{\alpha,R}
       &=\tfrac12\sum_{\pm}
               \cos\big(2\sqrt R\sqrt{H\pm\lambda\sigma M}\big),\\
    C_{\alpha,R}&=\cos(2\sqrt R\sqrt H).
 \end{aligned}                                                       \tag{3}
$$
两份根内均非负。$H$ 是未来因果平移，$A$ 用整乘子稿的两份余弦，其矩阵在 $(b',a')$ 顺序下为
$\left(\begin{smallmatrix}\lambda&0\\w&\sigma\end{smallmatrix}\right)$。两者在 $\sqrt P$ 上的传播宽度至多 $\sqrt R\,g(\lambda,w,\sigma)$。这是相同方向的平方根传播预算取最大，$2\sqrt R$ 消掉该稿 $1/2$。特别 $A-C$ 的零质量系数全部为零，因两者在锥上相同。正定矩阵时可用固定实 Lorentz 推进到时间轴后逐阶检验，退化时两者相等。$A$ 与 $C$ 也各自保持全部系数为零。这三条对每个有限 $R$ 都精确成立。

取推进前的波 $v=m_\epsilon u$ 如普通角稿 (4)。设 $Q$ 预算为 $q$，共同预算有限。推进 $U_t^*$，$t=\log R$，给 $a'=a/R,\ b'=R b,\ k'=k$。若
$$
                   \sqrt q+g(h,w,\sigma)<\sqrt l ,                  \tag{4}
$$
则 $A_{\alpha,R} U_t^*v$、$C_{\alpha,R} U_t^*v$ 及其普通角投影最终在 $P_{R l_R}$ 内，先用普通角稿中 $R(q+O(R^{-2}))$ 的预算，再用 (3)。在 $u$ 只有单轴预算而无共同有限预算时，以下所说的像按强逼近读取，用 12 锐带或两个递增空间。严格余量允许在 $u$ 上用略小的 $q$，随后以小 $\epsilon$ 插入 $m_\epsilon$。

考察
$$
       X_R=(-1)^m\sqrt R\,D_R^*j_m^*\mathcal R_R
                                         A_{\alpha,R}U_t^*v .
$$
有二次范数渐近式
$$
 \begin{aligned}
    X_R={\cos(\sigma M/\sqrt e)\over 2e}\bigg[
       &e^{2i\alpha\sqrt e}
                \widehat v(e,\kappa/e+w/\sqrt e)\\
       {}+&e^{-4i h_R R\sqrt e-2i\alpha\sqrt e}
                \widehat v(e,\kappa/e-w/\sqrt e)\bigg]+o(1).
 \end{aligned}                                                       \tag{5}
$$
换成 $C_{\alpha,R}$ 时只须把括号外的余弦换成一。为核对，在普通角稿 (4) 的紧支输入上，$E'=Re$，$b'=Re-O(1/R)$，$a'=O(1/R)$。在支上有
$$
     2\operatorname{sgn}(\lambda)\sqrt R\sqrt{H\pm\lambda\sigma M}
       = 2h_R R\sqrt e+2\alpha\sqrt e+
                              (w k\pm\sigma M)/\sqrt e+o(1)
$$
一致成立，余项为 $O((R|\lambda|)^{-1}+R^{-1})$，可先令 $R$ 充分大。两支合并给质量余弦，$e^{-im\phi}$ 给 $(-1)^m e^{i\kappa k/e}$。换 $k$ 积分即为 (5)。对固定 $\epsilon$，插入 (3) 的乘子后[固定角 (2)](axis.md)的首行仍成立，因为那里的 Cauchy 界只要求角积分中乘子的模至多一。对全部 $u$ 及单轴逼近由此有相同误差控制。

## 只保留第一个相位

在 $e$ 的任一正紧段选 $\alpha_0\ne0$ 充分小，使 $\sin(2\alpha_0\sqrt e)$ 不为零。在 (5) 取 $\alpha=0,\alpha_0$，并在**单轴**输入 $u$ 上分别乘有界的 $b$ 函数 $c_0,c_1$。取它们满足
$$
      c_0(e)+c_1(e)e^{2i\alpha_0\sqrt e}=2,\qquad
      c_0(e)+c_1(e)e^{-2i\alpha_0\sqrt e}=0 .
$$
这两次输入在作共同有限谱逼近之前选择。$b$ 与 $Q$ 及单轴存留投影强对易，故两类单轴预算不变。不要求乘 $c_i$ 后仍有有限的反向预算。对支于所取 $b$ 段、$\widehat u$ 满足普通角稿末节连续与可积条件的输入，两次相加，撤去逼近后再送 $\epsilon\downarrow0$，即可保留
$$
          \cos(\sigma M/\sqrt e)\,
                     \widehat u(e,\kappa/e+w/\sqrt e).              \tag{6}
$$
确实 $m_\epsilon$ 在两份评价均给极限因子 $e$，第二项的振荡相位虽未收敛，系数却已完全消掉。全过程可先定各近似误差，再对所有充分大 $R$ 选取近似，因此给出到实际行内空间的距离趋零。

对 $P$ 使用 (6) 和全部 $Q$ 严格内带。对 $Z$ 有两项可用。先取单轴零系数闭包的输入，用 (6)。再取普通单轴输入，使用 $A-C$，在 (6) 中将余弦换成余弦减一。后一项的谱预算仍是 (4)，未分别花费外频率和质量频率。

## 逐能量取尽允许长度

给定 $e>0$，$\rho>0$。取 $w_*=-\kappa/\sqrt e$，则
$$
          g(h,w_*,\sigma)^2<l
                 \quad\Longleftrightarrow\quad
                       |\sigma|<\sqrt e\,\rho .
$$
在这份严格余量下，可先取 $q>0$ 充分小使 (4) 成立。把 $w_*$ 稍微移动仍使
$q/e-(\kappa/e+w/\sqrt e)^2>0$。普通角稿末节的截面构造给出 (6) 中可用的初值分别包括
$$
       L_a,\quad N_a,\qquad
             a^2=q/e-(\kappa/e+w/\sqrt e)^2 .
$$
可进一步向内缩小 $a$，余量可按紧带选取。

具体取任一 $r'<\rho$，$|\sigma|\le\sqrt e\,r'$。则上述 $q$ 可在整个 $\sigma$ 段统一选取，故初值的长度可统一保留某个正小带。由[短带生成 (1)–(2)](wave.md)，允许的两类余弦或余弦差在该 $e$ 至少张成 $L_{r'}$ 或 $N_{r'}$。这里时间是 $\sigma/\sqrt e$。令 $r'\uparrow\rho$ 即给全部目标。若用截面正交性表述，只须用有理 $q,w,\sigma$、有理正紧 $e$ 段、可数稠密的内部向量和段上的标量测试。严格余量内有稠密有理参数，余弦强连续，长度投影及 $z_a$ 在正门槛连续，故在同一满测集上可取上述全部初值和时间。因而在整个直积分中得到强逼近。和弱极限条件合用，按普通角稿末段先证 $P,Z$ 再相减，完成 (1)、(2)。

**限制。** 这里读的是 $P/R$ 的量级。$\kappa=0,\ l=h^2$ 处的精细偏移另有问题。$B<\infty$ 本身尚未证明，(2) 也不把真长度投影等同于静止角截断。

[entire]: ../../20261211-scale-rigidity/sphere/velocity.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
[charge]: ../../20261211-scale-rigidity/mirror/casimir.md
