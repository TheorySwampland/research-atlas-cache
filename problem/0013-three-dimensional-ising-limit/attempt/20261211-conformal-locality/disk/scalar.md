# 单轴存留的一个标量

Lacia。采用[单轴存留 (1)–(7)](survival.md)、[单磁质量与长度 (1)–(2)](../light/scalar.md)、t16x [共同谱的高斯筛阶 (1)–(6)][gauss]、08 [时间轴交 (2)][time]、t16y [零质量首项 (1)–(6)][charge]及各自候选前提。仍用同一紧不变集上的二点逆权 $\tau$，$P_R=\mathbf1_{P\le R}$，$\mathcal H,\mathcal Z,p,p_Q$ 如存留稿。$J_X f$ 为内部单磁嵌入，$\Phi_X=J_X1$。以下把零轴取为沿第一根空间轴，$b>0,\ Y=i\partial_k$，外测度 $db\,dY/b$。

## 等价

设 $B=\sup_j B_j$，$B_j=\int\|z_{1,j,X}\|^2d\tau(X)$。则
$$
  \boxed{\quad
       p_Q\ne0\quad\Longleftrightarrow\quad B<\infty .
       \quad}                                                       \tag{1}
$$
若 $B<\infty$，记 $z_r=\lim_{j\to\infty} z_{r,j}$ 在内部逆权直积分中的强极限，$\|z_r\|^2=B r^{2\delta}$。在
$\Omega=\{(b,Y):b>0,\ bY^2<1\}$ 上置 $r(b,Y)=\sqrt{1/b-Y^2}$。有
$$
       \operatorname{ran}p_Q=
         \left\{
           \mathbf1_{\Omega}\, g(b,Y)z_{r(b,Y)}:
           \int_\Omega |g(b,Y)|^2 B r(b,Y)^{2\delta}
                                  \,\frac{db\,dY}{b}<\infty\right\}.
                                                                    \tag{2}
$$
这里的纤维是整个逆权内部空间，不能再把 $g$ 当作可任取的切线标签函数。

## 消去中心标签

$\mathcal Z_Q$ 约化 $b,Y$。确实零旋转 $k\mapsto k+t b$ 保持单轴上端、保持全部有限共同带的并、也保持系数全零。对 $Q$ 严格留量的有限共同带波，按[存留稿 (3) 前](survival.md#转到单轴内带)即可把像放回 $\mathcal Z_Q$。任一 $W_t\mathcal Z$ 波可先按几何单位向内缩小一丝，仍有全零系数且强逼近原波，故零旋转群约化 $\mathcal Z_Q$。对 $\cos(t\sqrt b)$ 用[平方根传播 (1)–(3)][tube]，$Q$ 上端不增，且所有系数仍为零。后一项不用 Taylor 级数在无穷能量上收敛。逐质量取固定有限输出角的系数，在 $E=O(M)$ 的小复圆上可逐个固定输入角用 Taylor 截断；为免交换无穷角，先将输入作普通角截断。截后仍在相同共同带且全部系数为零。每项的乘积在相应的稍大共同带有界，按[方向稿 (3)–(4)][charge]同样的实壳及小圆计算，零质量锥的次数只与 $\cos(t\sqrt b)$ 在 $b=0$ 的有限阶 Taylor 系数卷积。再由系数连续性放回全角。这里普通角截断只用于验证**共同带上的系数**，不给截后波保留 $Q$ 的原上端。原波的余量仍可用来得 $\mathcal Z_Q$ 不变性。余弦演算给 $b$ 的全部谱投影，结合 $bY$ 的酉群即得结论。因而 $p_Q$ 也约化 $b,Y$。

令 $f$ 为一枚偶 Schwartz 函数，Fourier 原像光滑支在 $(-2,2)$。取纯时间磁波 $v_f$，单磁振幅为 $f(\sqrt E)$，对全部 $X$ 同形。按 [08 时间轴 (2)][time] 或直接用径向 Paley–Wiener，它属于某个 $P_R$，$R<1$。对任意 $\int\eta\,d\tau=0$ 的有界中心标签，$\eta v_f\in\mathcal Z$，因为各系数都是同一个 Taylor 系数乘标签的积分。

在 $b,Y$ 表示中 $v_f$ 的内部值为 $J_X F_f(b,Y,M)$，其中
$$
 F_f(b,Y,m)=\frac1{\sqrt{2\pi}}\int e^{ikY}
                f\!\left(\sqrt{b+(k^2+m^2)/(4b)}\right)dk .
$$
它关于 $m$ 是偶 Schwartz 函数，其 Fourier 原像支在 $b(Y^2+s^2)\le R$。这是对 $(k,m)$ 的二维 Paley–Wiener 直接应用
$|\Im\sqrt{4b^2+k^2+m^2}|\le |(\Im k,\Im m)|$。因此在 $\Omega$ 内，其实际长度支撑严格小于 $r(b,Y)$，非零部分的磁系数恰为 $F_f(b,Y,0)$。可取可数个 $f$ 使每个 $(b,Y)\in\Omega$ 至少一份此数非零。确实可取
$$
      f(\sqrt E)=\int_0^1 J_0(2\sqrt{h E}) g(h)\,dh ,
                   \qquad g\in C_c^\infty(0,1).
$$
按 t16y [横向反演 (5) 前][transverse]，单个核在 $m=0$ 的横 Fourier 值为
$\sqrt{2b/\pi}\,\mathbf1_{h>bY^2}\cos(2\sqrt{b(h-bY^2)})/\sqrt{h-bY^2}$。在右端开邻域取非负 $g$ 即可，再取可数稠密族。

现在 $x\in\operatorname{ran}p_Q$。由 $b,Y$ 约化性，可把与 $\eta v_f$ 正交逐点读出。在[存留稿 (7)](survival.md)中用上述内部零自旋测试，得到
$$
           F_f(b,Y,0)\int\overline{a(X)}\,\eta(X)\,d\tau(X)=0 .
$$
这里 $a$ 是该纤维的标签函数，允许依赖于 $b,Y$，属于 $L^2(d\tau)$，因为固定正有理短带已有共同非零的磁余弦测试。用可数个标签及 $f$，得几乎处处 $a$ 为常数。若 $x\ne0$，由存留稿立即得 $B<\infty$，且 $\operatorname{ran}p_Q$ 包含在 (2) 右侧。后一句在 $r(b,Y)$ 的非有理端点上用短带从内逼近、无正长度原子以及[逆权 (3)](inverse.md)给出的范数连续性。

## 有限平均下的全部零质量系数

反设 $B<\infty$。嵌套投影给 $z_r$ 的强极限，按 [12 真交稠密][finite] 给真实长度带上的相容泛函 $c(u)=\langle z_r,u\rangle$。对每个 $l>\delta$ 有
$$
            |c(u)|\le C_l\sqrt B\,\|(1+\Lambda)^l u\|,
               \qquad  c(e^{-M^2}u)=c(u)
                     \quad(\operatorname{supp}_\Lambda u\text{ 有界}).
                                                                    \tag{3}
$$
由长度二幂分割和半径 $r\mapsto r+|t|$ 的质量余弦传播，完全同[逆权稿 (7) 后](inverse.md)，在直积分中先有 $c(\cos(tM)u)=c(u)$，随后按 Gaussian 积分即可。

对任意 $v\in P_L\mathcal L$，在 $b>0,k\in\mathbb R$ 的内紧矩形上有
$$
 \boxed{\quad
    c(v(b,k))
       =\sum_{H\ge0} E_0^H
                  \sum_{|m|\le H} e^{im\theta_0} c_{H,m}(v),
   \qquad E_0=b+\frac{k^2}{4b},\quad
            E_0 e^{i\theta_0}=\frac{k^2}{4b}-b+ik .
        \quad}                                                      \tag{4}
$$
其中 $c_{H,m}$ 是全部纤维积分后的物理系数。等式按局部二次函数读取。输入内部长度不超过 $\sqrt{L/b}$，所以左端由 (3) 定义。特别地所有系数为零必使左端为零。

核对无穷次数与真长度的顺序。先按 (3) 乘 $e^{-M^2}$。用 t16x [高斯稿 (2)–(6)][gauss]按 Jacobi 总次数 $H$ 展开，各项在 $(1+\Lambda)^l$ 图内绝对可和。该稿给 $H>N$ 的和上盖 $C e^{-cN\log(2+N)}\|v\|$，也允许先配外矩形上任意二次测试。对固定 $H$，把各质量乘子的余弦原像在半径 $T$ 截断，所得向量在真实长度 $2T$ 以内、$|S|\le H$，故 $c$ 可以直接按低质量首项读取。撤截断时 (6) 的固定 $H$ 误差在长度图趋零，截后标量质量窗在零点的值也收敛。在静止零行的单磁重数上，原第 $m$ 角是
$p_{\operatorname{sgn}m}^{|m|} F_m(M,E)$。Jacobi 正交层把 $F_m$ 取成 $E$ 的 $H-|m|$ 次多项式；除最高项外，逐项多出正次 $M$，见[方向稿 (3)][charge]的 $E=Mx$ 换元。具体把 $F_m$ 在 $|E|\le 2M$ 展到该次数，其余项是固定质量下行范数乘 $O_{H,L}(M^{H-|m|+1})$。每项写回 $E$ 后，低次项均至少有一次 $M$，其平均代价至多 $C_{H,L}\epsilon/h_X(\epsilon)$，在 $0<M\le\epsilon$ 趋零。最高项的首系数为 $c_{H,m}^X(v_X)$。还原外多项式，$M^2$ 可置零，得到 (4) 第 $H$ 项。此处先按固定 $H$ 读取首系数，最后借绝对可和放回全级数，没有对无穷次共用一个低质量误差常数。

## 恢复单轴的全部像

若 $v\in W_t\mathcal Z$，则 $v\in P_L\mathcal L$ 对某个有限 $L$ 成立，且 $Q\le1$。因系数全零，(4) 给 $c(v(b,k))=0$。在每段正紧 $b$ 上，内部长度一致有界，故可对 $k$ 作酉 Fourier 变换，得到几乎处处
$$
                 \langle z_{r(b,Y)},v(b,Y)\rangle=0 .
$$
因此 (2) 右侧与所有这些波正交，即包含在 $\operatorname{ran}p_Q$。这证明 (1)–(2)。以 $1/\infty=0$ 记，另有一份实际读数
$$
 \boxed{\quad
      \|p_Q v_f\|^2=
       \frac1B \int_\Omega
          \frac{|F_f(b,Y,0)|^2}{(1/b-Y^2)^\delta}\,\frac{db\,dY}{b}.
       \quad}                                                       \tag{5}
$$
$B$ 有限时由一维投影，$B$ 无限时由 (1) 得到。右边不含 $B$ 的积分有限，亦可直接在 $b\downarrow0$ 用 $F_f=O(\sqrt b)$，大 $b$ 任意快降，$Y\sqrt b$ 靠近端点的权可积。对上述任意非零径向 $g$，此积分严格正。因为 $F_f$ 的零质量横 Fourier 若恒为零，反演给 $f(\sqrt{E_0})=0$ 几乎处处，$E_0$ 遍历正半轴，即 $g=0$。

因此只用**一枚预定的非零纯时间磁波** $v_f$ 就可检验 (1)。在 03 [角谱极限 (2)–(3)][limit] 中取 $p v_f$ 即可，因为 $v_f-p v_f\in\mathcal Z$。特别地 $B<\infty$、$D_0\ne0$、某一角的 $D_m\ne0$ 三者等价。这里 $D_m$ 是 03 的递减极限，和本端推进速度 $D_i$ 分开。

**待证。** 尚未得到 (5) 的左端严格正。它只是把同一缺口从内部高自旋增长换成一份有界量的必要充分条件。即使 (5) 正，也还需处理全一分支以外的情形。

[gauss]: ../../20261211-ising-kac-fold/generator/gaussian.md
[time]: ../../20261211-ising-c4-08-even-spectrum/crest/poly.md
[charge]: ../../20261211-scale-rigidity/mirror/casimir.md
[finite]: ../../20261212-ising-12-scale-flow/finite.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
[transverse]: ../../20261211-scale-rigidity/sphere/transverse.md
[limit]: ../../20261211-ising-c4-03-even-channel/jet/limit.md
