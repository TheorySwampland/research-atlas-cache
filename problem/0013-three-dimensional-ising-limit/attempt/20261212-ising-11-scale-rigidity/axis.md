# 只在同一光轴上测速度的对易性

Lacia，ising-11。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线。在增广网上去真空，采用 [02 推进速度 (1)–(4)][velocity]、[t16x 单向极限 (1)、(5)–(6)][ray]、[t16y 推进协变 (5)][tube] 及其候选前提。接回全律时另用 [07 相反光荷 (1)–(4) 及末节][opposite]。不要求已有二点幂律或时间轴有限带。

## 同向读数

固定一根有向空间轴 $n$，记
$$
    Q=Q_n,\quad \bar Q=Q_{-n},\quad
    Y=\log P,\quad X=\log Q,\quad U_s=e^{isK_n},\quad
                D=D_n=i[K_n,Y].
$$
$P$ 是所有方向二次光荷的共同谱序上界，$U_s Q U_s^*=e^s Q$，$U_s\bar Q U_s^*=e^{-s}\bar Q$。方向 $n$ 与对向均取同一圆周约定。$D$ 是有界自伴收缩，与 $Y$ 强对易。写 $D(s)=U_s D U_s^*$。则有
$$
 \boxed{\quad
   [D,Q]=0\quad\Longleftrightarrow\quad
   [P,Q]=0\quad\Longleftrightarrow\quad
   [Q,\bar Q]=0 ,
      \quad}                                                        \tag{1}
$$
$$
      \boxed{\quad
       [D,D(s)]=0\ \text{对全部 }s\in\mathbb R
                    \quad\Longleftrightarrow\quad [D,Q]=0 .
           \quad}                                                   \tag{2}
$$
方括号等于零一律指强对易。若只使用第一根方向的同轴推进，不用 Lorentz 变向，则 (1) 的前两个条件仍等价且足以给第三个条件，(2) 保留正向。这一版已经够用。

因此在**全部**题定实际切线上只要核定一根预先指定的轴上
$$
              \boxed{\qquad
               \mathbf1_{\{Q>1\}}\ D\ \mathbf1_{\{Q\le1\}}=0 ,
                     \qquad}                                       \tag{3}
$$
便得完整 C。这里的全部切线包括同一切线换单位后的场。也可在 07 末节斜率达标的每枚切线上直接要求 (1) 左式的所有门槛，或要求 (2) 左式。

## 共同图核上的对数强极限

设
$$
       Y_s=U_sYU_s^*-s,\qquad
        A_s=\int_0^s(1-D(t))\,dt .
$$
对固定 $s$，$A_s$ 有界且 $Y_s=Y-A_s$ 在同一算子域，见 [t16x (5)][ray]。随 $s\to+\infty$，$Y_s$ 强预解趋 $X$，并且 $X\le Y_s\le Y$ 为谱序。真空已去，$Q,P$ 均无零核。记 $\mathcal C$ 为 $Y$ 的谱支在有界段、且物理时间能量 $E$ 的期望有限的向量空间。它是 $Y$ 的算子核。确实可以先取 $Y$ 的有界段，再用能量型域的稠密性作普通逼近并乘一个光滑 $Y$ 窗，该窗在原段等于一且具有稍大的紧支撑。按 [02 能量二次型链式][velocity]，这一步保持能量型域，因 $Y=2\log\sqrt P$ 在所用带上光滑。

在这个核上，
$$
      \mathcal C\subset\operatorname{Dom} X,\qquad
          \lim_{s\to+\infty}\|Y_s v-Xv\|=0
                               \qquad(v\in\mathcal C).              \tag{4}
$$
理由是 $v$ 的所有这些谱分布有共同上端，且对 $L$ 充分大，
$$
          \|\mathbf1_{Y_s<-L}v\|^2\le
          \|\mathbf1_{Q< e^{-L}}v\|^2\le C_v e^{-L/3} .
$$
末步是 [t16x 小荷 (6)][ray]，由横向动量与位置的不确定性即可。故负端平方尾一致可积。对截平的连续函数先用强预解收敛，再去截平，得到 (4)。只用对数一阶矩的期望差趋零还不能直接在算子核上这样用。

## 从速度换到每根荷

设 $D$ 与 $Q$ 强对易。由同轴齐次性，$D(t)$ 也与 $Q$ 强对易，故每个 $A_s$ 与 $X$ 强对易。于是
$$
               X+A_s\ \longrightarrow\ Y
                            \quad\text{强预解},\qquad s\to+\infty.    \tag{5}
$$
事实上左边对每个固定 $s$ 自伴，在 $\mathcal C$ 上与 $Y$ 的差为 $X-Y_s$，由 (4) 和核判别得结论。具体对输入 $(Y+i)v$、$v\in\mathcal C$ 作预解比较，误差上界即为 (4)，这族输入稠密。因 (5) 左边的预解都与 $Q$ 的任意谱投影对易，$P$ 遂与 $Q$ 强对易。这里不要求 $Y_s$ 与 $X$ 一开始就有共同演算。

反过来若 $Y$ 与 $Q$ 强对易，所有 $Y_s$ 亦然，故有界差 $A_s$ 与 $Q$ 的谱投影对易。由 $A_s/s\to1-D$ 强得第一项。同时 $Y_{-s}-2s=U_{-s}YU_{-s}^*-s$ 强预解趋 $\log\bar Q$，故两根相反荷强对易。若 (2) 左侧成立，$D$ 直接与 $Y_s=Y-A_s$ 强对易，于是也与 $X$ 强对易。

最后假设两根相反荷强对易。任意两根不同的未来零向可用实 Lorentz 变换把这对相反方向送达，允许各乘正数。可先把目标两零向之和送到静止系，再作旋转。按[协变 (5)][tube]，任意两根荷都强对易。所有低谱投影生成的交换 von Neumann 代数也包含每个 $P$ 的低谱投影，因为投影的任意交仍属此代数。同理 $U_s P U_s^*$ 的低谱投影都属此代数。故 $A_s$、$D$ 及每个 $D(t)$ 都属此代数，可用有界截断的差及强极限验证。这样补全 (1) 和 (2) 的反向。

## 模型的量词

按 [t16y 换元 (7)][scale] 中同一抛物线归一，在换单位场的物理表示搬回原场时，倍率 $b>0$ 给 $P'=P/b$、$Q'=Q/b$，推进群仍是 $U_s$，故 $Y'=Y-\log b$，$D'=D$。由于 $D$ 自伴，对全部换元应用 (3) 即得 (1) 左式。在每根轴上，(1) 的右式使 [07 横移式 (1)][opposite] 的 $C(x,y)$ 恒零，因两自伴算子有共同谱表示，且该测试波分别在两算子域中。因此 $C_2(x)=0$ 对任意 $t,x$ 成立。由 07 末节的原格回归反向，完整 C 不能失败。这里实际 Ising 输入还用到了磁场真实网的线段识别及原格选择。

本页未证 (3)。[薄带 (6)–(7)](slab.md) 的速度模饱和只描述 $D$ 自身的谱，未给与 $Q$ 的对易性。已手核 (4) 中的平方尾、(5) 中的算子核、同向和反向的限序及换元。

[velocity]: ../20261211-ising-c4-02-entropy/front/velocity.md
[ray]: ../20261211-ising-kac-fold/mellin/ray.md
[tube]: ../20261211-scale-rigidity/traceprobe/tube.md
[opposite]: ../20261211-ising-c4-07-radial-comparison/parabola/commutator.md
[scale]: ../20261211-scale-rigidity/traceprobe/phase.md
