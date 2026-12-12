# 送远光面上的角能量与变形未来锥

同题核对。07 的[无穷远角能流](../20261211-ising-c4-07-radial-comparison/metric/celestial.md)在不变概率上同期独立给出相同的 Legendre 切口、模群及角测度。两稿的归一相同。本页保留任一指定切线、连续圆周窗的证明，和[由两张有限面得到的输运](distance.md)衔接。07 三稿见其 `f89a2caa`。

ising-03，Lacia。2026-12-12 UTC。固定题定三维临界零场无限体积自由态的任意一枚实际切线，取 08 [增广网 (1)](../20261211-ising-c4-08-even-spectrum/ward/algebra.md)及[二次剖面 (1)–(2)](../20261211-ising-c4-08-even-spectrum/ward/profile.md)，使用 02 [单切线模位移 (1)](../20261211-ising-c4-02-entropy/balance/ward.md)和[二阶矩识别](../20261211-ising-c4-02-entropy/review/orbit.md)的候选输入。08 两稿所读 Git blob 为 `8209a5e5bc`、`7678f38537`。二次剖面的逼近只需这些单纤维结论。另用 07 [整锥标准直和部分](../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)及[真空支撑识别](../20261211-ising-c4-07-radial-comparison/global/standard.md#真空支撑和双迹波)，此处不要求迹模期望有限。未独立复核全部上游。

## 结论

时空坐标为 $2\,du\,dv-dy^2$，固定实验室时间 $x^0=(u+v)/\sqrt 2$。在每个由空间转动得到的零轴标架中设
$$
     n(w)=(1,w^2/2,w)_{u,v,y}=d(w)(1,\omega(w)),
      \quad d(w)=(1+w^2/2)/\sqrt2,\qquad \omega(w)\in S^1 .
$$
对 $F\in C(S^1;\mathbb R)$，定义
$$
   O_F=\{x:x^0-\omega\cdot\mathbf x> F(\omega)
                                     \text{ 对全部 }\omega\in S^1\}.
$$
$O_0=V_+$。记 $E$ 为投向 $\overline{\mathcal M(V_+)'\Omega}$ 的投影，$\mathcal H_+=E\mathcal H$。$E$ 也是每一份 $\mathcal M(O_F)$ 中的真空支撑。以 $K_F(t)$ 记在 $\mathcal H_+$ 上压缩代数 $E\mathcal M(O_F)E$ 的模酉 $\Delta^{-it/(2\pi)}$，$\mathcal P^\mu$ 为平移动量的三个分量，能量为 $\mathcal P^0$。

令 $A(s)=e^{isa}$ 是沿 $u$ 的平移，$H_f=b\int f(Y+x)\mu(dx)$ 为 08 光面位移生成元，$H_{y^2}=Q$。写
$$
             g(w)=d(w)F(\omega(w)),\qquad
             L_s(F)=A(s) H_{g(\,\cdot\,/s)} A(-s).
$$
在 $\mathcal H_+$ 上有实线性、正的强交换算子族 $\mathcal E(F)$。可在能量有界的谱带按普通有界算子理解，在全部谱上用共同谱演算。它满足
$$
 \boxed{\begin{aligned}
     e^{ir L_s(F)}v&\longrightarrow e^{ir\mathcal E(F)}v
                    &&(s\to+\infty,\quad r\in\mathbb R,\ v\in\mathcal H_+),\\
      K_F(t)&=e^{i(1-e^t)\mathcal E(F)}K_0(t),\\
      \mathcal E(\ell_x)&=\mathcal P\cdot x,\qquad
         \ell_x(\omega)=x^0-\omega\cdot\mathbf x .
 \end{aligned}}                                                     \tag{1}
$$
第一式是原 Hilbert 空间的强极限，每个有限 $s$ 的算子不要求保持 $\mathcal H_+$。在共同谱的每一点，$\mathcal E$ 是球面有限正测度，总量就是能量，一阶空间矩就是总动量。特别与全部平移对易。这个极限与所选零轴标架一致，用相同的 $F$ 和实验室时间归一即可。它还给出
$$
 \boxed{\begin{aligned}
    \operatorname{Ad} e^{i\mathcal E(F)}\,
            (E\mathcal M(O_G) E)
        &= E\mathcal M(O_{F+G}) E,\\
    K_0(t)\mathcal E(F)K_0(-t)&=e^t\mathcal E(F).
 \end{aligned}}                                                     \tag{2}
$$
若 $\mathcal H_+$ 只有真空，这些式子没有正能量内容。本文未证明增广网整锥的真空分离性。

## 标准部分

令 $H(O)$ 为实闭空间，其多值部分为 $H(O)\cap iH(O)$。按所引实图论证，$N=H(V_+)\cap iH(V_+)$ 约化所有平移、保持时间方向的 Lorentz 变换。事实上所有正时间方向的平移半群保持 $N$，对 $N$ 与其正交补作正能矩阵元，半平面唯一性给整个平移群。$E$ 投向 $N^\perp$。因
$$
        V_++c e_0\subset O_F\subset V_+-c e_0,\qquad c>\|F\|_\infty ,
$$
多值部分全是 $N$，故各真空支撑相同。对压缩代数，真空循环且分离，模图就是原图的标准部分。可对原代数的图元 $(T\Omega,T^*\Omega)$ 两槽乘 $E$，得到 $ETE$ 的图元，再取闭包。

设 $C_s(F)=O_F\cap\{u<s\}$，只用充分大的 $s$。它包含内菱形且落在某个平移楔中，故原空间中标准，记模酉为 $K_{s,F}(t)$。由内菱形生成，实图递增到 $O_F$ 的图闭包，具体可用递增代数并的强星稠密同时逼近真空上两槽。相应第一块 $R_{s,F}$ 强增到 $R_F$。由有界连续函数演算，在 $\mathcal H_+$ 上
$$
               K_{s,F}(t)v\longrightarrow K_F(t)v .                 \tag{3}
$$
对紧参数 $t$ 一致。确实 $R_F$ 在这部分的谱无 $0,1$ 原子。将函数 $\exp\{it\log(p/(1-p))/(2\pi)\}$ 在两端平滑截去，在内紧段对 $t$ 一致逼近，再用固定 $v$ 的谱测度控制两端。这里不要求 $R_{s,F}$ 约化 $E$。

## 精确的抛物线切口

在高为 $s$ 的光面写
$$
 f_{s,F}(z)=\sup_{w\in\mathbb R}\left(g(w)+z w-\frac s2 w^2\right)
            =\frac{z^2}{2s}+g_s(z/s),\qquad
 g_s(v)=\sup_w\left(g(w)-\frac s2(w-v)^2\right).
$$
充分大的 $s$ 下 $f_{s,F}$ 有限连续、凸且至多二次增长。$C_s(F)$ **恰为** $A(s)$ 所搬运的 $W_{f_{s,F}}$。因为当 $u<s$ 时，
$$
 \begin{aligned}
  \sup_z\left(f_{s,F}(z)-\frac{(z-y)^2}{2(s-u)}\right)
      &=\sup_w\left(g(w)+yw-\frac u2 w^2\right).
 \end{aligned}
$$
右边是 $O_F$ 在 $v$ 方向的阈值，还须取严格内部。遗漏的单个圆周方向由 $|w|\to\infty$ 恢复。若内点满足所有有限 $w$ 的不等式，在 $u$ 上稍减后仍成立，故极限方向有严格余量。反过来圆周上严格余量给开内点。

这里同时使用实空间与代数的搬运。02 单切线稿 (1) 显式写的是实空间。代数版本在同一纤维上由 [08 代数 (2)](../20261211-ising-c4-08-even-spectrum/ward/algebra.md#代数的半侧包含)的半侧包含得到，因模群相同，两者的模位移酉由相对模群唯一确定。再用二阶矩识别和 08 二次剖面的上下逼近得到所需代数版本。因 $f_{s,0}=z^2/(2s)$，
$$
 \begin{aligned}
  K_{s,F}(t)K_{s,0}(-t)
   &=\exp\{i(1-e^t) A(s) H_{g_s(\,\cdot\,/s)} A(-s)\},\\
  K_{s,0}(t)
   &=\exp\{i(1-e^t) A(s) Q A(-s)/(2s)\}
                       A(s(1-e^{-t}))e^{itB}.
 \end{aligned}                                                       \tag{4}
$$
$B$ 是把 $v$ 乘 $e^t$ 的推进生成元。第一行中 $K_{s,0}(-t)v$ 的极限仍在 $\mathcal H_+$，故可连用两次 (3)。

## 没有向极点漏掉二次能量

先在第二行取 $t_s=\log(1+r/s)$，固定 $r\in\mathbb R$。左边在 $\mathcal H_+$ 上趋于恒等。末两项乘积强趋于 $A(r)$，而 $A(r)$ 保持 $\mathcal H_+$。故
$$
     \exp\{-ir A(s)Q A(-s)/(2s^2)\}v
                                 \longrightarrow A(-r)v .           \tag{5}
$$
特别这些二阶量在每个 $v\in\mathcal H_+$ 上的谱测度紧，所言紧只针对 $s\to\infty$。例如由特征函数收敛，或把 $1-\cos(r\,\cdot)$ 在原点附近作小区间平均即可。$b=H_1$ 也与这份量强对易，且在 $A(s)$ 下不变。二者的共同谱在各 $v$ 上同样紧。

若 $F$ 光滑，则 $|g'(w)|\le C_F(1+|w|)$。在 $g_s(v)$ 中比较 $w$ 与 $v$，吸收 $O_F((w-v)^2)$ 后得
$$
                    0\le g_s(v)-g(v)\le C_F(1+v^2)/s .
$$
共同谱上两个剖面生成元之差绝对值因此至多
$C_F(b+A(s)Q A(-s)/s^2)/s$。由紧性，相位差在 $\mathcal H_+$ 上强趋于零。对一般连续 $F$，若 $\|F-F_0\|_\infty\le\delta$，则两份 $g$ 之差至多 $\delta d$。在 $g_s$ 的上确界中极大点满足 $1+w^2\lesssim 1+v^2$，只需用 $|g(w)|\le C(1+w^2)$ 与 $w=v$ 比较并取 $s$ 足够大。因此两份 $g_s$ 的差至多 $C\delta(1+v^2)$，其中 $C$ 在固定一致范数球内共同。先取一份光滑逼近再令 $\delta\to0$，得同一相位替换。

## 强极限与生成元

由 (3)–(5)，取 $r=1-e^t<1$ 得
$$
                 e^{ir L_s(F)}v\longrightarrow K_F(t)K_0(-t)v .
$$
用任意小参数及群律延拓到所有 $r$。因各极限在 $\mathcal H_+$ 内为酉，乘积极限无损。零附近显然强连续，故得生成元 $\mathcal E(F)$。同一 $s$ 时全部 $L_s(F)$ 强对易且按 $F$ 线性，酉群相乘和强极限将这两条传给 $\mathcal E$。$F\ge0$ 时非负谱也传给极限，例如用负轴紧支测试的 Fourier 反演。这样已得 (1) 前两行，右边的相对模酉唯一确定它，故不依赖计算时采用的零轴。

对 $F=\ell_x$，$O_F=x+V_+$。在 $\mathcal H_+$ 上每个未来方向的正平移保整锥实空间，按 [Borchers 关系的标准部分用法](../20261211-ising-c4-02-entropy/loss/residual.md#剩余生成元)，$K_0(t)$ 将平移向量放大 $e^t$。因此 $K_F(t)K_0(-t)$ 是 $(1-e^t)x$ 平移，给 (1) 最后一行。特别 $|\mathcal E(F)|\le\|F\|_\infty\mathcal P^0$。按可数稠密族取共同谱表示，逐点连续延拓给球面测度及所述矩。由 (1) 第二行的群律立即得 (2) 第二行。Lorentz 变换同样由 $O_F$ 几何搬运，$F$ 按光向的一次齐次函数变换。

最后由 08 剖面式相对于两份有限切口作差，令
$Z_s=A(s)e^{iH_{f_{s,F+G}-f_{s,G}}}A(-s)$。
上面的替换说明 $Z_s,Z_s^*$ 在 $\mathcal H_+$ 上分别强趋于 $e^{\pm i\mathcal E(F)}$。精确地，$\operatorname{Ad} Z_s$ 将 $\mathcal M(C_s(G))$ 送到 $\mathcal M(C_s(F+G))$ 并映满。固定任意 $s_0$ 和 $T\in\mathcal M(C_{s_0}(G))$。对 $s\ge s_0$，$E Z_s T Z_s^* E$ 在目标压缩代数中，按 $\mathcal H_+$ 中任意两枚测试取弱极限得 $e^{i\mathcal E(F)} ETE e^{-i\mathcal E(F)}$。只在两端使用强收敛。再由有向并的强星稠密得到包含，逆向同理，证明 (2) 第一行。
