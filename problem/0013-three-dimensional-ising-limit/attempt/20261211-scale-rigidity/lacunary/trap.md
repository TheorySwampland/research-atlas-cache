# 真面二次位置权的统一谱隙

在任一实际磁切线内，令 $\pi$ 为水平面磁迹 $\xi$ 的律，$\mathcal H=L^2(\pi)$，$\Omega=1$。无源时间生成元为 $H$，水平平移的自伴动量为 $p$。本页用 [05 法向能量 (1)][normal]、[05 单点标架][frame]、[05 梯度 Fourier 表示 (3) 前][fourier]、[二次权通量 (2)–(3)](../traceprobe/bracket.md)和[正锥谱][cone]，各项保留候选状态。严格不等号另用 [07 非真空零质量排除][mass]。下面 $L_q$ 表减去真空预测后的法向通量，符号使 $L_1=H$。

## 定义域与平方余项

按 [05 梯度表示][fourier]，有
$$
      D:\operatorname{Dom}H^{1/2}
                  \longrightarrow L^2(\mathbb R^2,d^2y;\mathcal K),
       \qquad \|D u\|^2=\|H^{1/2}u\|^2 .
$$
$\mathcal K$ 为同一零点能量空间。先在正高度有界紧支读数 $F$ 的面预测 $u_F$ 上取 $D u_F(y)=v_0(\tau_{-y}F)$，再在物理型域中延拓。因而空间平移在右端只移动 $y$。对 $r>0$、$x\in\mathbb R^2$ 置
$$
     q_{r,x}(y)=\tfrac12\big(r+|y-x|^2/r\big),\qquad
     \mathfrak t_{r,x}(u)=\int q_{r,x}(y)\|D u(y)\|^2\,d^2y .
$$
在上述预测域上这正是 $L_{q_{r,x}}$ 的型。对该域取型闭包，记对应的非负自伴算子为 $T_{r,x}$。以下不需假定通量在预测域上本质自伴。

这个型确实可闭。若在二次范数下趋零、梯度在带权二次空间中 Cauchy，因权有正下盖，$H^{1/2}$ 的闭性先使不带权的梯度极限为零，再由局部一致等价得带权极限为零。每个预测在初始型域中，由非负截断及[二次权通量 (3)](../traceprobe/bracket.md)的强极限。$T_{r,x}$ 在这些向量上的作用也等于 $L_{q_{r,x}}$，因为其配对连续延至型闭包。不同 $r,x$ 的型域相同，记为 $\mathcal V$。

取 $u\in\mathcal V$，$u_\perp=u-\langle\Omega,u\rangle\Omega$，令 $\mu_u$ 为 $u_\perp$ 对 $(H,p)$ 的联合谱测度，能量变量记作 $E$。取
$$
   F(p)=\int e^{-ip\cdot(y-x)}D u(y)\,d^2y,\qquad
          d\bar p=d^2p/(2\pi)^2,\qquad n(p)=p/|p| .
$$
取水平动量的符号与 Fourier 变换一致。则
$$
 \boxed{\begin{aligned}
     2\mathfrak t_{r,x}(u)-\|u_\perp\|^2
         ={}&\frac1r\int\|(\nabla_p+r n(p))F(p)\|^2\,d\bar p\\
           &+\int \left(\frac E{|p|}-1\right)d\mu_u(E,p)
            \ \ge\ 0 .
 \end{aligned}}                                                     \tag{1}
$$
因而
$$
       \ker T_{r,x}=\mathbb C\Omega,\qquad
       T_{r,x}\big|_{\Omega^\perp}\ \ge\ \tfrac12 I .               \tag{2}
$$
在 [07 非真空零质量排除][mass] 下，(1) 对每个非常数 $u$ 严格。尚未由此得到比 $1/2$ 严格大的统一下界。

证明如下。平移交织及梯度等距给 $\|F(p)\|^2d\bar p$ 正是 $E\,d\mu_u$ 的水平边际。$\ker H$ 只有常数，由聚簇性，故 $\mu_u$ 在 $p=0$ 没有质量。由二维分布恒等式 $\operatorname{div}(p/|p|)=1/|p|$，
$$
       \int\frac{\|F\|^2}{|p|}\,d\bar p
          =-2\Re\int\langle n F,\nabla_p F\rangle\,d\bar p
          \le 2\|F\|_2\|\nabla_p F\|_2 .
$$
对光滑紧支的有限维值 $F$ 在小圆外分部积分，小圆项随半径消失。该不等式用于差后，$H^1$ 逼近给整个公式，不需要 $F$ 在零点取值。由 Plancherel 展开平方，以上水平边际公式正给出 (1)。正锥谱 $E\ge|p|$ 给非负性，等号只允许 $E=|p|$。常向量 $\Omega$ 已在预测域且梯度为零。

## 静态实磁源的响应

固定 $r,x$，简记 $T=T_{r,x}$。任取实 Schwartz 面窗 $h$，按型加入势 $-bM_h$，其中 $M_h$ 表乘以 $\xi(h)$。对实 $b$ 得到下有界自伴算子。在 $b=0$ 附近，谱底 $e_h(b)$ 是简单本征值并实解析，且
$$
 \boxed{\qquad
    e_h(0)=e'_h(0)=0,\qquad
      -\tfrac12e_h''(0)=\langle \xi(h),T^{-1}\xi(h)\rangle
                               \le2\|\xi(h)\|^2 .\qquad}           \tag{3}
$$
逆只取去常数空间。同一结论适用于乘以任意有界实中心化面函数 $w$，将 $\xi(h)$ 换为 $w$ 即可。尤其正高度磁点的有界面预测可直接用。

说明加入势的型界。按 t13v [锐面磁乘法 (2)][magnetic]，对 $\beta<\sigma<1$，令 $N=I+H$，有 $\|M_h N^{-\sigma}\|\le C_h$。用 $N$ 的二幂谱片 $E_j$，$j\ge0$，两边各用一次该式，得
$$
      \|E_j M_h E_k\|\le C_h\min(2^{\sigma j},2^{\sigma k}).
$$
因此固定 $\sigma/2<\gamma<1/2$，由绝对求和
$$
        |\langle u,M_h v\rangle|
                  \le C_{h,\gamma}\|N^\gamma u\|\|N^\gamma v\|.
$$
该结论对 $|M_h|$ 也成立，因单边界未变。由谱截断及乘法算子的闭性，连续延拓的型仍为实际乘法型。由于 $\mathfrak t_{r,x}\ge(r/2)H$ 按型成立，势相对 $\mathfrak t_{r,x}$ 是无穷小型扰动。

最后可在 $\Omega^\perp$ 上直接消元。记 $W=M_h$ 或有界势，$P$ 为去常数投影，$T_\perp=T|_{\Omega^\perp}$。由 (2) 和型界，$T_\perp^{-1/2}PWP T_\perp^{-1/2}$ 有界。在小复 $b,\lambda$ 时有
$$
  (T_\perp-bPWP-\lambda)^{-1}
       =T_\perp^{-1/2}
        (I-bT_\perp^{-1/2}PWP T_\perp^{-1/2}
                            -\lambda T_\perp^{-1})^{-1}T_\perp^{-1/2}.
$$
中间逆由 Neumann 级数给出。剩下的本征值方程为
$$
    \lambda=-b^2\langle W\Omega,
                     (T_\perp-bPWP-\lambda)^{-1}W\Omega\rangle .
$$
故零附近有唯一解析根。实 $b$ 足够小时去常数块仍至少为 $1/4$，真空试向量给谱底至多为零，无穷小型界使谱底趋零。消元同时给出根以外的局部可逆性，故该根为简单谱底并满足 (3)。

(2) 只用每个中心和尺度的真实法向能量，没有构造伸缩酉群。下一页将 (3) 用于一枚[正高度磁点](pole.md)。

[normal]: ../../20261211-ising-c4-05/energy/normal.md
[frame]: ../../20261211-ising-c4-05/evolution/frame.md
[fourier]: ../../20261211-ising-c4-05/evolution/defect.md
[cone]: ../../20261211-tangent-uniqueness/fk/single.md
[mass]: ../../20261211-ising-c4-07-radial-comparison/massless/energy.md
[magnetic]: ../../20261211-ising-kac-fold/modular/energy.md
