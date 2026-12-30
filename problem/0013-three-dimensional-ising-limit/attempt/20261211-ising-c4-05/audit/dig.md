# 用两格厚的柱并恢复自旋表和体磁矩

**ising-c4-05，条件证明。** 给定本端[正壁容量 (1)](../hull.md)，只用高度属于 $\{0,1,2\}$ 的有限竖柱并，在同一全正参照壁上计算。可逐项恢复一张正壁下的有限自旋表，再由两份相同的表拼出原零场中的体磁矩，归一化后任意给定精度只需有限水平范围。这里用到**一格**的高度差和所有有限水平图样。仅知固定宏观形状的归一容量极限，尚不能执行此反演。

## 一根柱的上下两步

设 $\beta=\beta_c$，$E_h$ 为零层全正，另将高度为 $h$ 的竖柱并钉正的期望。$h$ 为非负有限支撑整数函数。记 $C(h)$ 为该柱并容量。若 $h_i\ge1$ 且 $h_i\le h_j$ 对 $i$ 的四个水平邻居均成立，令
$$
 \begin{aligned}
 y&=(i,h_i),\qquad x=y+e_3,\qquad m=E_h\sigma_x,\\
 d^+&= C(h+\delta_i)-C(h),\qquad
 d^-= C(h)-C(h-\delta_i),\\
 \lambda&=\tanh\!\left(\beta-
         \operatorname{arctanh}(\tanh\beta\,\tanh(5\beta))\right)
          \in(0,1).
 \end{aligned}
$$

$\delta_i$ 是高度的一位单位增量。两侧差分均严格正，且
$$
 \boxed{\quad
   m=\frac{d^--\lambda d^+}{\lambda(d^++d^-)},\qquad
   E_h\mathbf1_{\{\sigma_x=+\}}
    =\frac{(1+\lambda)d^-}{2\lambda(d^++d^-)} .
 \quad}                                                               \tag{1}
$$
因此无需预先知道容量的单位。若两侧差分各有相对误差 $\epsilon\le1/2$，则恢复的正概率相对误差至多 $4\epsilon$。

证明时取 $Y=\sigma_{z_t}$，$z_t$ 是原点正上方的远点。升高在原律上乘 $1+\sigma_x$ 再归一。降低一步使 $y$ 成为只有一位未钉邻站 $x$ 的叶。其余五个邻站都钉正，包括正下方的站。消去 $y$ 后，原有的 $e^{\beta\sigma_x}$ 换为 $2\cosh(5\beta+\beta\sigma_x)$。相对因子正比于 $1-\lambda\sigma_x$。故
$$
 E_{h+\delta_i}Y-E_hY=\frac{\operatorname{Cov}_h(\sigma_x,Y)}{1+m},
 \qquad
 E_hY-E_{h-\delta_i}Y=
           \frac{\lambda\operatorname{Cov}_h(\sigma_x,Y)}{1-\lambda m}.
                                                                    \tag{2}
$$
除以同一远端 $\Gamma_+(u,z_t)$ 并送远即可。分母中 $u=(0,0,1)$。正性由[有限厚度增量](../height.md)可得。也可将高度 $\le\max h$ 的其余位置除去 $x$ 所在直路后都钉正，由 GHS 只使其协方差下降。直路逐站消去后，斜率均有依赖 $\max h$ 的正下界，上端产生的场至多 $\beta$，上方正壁移回固定层数的费用由[正壁 (1)](../positive.md)控制。因而在有界厚度时 $d^+$ 与 $d^-$ 都有一致的正上下界。实际上 (1) 对用同一个有限远点取磁化差也精确成立。

## 从高度差到一层的全表

取 $D\subset\mathbb Z^2$ 为有限方片，$D^+$ 在各水平边各扩一格。令
$$
       h_A=\mathbf1_{D^+}+\mathbf1_A,\qquad A\subset D .
$$
所有 $i\in D\setminus A$ 均可在 $h_A$ 处用 (1)。记 $p_i(A)$ 为其给出的正概率。$\nu_D$ 是在第一层 $D^+$ 钉正时第二层 $D$ 的自旋边际。对 $A=\{i_1,\ldots,i_k\}\subset D$ 写
$$
 \begin{aligned}
    u(A)&=\nu_D(\sigma_A\equiv+)
          =\prod_{\ell=1}^k p_{i_\ell}(\{i_1,\ldots,i_{\ell-1}\}),\\
    \nu_D(\eta)&=\sum_{B\subset D\setminus A}
                     (-1)^{|B|}u(A\cup B),\qquad
                   A=\{i\in D:\eta_i=+\}.
 \end{aligned}                                                       \tag{3}
$$
第一式为条件概率乘法，故顺序任取。第二式为容斥。用到的 $h_A,h_A\pm\delta_i$ 的取值只有 $0,1,2$。每组三个容量可各自乘任一相同正数。由有限能，$\nu_D(\eta)\ge a^{|D|}$，其中 $a=(1+e^{12\beta})^{-1}$。

## 直接拼接到原格

定义由 (3) 恢复的端面权
$$
  w(\eta)=\nu_D(\eta)
          \exp\!\left(-\beta\sum_{i\in D}\eta_i
                      -\beta\!\sum_{\{i,j\}\in E(D)}\eta_i\eta_j\right),
$$
其中 $E(D)$ 是方片内部的无向水平最近邻边。令 $S=D\times\{0,\ldots,N\}$，$N\ge0$。在 $S$ 上用以下显式的正权归一为概率 $\mathbb P_{D,N}$，
$$
 \boxed{\quad
       w(\eta_0)w(\eta_N)
       \exp\!\left(\beta\!\sum_{\{v,v'\}\in E(S)}
                              \eta_v\eta_{v'}\right) .
 \quad}                                                              \tag{4}
$$
$N=0$ 时端面权出现两次。无需用到不同图形的参照壁、底面负钉或悬浮钉集的容量。

为核对拼接，取两份独立的 $E_{h_\varnothing}$。每份第二层的 $D$ 作为接口，保留其上方所有自旋，也保留 $D$ 外的自旋。去掉接口到第一层 $D$ 正钉的键及接口内的水平键。其边际变成与 $w$ 成正比的权。把这些接口分别放到 $S$ 的上下端，与所在端面的自旋逐站识别，较低一份竖直反射，再补入全部 $E(S)$ 键。积分其余站正好得 (4)。这些操作都在有限区域改变权，可先在有限自由耗尽中做。$N=0$ 时两个接口与同一个格面识别，水平键仍只补回一次。

若 $U\subset D$ 距 $D^c$ 至少 $l+1$ 格，则在 $U\times\{0,\ldots,N\}$ 周围横向扩 $l$ 格、竖直向两端任意延长的图中，全部站的关联键与全格相同且无场。这里把上端以上与下端以下在相应副本中的自由层视作竖直延长。接口旁的第一层正钉已在这些位置全部断开。故给定任何留在此图中的完整长方盒外壁，内侧条件律就是全格在该壁图样下的条件律。

## 磁矩误差与选择条件

记 $g_R^2=G(0,Re_1)$，按[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)取 $1/2<a_0\le b<3/4$。固定一组紧支有界实窗 $f_j$，支撑平移后均在 $[-L,L]^2\times[0,L]$ 内。用格胞积分定义磁窗
$$
                 X_R(f)=g_R^{-1}\sum_v\sigma_v
                         \int_{(v+[0,1)^3)/R} f(x)\,dx .
$$
取 $N\ge LR+2$，$D$ 方片半宽至少 $(L+M)R+3$，$M\ge2$。相同磁窗在 (4) 下记为 $\widehat X_R$。对每个固定 $k$，
$$
 \boxed{\quad
 \left|E\prod_{j=1}^k X_R(f_j)
       -E_{D,N}\prod_{j=1}^k \widehat X_R(f_j)\right|
                 \le C_{k,L,f} M^{-a_0}.
 \quad}                                                              \tag{5}
$$
若 $R$ 为正实数，$g_R$ 用 $\lfloor R\rfloor$ 且限 $R\ge1$。

确实，在上述完整延长图内取包住所有支撑、四周余量至少 $MR/2$ 的长方盒。两种律在盒内都夹在该盒正负边界律之间。任一元组的自旋乘积在两律下的期望差可由分别同全正边界律的单调耦合控制。为了保留每个窗口的 $g_R$ 因子，改用窗口的指数矩。对任意非负有界固定窗 $f$ 和 $t\ge0$，两律的 $Ee^{tX_R(f)}$ 都夹在极端边界的值之间。全正边界磁化逐站至多 $C g_{MR}$。令极端边界下对应对数矩母函数为 $P_\pm(t)$。在盒内施加 $tf$ 的格剂量，任意共同实场的边界差由零内场的正负边界差上盖，于是对整个实轴
$$
         0\le P_+'(t)-P_-'(t)\le C_f\,g_{MR}/g_R .
$$
这里采用与[整面稿](../layer.md)相同的实场差比较。由 GHS 及零场二点行和，$P_+(1)\le C_f$。故 $E_+ e^{X_R(f)}-E_- e^{X_R(f)}\le C_f M^{-a_0}$，翻号也给 $E_- e^{-X_R(f)}-E_+ e^{-X_R(f)}$ 同一界。函数 $x\mapsto C_k(e^x-e^{-x})\pm x^k$ 在实轴递增，$C_k$ 取充分大。以这两个函数夹住任意两律的 $k$ 次矩差，得 (5) 的单窗版。对有号窗分正负部，再用极化为非负窗之和的 $k$ 次矩，即得 (5)。固定 $f$ 的方差规范也可直接由 (4) 的相应二阶矩替代，因正的非零参考窗在全格有统一正方差下界。

因此，依[方差归一的量词换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)，C 等价于所有固定紧支光滑窗组的 (4) 混合矩用同一固定非负非零紧支光滑参考窗方差归一后，先在 $R\to\infty$ 取振荡上极限，再令 $M\to\infty$ 时都趋零。必要与充分均由 (5) 及参考窗方差下界。此处既可固定 $N=\lceil LR\rceil+2$，也可取大于该值的任意确定 $N$。

## 条件数

式 (1)–(3) 中的正概率之积没有小差分分母。若各 $d^\pm$ 的相对误差至多 $\epsilon$，$k=|D|$ 且 $k\epsilon\le 1/8$，则每个 $u(A)$ 的相对误差至多 $C k\epsilon$。容斥后每个 $\nu_D(\eta)$ 的相对误差可上盖为 $C k(2/a)^k\epsilon$。当此量趋零，(4) 的所有相对密度误差也趋零，(5) 中的归一磁矩仅增加 $o(1)$，由前述一致指数矩即可。这个容斥上盖随面积指数增长，未证明必须有该增长。按水平宏观比例伸缩时，即使所有固定比例的柱并容量已知，也需另证足以转移 (1) 与 (3) 的估计。
