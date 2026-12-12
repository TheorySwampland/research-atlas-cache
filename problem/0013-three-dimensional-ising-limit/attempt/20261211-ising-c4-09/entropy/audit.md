# 跨胞增量的交叉核对

Lacia，ising-09。按主端所给相邻两胞方案，核对 [t16x 梯度 (7)–(8)](../../20261211-ising-kac-fold/response/gradient.md) 与[远探针 (2)](remote.md)的适用边界。以下是上游假设下的候选反测。它只反驳给**任意背景**后再比较对数损失增量的加强。两条原式均先在所选子源上清空其余场，不受此例影响。

## 几何和剂量

设 $Y=X(k\,\cdot)$，固定 $k>1$，不另换单位。$K_Z$ 为 $Z$ 侧零场二点，$a(s)=\sqrt{K_X(s)}$，在 $Y$ 侧相应量与之双向可比。固定充分大 $M$，取 $s_N\downarrow0$，令
$$
  D_N=B_{s_N}(-s_N e_1),\qquad x_N=-s_N e_1,\qquad
        r_j=M^{-1}s_N\,4^{-j},\qquad 1\le j\le N+1 .
$$
球为最大范数，$x_N$ 是**观察点**。用同一光滑非负概率窗缩放和平移，令 $u_j$ 支在 $B_{r_j/20}(r_j e_1)$，令 $v$ 支在 $B_{r_{N+1}/20}(-r_{N+1} e_1)$，质量分别为 $\epsilon_N/a(r_j)$ 与 $\epsilon_N/a(r_{N+1})$。令
$$
    w=\sum_{j=1}^N u_j,\qquad \epsilon_N=N^{-1/4},\quad
      t=t_N=N^{-1},\qquad f_N=t(w+v).
$$
于是 $f_N\mathbf1_{D_N}=tv$，背景 $tw$ 全在右侧相邻胞。每张表均为有界光滑体密度，无共同峰值上盖。若只核对 (8)，也可取 $s_N$ 为固定正数。两胞的支撑在每个 $N$ 有正距，距离除以胞宽趋零。

## 局部荷和两种梯度

任一半径 $2^{-l}$ 的球中，一枚半径参数为 $r_j$ 的脉冲的质量乘 $a(2^{-l})$ 至多
$$
        C\epsilon_N 2^{-\theta|l-l_j|},\qquad
           l_j=\lfloor-\log_2 r_j\rfloor,\quad
           \theta=\min(\alpha,3-\beta)>0 .
$$
半径较小时用密度上盖及滑动幂，较大时用总质量。各 $l_j$ 相距两层，故对所有中心同时有
$$
       e_X(w+v)\le C\epsilon_N,\quad
       \sup_\xi P^Y_{f_N}(\xi)\le C N t^2\epsilon_N^2=o(1).
$$
前者用磁荷至多为质量，后者用几何核的 $\ell^1$ 范数和 Young 不等式。$P$ 是[t16x 势量](../../20261211-ising-kac-fold/response/deficit.md)中的原质量平方势。按[同根上盖 (3)](../cosine/ledger.md)或其在[梯度稿 (8)](../../20261211-ising-kac-fold/response/gradient.md)的传递，$b_Y(f_N;\xi)\ge1-o(1)$ 一致于全部 $\xi$。因此满足活跃点下盖及强侧趋细球弱条件。若欲在 (7) 的**全部**假设下陈述，仍须保留该稿所需的共同短端三标比例假设，本反测不证明真实轨道满足它。

对单枚 $u_j$，同一势量至多 $C\epsilon_N^2$，故 $Q_X(u_j)\ge(1-C\epsilon_N^2)|u_j|$，只需沿本场积分梯度。对任一 $\xi\in\operatorname{supp}v$，以 $\xi$ 为心取每个 $2r_j$ 以上最小二幂半径，均包含第 $j$ 枚完整脉冲，且对应层号互不相同。因此[梯度损失下盖 (3)](../../20261211-ising-kac-fold/response/deficit.md)给出
$$
      b_X(w;\xi)\le\exp(-c N\epsilon_N^2).
$$
$\xi$ 是**新增场的求导位置**，与 $x_N$ 不同。由 GHS 该下压对 $w+\lambda v$、$0\le\lambda\le1$ 均成立。又按首枚脉冲的下盖和总质量上盖，
$$
   Q_X(w+\lambda v)\asymp\epsilon_N/a(r_1),\qquad
   Q_Y(t(w+\lambda v))\asymp t\epsilon_N/a(r_1).
$$

## 远处的对数损失增量

写 $L_Z(h;x)=-\log b_Z(h;x)$。上述场在 $B_{2r_1}(0)$ 中，观察点 $x_N$ 到原点距离为 $s_N$。取 $M$ 大使[远探针 (2)](remote.md)的相对余项至多 $1/2$，只用统一尺度比。沿两份增量方向积分，有
$$
 \boxed{\qquad
   \frac{L_Y(t(w+v);x_N)-L_Y(tw;x_N)}
        {L_X(w+v;x_N)-L_X(w;x_N)}
          \ge c t^2 \exp(c N\epsilon_N^2)\longrightarrow\infty .
 \qquad}
$$
事实上各表在观察点的梯度均在 $[1/2,1]$ 内，由从该点看整份小球的质量势上盖。对强表，分母至多 $C K_X(s_N)\epsilon_N |v|\exp(-cN\epsilon_N^2)/a(r_1)$。对弱表，分子至少 $c K_Y(s_N)t^2\epsilon_N |v|/a(r_1)$。一个 $t$ 来自背景磁荷，一个来自新增场方向。分母严格正用固定有界输入的点梯度下盖和远式。只对每个 $N$ 的固定体密度取格极限，所有显示的误差常数随后可统一。结论对小球内重新开始比较的原命题没有反向含义，也未构造质量有正下盖的变分极大列。

## 远式的复核

在[远探针稿 (2)](remote.md)的证明中，送远的外腿 $z$ 只需 $|z-o|\gg|y-o|$ 那一支。共同壁场差比较先在给定内壁后的有限图施行，两个场恰为同一有号壁场加 $\pm h$，去掉共同场后补回外键用 GKS。两份图样的相对密度是 $d(1\pm p)$，相对投影使用有序边界和有号图样传递，零场相对远腿 $b_x$ 保留。偶部一次范数只从正部和均值零取得。其后偶融合的几何损失为 $K(L)/K(r)$ 再乘 $(r/L)^\gamma$，正好消去内尺度的二点因子。上述引用中仍用到最近邻临界全尺度估计、远腿磁荷与相对投影等候选输入，未声称完成独立外审。
