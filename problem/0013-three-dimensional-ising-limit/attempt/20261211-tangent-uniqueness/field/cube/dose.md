# 逐剂量伸缩速度与强饱和

使用[磁荷分配 (1)–(5)](supply.md)、[几何弱源下盖 (7)](lower.md)、10 端[实轴速度 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md)和[射线变换 (4)–(5)](../../../20261211-ising-c4-10-replica-coupling/tilt/ray.md)等候选输入。在任意实际切线、任意正单位上取非零非负光滑紧支面窗 $f$。记
$$
  f_s(x)=e^{-2s}f(e^{-s}x),\qquad
  B(f)=\left.\partial_s\right|_0 q(f_s),\quad
  H(f)=q(f)-Dq(f)[f],\quad
  D(f)=|f|-q(f).
$$
$D(f)$ 表线性损失，$Dq(f)$ 表磁荷微分，$|f|=\int f$。有 $H(f)>0$，例如用[分配稿 (4)](supply.md#振幅损失)。

## 换剂量

对任意 $t>0$，
$$
   \boxed{\qquad
      H(f)\le C_0\big[H(tf)+t^{-3}B(tf)\big].
        \qquad}                                                     \tag{1}
$$
当 $t\ge1$，由 GHS 给出的 $dH(tf)/dt=-tD^2q(tf)[f,f]\ge0$ 即得。取 $0<t<1$。令 $\delta>0$ 为[弱源下盖](lower.md#三点能量中短边所占份额)的固定小数，写
$$
       a=f\mathbf1_{\{U_{tf}\le\delta\}},\qquad b=f-a .
$$
以 $\mu$ 为 $f$ 的一份分配，$\mu_a,\mu_b$ 表它在相应两个集合的限制。按[分配稿 (2)、(4)、(5)](supply.md)，
$$
  \begin{aligned}
       H(f)&\le C E_3(\mu)
             \le C'[E_3(\mu_a)+E_3(\mu_b)]\\
           &\le C''[E_3(a)+|\mu_b|]
             \le C'''[E_3(a)+H(tf)].
  \end{aligned}
$$
首标 $a$ 只用 $\mu_a\le a$，另一个集合只用 $\mu_b$ 受 $f$ 在各子集上的磁荷支配。按弱源下盖 $B(tf)\ge c E_3(t a)$，即得 (1)。

## 逐剂量下盖

置 $A=1+D(f)/H(f)$。存在统一模型常数 $C_1,C_2>0$ 使
$$
    \boxed{\qquad
        \exp\{-C_1 A^2\log(2A)\}\,H(f)
                 \le B(f)\le C_2 H(f).
         \qquad}                                                    \tag{2}
$$
上盖即 10 端的逐剂量结论。下盖无需有界首根、有限形状族或固定支撑。这里常数随线性损失比值变差，**没有**得到全部强场上的一致正比值。

由 GHS，$H$ 随剂量非减。由[射线指数和 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/ray.md#指数混合)逐项比较，$H(g)\le2D(g)$。又 $D(tf)\le t D(f)$ 于 $0<t<1$，由磁荷凹性。故在 $t=(4 C_0 A)^{-1}$，取 $C_0\ge1$，有
$$
             H(tf)\le H(f)/(2C_0),\qquad
             B(tf)/t^3\ge H(f)/(2C_0).
$$
末式用 (1)。函数 $F(v)=v^{-3/2} B(\sqrt v f)$ 由射线变换为非负测度的 Laplace 变换，故为对数凸函数。在 $v_0=t^2/4$ 有
$$
       F(v_0)\le 8 C_2 t^{-3}H(f).
$$
令 $\theta=(t^2-v_0)/(1-v_0)\ge 3t^2/4$，则
$$
    \frac{H(f)}{2C_0}\le F(t^2)\le F(v_0)^{1-\theta}F(1)^\theta .
$$
移项即得 (2)。更一般地，只要某个固定 $0<t<1$ 上 $H(tf)\le H(f)/(2C_0)$，就有 $B(f)\ge c_t H(f)$。故一次剂量的损失比值条件可以放宽。

## 若比值趋零

下面只给失败序列的必要性质。对一列任意切线和窗，假如 $B(f)/H(f)\to0$，则
$$
 \begin{gathered}
       \frac{D(f)}{H(f)}\longrightarrow\infty,\qquad
       \frac{B(tf)}{H(f)}\longrightarrow0,\\
       \frac1{C_0}\ \le\
          \liminf\frac{H(tf)}{H(f)}\le
          \limsup\frac{H(tf)}{H(f)}\ \le C_0
                           \qquad(0<t<\infty\text{ 固定}).
                                                                    \tag{3}
 \end{gathered}
$$
首项用 (2)。第二项在 $t>1$ 用 $F$ 单调，在 $t<1$ 用上段对数凸式及 $F(v_0)\le 8 C_2 t^{-3} H(f)$。再把 (1) 用于 $f,tf$ 两个方向得末式。

还能在所有非饱和点上定位逃逸。对 $0<t<\infty$ 固定及每个固定有限 $L$，
$$
 \boxed{\quad
     \int_{\{U_{tf}\le L\}} V_{\mu_f}\,d\mu_f=o(H(f)),
                   \qquad \mu_f\text{ 为 }f\text{ 的任一分配} .
      \quad}                                                        \tag{4}
$$
由[有界平方势下盖 (1)](odd-dose.md)，$a=f\mathbf1_{\{U_{tf}\le L\}}$ 满足 $E_3(a)=o(H(f))$。将 $\mu_f$ 在该集合上的限制记为 $\rho$，则 $\rho\le a$。由[混合能量 (3)](loss.md#混合能量与强度积分)及[分配稿 (4)](supply.md#振幅损失)，
$$
          \int V_{\mu_f}\,d\rho
               \le C E_3(a)^{1/3}E_3(\mu_f)^{2/3}
               =o(H(f)).
$$
这给 (4)。特别 $H(f)$ 在 (4) 对应集合上的贡献也为 $o(H(f))$，用
$d\mu_f-s_f f\,d^2x\le (1-s_f)d\mu_f\le C V_{\mu_f}d\mu_f$。

因此若真有这样的失败序列，损失须由在每个固定剂量都处于任意深屏蔽的区域承担。目前没有排除这个情形，亦未取得各窗比值恒同的选择结论。
