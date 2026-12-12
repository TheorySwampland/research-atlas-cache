# 沿单根光轴的速度极限及平方和

Lacia，ising-max-06。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线。沿用[联合约束 (1)–(5)](joint.md)、12 [两向三角式 (1)](../../20261212-ising-12-scale-flow/cone/triangle.md) 与[单侧锐带 (1)](../../20261212-ising-12-scale-flow/sharp.md)，另用 02 [质量型 (1)–(6)](../../20261211-ising-c4-02-entropy/review/internal.md) 的候选前提。后三稿所读 blob 为 `92f6dcacaf49`、`ae39b5f9dbbf`、`117ab71c6d9a`。去真空，正质量，采用同一 $P,D,a=4V_0,p=4\mathbf V$ 和相同推进方向。

## 沿轴缩放

固定单位 $n$，写 $U_t=e^{itK_n}$，$A^{(t)}=U_t A U_t^*$，$D_n=D\cdot n$，
$$
           B_t=e^{-t}P^{(t)},\qquad Y_t=\log B_t,\qquad Q=Q_n .
$$
$B_t$ 随 $t\uparrow\infty$ 按谱序下降到 $Q$，即每个 $l>0$ 都有
$$
          \boxed{\quad
             \mathbf1_{B_t\le l}\uparrow\mathbf1_{Q\le l}
                            \quad\text{强}.
          \quad}                                                    \tag{1}
$$
对任一有界可积非负 Borel 函数 $g$，置 $G(x)=\int_{-\infty}^x g(y)dy$。按正型弱积分有
$$
 \boxed{\begin{aligned}
      \int_0^\infty g(Y_t)(1-D_n^{(t)})\,dt
                              &=G(\log P)-G(\log Q),\\
      \int_{-\infty}^\infty g(Y_t)(1-D_n^{(t)})\,dt
                              &=\|g\|_1 I-G(\log Q).
 \end{aligned}}                                                      \tag{2}
$$
在通常物理 Hilbert 空间，逐条切线和方向，
$$
    \boxed{\qquad D^{(t)}\to nI,\qquad
                      a^{(t)}\to I,\qquad p^{(t)}\to nI
                                  \quad\text{强}.\qquad}             \tag{3}
$$
这也适用于 $n$ 遍历整圆的固定向量一致极限。无算子范数断言。

为证 (1)，在二重覆盖上取正交轴 $e_1,e_2$ 分别对应 $n,-n$。$B_t\le l$ 的谱子空间要求每个 $x^2+y^2=1$ 方向有
$$
               Q(x e_1+e^{-t}y e_2)\le l
$$
的谱支撑。这来自 $U_t Q(r)U_t^*=Q(g_t r)$，$g_t$ 对角元为 $e^{\pm t/2}$。取 $y=0$ 得 $Q\le l$，且按齐次性有上述单调。若 $v$ 满足 $Q\le l'<l, Q_{-n}\le b$ 的谱支撑，则三角式给在 $v$ 上的各方向预算至多
$$
                  (|x|\sqrt{l'}+|y|e^{-t}\sqrt b)^2
                                   \le l'+e^{-2t}b.
$$
由锐带稿，这类 $v$ 的并在 $Q\le l$ 内稠密。得 (1)。反向 $t\to-\infty$，由 $Q_{-n}\le e^{2t}l$ 和 $Q_{-n}$ 无零原子知投影强趋零。后一点只用外横坐标为 Lebesgue 变量的 $b(Y^2+\Lambda^2)$ 表示和 $b>0$。

按联合稿所引 02 速度 (2)，$[iK_n,\log P]=D_n$，故
$$
          \frac d{dt}G(Y_t)=-g(Y_t)(1-D_n^{(t)}).                    \tag{4}
$$
先对 $g$ 光滑紧支按强导数读。可对 $g$ 用 Fourier 反演，将 $G(x)-G(0)$ 写成 $e^{isx}-1$ 除 $is$ 的积分，先避开 $s=0$ 再取对称极限。该低端截断在 $x$ 上一致有界，因常数 Fourier 系数部分归于正弦积分，其余在零附近绝对可积。微分后不再有分母，由速度稿的相位关系和有界性通过强极限。用 (1) 和两端极限积分得 (2)，先以非负光滑窗确定每个向量上的 Radon 测度，故可取 Borel 版本。

对 $v\in\operatorname{Dom}K_n$，$t\mapsto\langle v,(1-D_n^{(t)})v\rangle$ 一致连续，因只变动 $U_t^*v$。若沿某列远时它大于 $\epsilon$，取 $g$ 为足够宽的紧段指示。$Y_t$ 在 $v$ 上分布紧，由 (1) 及 $Q$ 严格正，故切去带外只损失 $\epsilon/4$。在互不相交的定宽时间段上得到正下盖，与 (2) 矛盾。由稠密性和 $|D|\le1$ 得 $D^{(t)}\to n I$ 强。联合稿 (2) 和联合谱的紧性给 (3)。对方向的一致性来自 $P$ 旋转不变、$D,p$ 的向量性和一枚固定向量的整圆转动像为紧集。

## 定量损失

更具体地，逐联合谱点有
$$
   (1-a)^2+|p-n|^2+|D-n|^2\le C(1-D\cdot n).
                                                                    \tag{5}
$$
令 $d=|D|$，在 $1/2<d<1$ 取两根关于 $D$ 对称、与 $D/d$ 的内积为 $1-h$ 的轴。联合稿 (1) 的第三条按两轴平均并用 $p\cdot D/d\ge d-1+a$，得
$$
        d^2(2h-h^2)\le2(1-d)+2ah.
$$
取 $h=\sqrt{1-d}$ 即得 $1-a\le C\sqrt{1-d}$。余下两段由平凡界和联合稿 (2)。再用 $|D-p|\le1-a$、$|D-n|^2\le2(1-D\cdot n)$ 得 (5)。故 (2) 两式以 (5) 左侧的推进像代入，均有右边乘 $C$ 的上盖。对任一 $v\in\mathscr B$ 另有
$$
 \int_0^\infty\!
   \left(\|(1-a^{(t)})v\|^2+
          \sum_i\|(p_i^{(t)}-n_i)v\|^2\right)dt
        \le C\langle v,(\log P-\log Q)v\rangle .                   \tag{6}
$$
右侧按 $g\uparrow1$ 的正差极限，容许无穷。例如若 $v$ 还有有限物理能量期望，则右侧有限。确实 $Q=b(Y^2+\Lambda^2)$，故
$$
      \|\mathbf1_{Q\le r}v\|^2
        \le C\sqrt r\,\|v\|\|k v/\sqrt b\|
        \le 2 C\sqrt r\,\|v\|\|\sqrt E v\| .
$$
第一步逐 $b$ 用一维向量值 Sobolev 上盖处理宽 $2\sqrt{r/b}$ 的横位置带，再作 Cauchy。$P$ 的低端由谱序，上端由共同预算处理。

## 物理能量图中的收敛

对每个实 $s$，
$$
     \boxed{\qquad e^{is\sqrt{B_t}}v\to e^{is\sqrt Q}v
                \quad\text{于 }\operatorname{Dom}\sqrt E
                 \quad (v\in\operatorname{Dom}\sqrt E).
          \qquad}                                                   \tag{7}
$$
也允许 $s$ 随 $t$ 趋于有限值。按速度稿 (2)，将 $E$ 用 $e^{is\sqrt{B_t}}$ 共轭时，二次项为
$$
 V_{t,0}=\frac18\left((1+e^{-2t})a^{(t)}
                       +(1-e^{-2t})p_n^{(t)}\right)\to\tfrac14 I,
                     \qquad p_n=p\cdot n.
$$
这里 $U_t^* E U_t=\cosh(t)E+\sinh(t)\mathbf P\cdot n$。极限也恰是 $e^{is\sqrt Q}$ 的二次项。事实上在 $Q=b(Y^2+\Lambda^2)$ 的表示中，$E=b+(k^2+M^2)/(4b)$，所以共轭 $E$ 的 $Q$ 相位二次项为 $Q$，见质量型 (3)、(6) 换元。对 $\sqrt Q$ 取光滑正则化作用链式得 $1/4$。具体取 $f'_j(q)=\eta(q/j) /(2\sqrt{q+1/j})$，$f_j(0)=0$，$\eta$ 为 $[0,1]$ 上恒一、$[2,\infty)$ 消失的光滑截断。每份可延为常数加紧支光滑函数，二次项为 $Q f'_j(Q)^2$。两个相位的差由 $Q(f'_j-f'_k)^2(Q)$ 在每一向量上的期望趋零及型的判别式控制，故在能量图强收敛。为将最初 $Q$ 相位的型核放宽，先用支在有限 $b$ 正带、有限 $Q$ 带的型向量，任意能量型向量可用 $b$ 截断和 $\eta(Q/j)$ 逼近，后者的型误差用同一链式或 02 的剖面逼近，导数平方代价 $O(j^{-1})$。

由 (1) 相位普通强收敛。对 $s$ 和 $-s$ 的能量期望相加，线性项精确消去，两项和收敛至极限两项和。由能量型下半连续，每项都收敛，故得图强收敛。变参数只须加谱紧性。此法不从普通强收敛直接交换两个无界荷。

**范围。** 对每个速度的强极限都不能把随 $t$ 移动的输入换成任意有界列。特别是 (3) 未给出 $a=1$ 的全域等号。$P$ 家族与 $Q$ 家族的相互对易仍未得出。
