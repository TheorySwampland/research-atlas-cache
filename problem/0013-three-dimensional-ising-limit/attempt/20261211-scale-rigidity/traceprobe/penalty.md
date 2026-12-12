# 远荷开端点至少留下一次绝对超额

用[五个模幂 (1)–(5)](five.md)的记号和候选输入。另用 02 [时间轴图 (2)][axis]、[固定切线的区间图 (3) 及区间内积][interval]、[盘中心几何平均 (1)][middle]、[盘外远荷 (1)][dual]。从每枚实际切线的伸缩律到完整 C 用 07 [消漂移][drift]及所需原格停留、定标、[混合矩量词][mesh]等上游。这里不预设任何两枚切线的磁维数相等。

## 二点为幂时

取任一实际切线，先仅假定 $K(r)=r^{-2d}$。写 $N(p)=N_1(p)$，$0<p<1/2$。则
$$
   \boxed{\begin{gathered}
           N(p)\ge (\sin 2\pi p)^{-2d},\\
      X\text{ 非伸缩固定}
          \ \Longrightarrow\
       N(p)-(\sin 2\pi p)^{-2d}
                                \ge c_X\sin(2\pi p)\quad(0<p<1/2).
   \end{gathered}}                                                   \tag{1}
$$
伸缩固定时首式处处取等。第二式的差是绝对量，两份本身在 $p\downarrow0$ 均发散。

## 预解积分和时间轴

对 $v>0$ 置
$$
  W_X(v)=\sup_{A\in\mathcal M,\ A\ne0}
          \frac{|l(A)|^2}{\|A\Omega\|^2+v\|A^*\Omega\|^2}.
$$
$l(A)=\langle z,\Delta^{1/4}A\Omega\rangle$ 为 03 的远磁荷。由 Tomita 图核及谱演算，
$$
 W_X(v)=\left\|\frac{\Delta^{1/4}}{(1+v\Delta)^{1/2}}z\right\|^2,
 \qquad
 N(p)=\frac{\sin(2\pi p)}{\pi}
              \int_0^\infty v^{2p-1}W_X(v)\,dv .                   \tag{2}
$$
第二式仅用 $\int_0^\infty u^{a-1}/(1+u)\,du=\pi/\sin(\pi a)$。由[远荷恒等式的实时间证明](arc.md)及[时间轴图][axis]，令分母两槽为 $(\xi_f,\overline{\xi_{\bar f}})$ 且 $f\in C_c^\infty(-1,1)$，可在上确界中检验该比值，分子变成 $|\int f|^2$。这部分的上确界记为 $W_0(v)$，故 $W_X\ge W_0$。只用二点为幂，便可计算 $W_0$ 的全部 (2) 积分。

具体在时间轴磁子空间上，点波的核为 $\langle\Psi(u),\Psi(v)\rangle=(-i(v-\bar u))^{-2d}$。以 $\Delta_0$ 记该子空间的 $(-1,1)$ 时间窗图的模算子。由 02 [区间内积][interval]把区间送到半轴再用[半轴图 (2)][axis]，得
$$
  \Delta_0^{-ia/(2\pi)}\Psi(u)
       =(\cosh(a/2)+u\sinh(a/2))^{-2d}\,
            \Psi\left(\frac{u\cosh(a/2)+\sinh(a/2)}
                           {\cosh(a/2)+u\sinh(a/2)}\right).
                                                                    \tag{3}
$$
这里只作该比较图的计算。没有由二点幂律将整个盘模算子当作 (3)。实边内紧的自伴时间窗取 $a=i\pi/2$ 可得
$$
    \left\langle 2^d\psi_1,\Delta_0^{1/4}\xi_f\right\rangle=\int f .
$$
事实上对实 $t\in(-1,1)$，该点的分式为 $(t+i)/(1+it)$，前因子为 $2^d(1+it)^{-2d}$。取实边窗先按 (3) 的内点公式，在紧模频带上作虚移，再去窗的初始虚高度，终点在前管内。故 (2) 对 $W_0$ 用 $z_0=2^d\psi_1,\Delta_0$ 计算。由 (3)，
$$
     \|\Delta_0^{1/4-p} z_0\|^2=(\sin 2\pi p)^{-2d}.
$$
这证明 (1) 首行。

由 02 [中心 (1)][middle]，二点为幂时几何平均为一，若非伸缩固定则中心平方范数 $\gamma(X)<1$。由[内外配对 (1)][dual]，
$$
                 N(1/4)=\xi_X(1)\ge1/\gamma(X)>1 .
$$
故 $W_X-W_0$ 在某个固定紧正段上的积分严格正。在该段 $v^{2p-1}$ 有不依赖 $p$ 的正下盖，再用 (2) 即得 (1) 第二行。

若整场伸缩固定，则可用 02 [固定切线的图相交 (3)][interval]。在两份时间轴波的直和中，真实图的投影块与比较图相同，特别该子空间约化真空图投影和第一块的预解式，故 $\Delta$ 在时间轴磁子空间上就是 $\Delta_0$。远荷 $z$ 在此子空间的投影为 $z_0$，由实窗检验及图核唯一性。因[盘外稿 (1)][dual]给 $\|z\|^2=1=\|z_0\|^2$，二者相同。由 (3) 还得在 $0<p<1/4$、$T=\cot(2\pi p)$ 时，
$$
     \|\Delta^p\psi_T\|^2
        =[2T\cos(2\pi p)+(1-T^2)\sin(2\pi p)]^{-2d}
        =(\sin2\pi p)^{2d}.
$$
特别[五个模幂 (1)](five.md)中的 $E_p$ 在固定切线上为零。

## 一个充分且必要的开端点判据

不再假定任何二点形状。以下两条合起来与完整 C 等价。

1. 有 $p_n\downarrow0$ 使 $\max_{1\le j\le5}\sup_X E_{jp_n}(X)\to0$。
2. 每枚实际切线各自满足
$$
        \liminf_{p\downarrow0}
              \frac{N(p)-1/K_X(1/\sin(2\pi p))}{p}\le0 .            \tag{4}
$$

第一项可按[五个模幂 (2)](five.md)放宽为每条轨道给定 $t$ 后自己的某列，所取 $t$ 只需稠密。它先恢复每条切线的二点幂，随后 (1) 和 (4) 迫使每个点伸缩固定。按[消漂移][drift]及题面[换单位][mesh]即有 C。反向由唯一切线与上节固定情形。判据没有要求得到原题的纯幂磁单位。真实模型上两项均待证。

[axis]: ../../20261211-ising-c4-02-entropy/axis.md
[interval]: ../../20261211-ising-c4-02-entropy/glide/interval.md
[middle]: ../../20261211-ising-c4-02-entropy/front/middle.md
[dual]: ../../20261211-ising-c4-02-entropy/front/dual.md
[drift]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[mesh]: ../../20261211-tangent-uniqueness/transport/mesh.md
