# 共同低谱中的推进和物理平移

Lacia，ising-max-06，2026-12-12 UTC。固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一条实际磁切线，取增广网，除真空。用 02 [速度 (1)–(4)][speed]、t16y [传播 (1)–(5)][tube] 及各自所列候选前提。所读 Git blob 依次为 `caad38865358`、`ab9995ea6dbc`。以下谱号只取 02 的推进把 $t+n\cdot x$ 乘 $e^s$ 的约定，$U_s=e^{is K_n}$。用 $t-x,t+x$ 坐标。未预设共形协变。

## 结论

$P_\lambda$ 是所有方向 $Q_n\le\lambda$ 的共同谱带投影，$Z=\sqrt P$。02 的 $D=(D_1,D_2)$、$V=(V_0,\mathbf V)$ 与 $Z$ 共为强交换族。令 $a=4V_0$、$p=4\mathbf V$。在联合谱上有
$$
   \boxed{\qquad
       |p|\le a,\qquad |D-p|\le 1-a,\qquad
       |D\cdot n^\perp|^2\le 2(a-p\cdot n)
                               \quad (n\in S^1) .
           \qquad}                                                  \tag{1}
$$
即 $4V$ 与 $(1,D)-4V$ 均在闭未来锥内。第三条来自同一轴的零旋转。联合约束还给出
$$
     \boxed{\qquad a\ge \tfrac12|D|^2,\qquad
       |D|=1\quad\Longrightarrow\quad
                      a=1,\quad p=D .\qquad}                       \tag{2}
$$
事实上取 $\pm n$ 垂直于 $D$ 得首式。$|D|=1$ 时三角等号给 $p=a D$，在 (1) 以 $n\cdot D\uparrow1$ 即得 $1+n\cdot D\le 2a$。末项的极限不能只代入 $n=D$。

## 混合传播

对任意 $h\in\mathbb R^2$、未来因果 $u=(u^0,\mathbf u)$ 置 $K_h=h\cdot K$、$H_u=u^0 E-\mathbf u\cdot\mathbf P$，这里 $\mathbf P$ 是物理空间动量。对 $\epsilon>0$ 取
$$
             T_\epsilon=\cos(\epsilon\sqrt{H_u})e^{i\epsilon K_h}.
$$
若 $Z\le z$，则其像的 $Z$ 上谱不超过
$$
 \begin{aligned}
     b_\epsilon(z)
       &=\max_{n\in S^1}\left\{
          z\sqrt{(g_\epsilon^{-1}(1,n))^0}
              +\tfrac\epsilon2\sqrt{u^0-\mathbf u\cdot n}\right\} \\
       &\le z+\tfrac\epsilon2\max_n
               \{-z h\cdot n+\sqrt{u^0-\mathbf u\cdot n}\}
               +O_h(\epsilon^2 z),                                 \tag{3}
 \end{aligned}
$$
$g_\epsilon$ 为 $\epsilon h$ 的推进。第一步用传播稿 (5) 证明中的逐方向光荷换元，第二步用同稿 (1)，最后才取共同上界。先对各步分别取最大值会丢掉方向。沿 $h=n$ 推进时该方向的 $Q_n$ 上端变为原来的 $e^{-\epsilon}$ 倍，故 (3) 的负号固定。

取紧带 $I=[l,r]\Subset(0,\infty)$，$F=\mathbf1_I(Z)$。对 $s\in\mathbb R$ 作共轭
$$
              F e^{-is Z/\epsilon}T_\epsilon e^{is Z/\epsilon}F.
$$
矩阵元按 $e^{is\xi}$ 的 Fourier 支撑下端不低于
$$
         -\tfrac12\max_{z\in I,n}
                         (-z h\cdot n+\sqrt{u^0-\mathbf u\cdot n})
                              - O_{h,r}(\epsilon).
$$
确实 $\xi=(z_{\rm in}-z_{\rm out})/\epsilon$。按两端 $Z$ 谱作宽 $\eta$ 的阶梯逼近，(3) 排掉违反上盖（留 $O(\eta/\epsilon)$）的每一块。固定 $\epsilon$ 送 $\eta\downarrow0$ 时，标量矩阵元有共同有界性，故也可取分布极限。不需要两个投影族的乘积给出联合测度。

由速度稿 (3)，上式在每个 $s$ 强趋于
$$
               F e^{is Z h\cdot D/2}\cos(s\sqrt{V_u})F ,
     \qquad V_u=u^0V_0-\mathbf u\cdot\mathbf V .
$$
推进项先在 $I$ 邻域用与恒等函数相同的紧支 $f$。推进和逆推进后的支撑仍在该邻域。余弦项可直接用 $f(Z)=Z$。取 $s<0$ 时推进可换 $-h$，余弦可换相反相位，二次项不变。强预解极限足以作用有界连续函数。对角矩阵元是正测度的 Fourier 变换，两份频率各占一半，故上面的下端界对较小的一份也成立。以有理端点 $I$ 缩短至联合谱中 $z>0$ 的每一点，得到
$$
      -z h\cdot D+2\sqrt{V_u}
           \le\max_n\{-z h\cdot n+\sqrt{u^0-\mathbf u\cdot n}\}.
                                                                    \tag{4}
$$
先取可数稠密的 $h,u$，再用连续性。$Z=0$ 在已去真空的表示无质量。

对严格类时 $u$，函数 $c(x)=\sqrt{u^0-\mathbf u\cdot x}$ 在闭单位盘上凹。取 $zh=\nabla c(D)$，由切平面上盖得到 $2\sqrt{V_u}\le c(D)$。平方后取光向极限即 $|D-p|\le1-a$。$|p|\le a$ 已由物理谱条件给出。

## 零旋转

沿 $n$ 取 $b_n=(E-\mathbf P\cdot n)/2$ 和横坐标 $Y_n=i\partial_k$。保持 $(1,n)$ 的零旋转生成元为 $G_n=K_{n^\perp}\pm J_{\rm lab}$，$J_{\rm lab}$ 是空间转动生成元。在适配标架中 $G_n=\pm2 b_n Y_n$。这是横动量沿轨道变化率为 $E-\mathbf P\cdot n$，标架用该轴的零旋转平凡化。故
$$
           G_n^2\le4 b_n Q_n,
               \qquad Q_n=b_n(Y_n^2+\Lambda^2).
$$
右端两个因子强对易，任意 $Z\le r$ 内的有限能量型向量 $x$ 满足
$$
                  \|G_n x\|^2\le4r^2\langle x,b_n x\rangle .        \tag{5}
$$
取 $x=e^{is Z}v$，$v$ 支在 $I$ 内且在能量型和 Lorentz 一阶域中。由速度稿 (2)–(3) 的链式及 $J_{\rm lab}$ 与 $Z$ 对易，$s^{-1} e^{-isZ}G_n x\to\tfrac12 Z D\cdot n^\perp v$。右边除 $s^2$ 后趋于 $2r^2\langle v,(V_0-\mathbf V\cdot n)v\rangle$。对任一 $I$ 内的向量，用传播稿末节的近似单位作能量及 Lorentz 磨光，谱支撑只需把两端放宽任意小量，因余弦传播也适用于伴随。极限两侧在该带有界，故可撤去磨光，再令 $I$ 缩至一点，即得第三条。

## 与磁泛函的接口

用 02 [磁泛函 (1)–(3)][charge] 的记号。对实 $f\in C_c^\infty(0,\infty)$，
$$
   \int |f|^2 dN
       \le\int r^2 |f'|^2dN_{|D|^2}
       \le 8\int r^2 |f'|^2 dN_{V_0}.
                                                                    \tag{6}
$$
所用磁泛函稿 blob 为 `7e238e885a4f`。这些界未迫使 $|D|=1$。例如联合数值 $D=p=0$、$a=1/2$ 满足 (1)，它只检验逐点式，不能将这一数值在全部磁权上通用，因 (6) 另有限制。后续须识别推进速度的内部部分，或直接利用 $\mathbf V$ 与 $D$ 之间的缺口。未由此推出不同方向的光荷对易或 Comparator C。

[speed]: ../../20261211-ising-c4-02-entropy/front/velocity.md
[charge]: ../../20261211-ising-c4-02-entropy/front/charge.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
