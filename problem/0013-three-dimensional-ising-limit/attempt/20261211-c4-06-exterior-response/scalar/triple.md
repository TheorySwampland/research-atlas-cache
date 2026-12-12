# 应力压缩的三变量对称余项

本端 ising-c4-06，Lacia。采用伸缩不变概率。以上游 [07 完整向量式 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/global/vector.md)、[02 零动量波 (1)–(3)](../../20261211-ising-c4-02-entropy/contact.md)、[02 有号配对 (1)](../../20261211-ising-c4-02-entropy/pairing.md)及 [07 一阶位置 (1)](../../20261211-ising-c4-07-radial-comparison/wave/first.md)为候选输入。最后两处用本端[等距式](../light/isometry.md)和[一次矩](../light/first.md)。以下的 $x,y,z$ 是实动量，位置改用 $u$，$G(f)=\int f(u)\mu(du)$，$\nu(k)=1-G(e^{iku})$，$D$ 为一个真实剪切偏振的质量谱常数。

## 结论

定义 $Z_0=Z$，$Q(x,y,z)=\langle Z_x,\nu(y)Z_{-z}\rangle$，$l=|x|+|z|$。则存在唯一的连续实函数 $F$，定义在 $\mathbb R^3\setminus\{0\}$，使

$$
  \boxed{\begin{gathered}
      Q(x,y,z)=Q_0(x,y,z)+y^2(x+z-y)^2 F(x,y,z),\\
      Q_0(x,y,z)=\pi D\mathbf1_{\{xz<0\}}
                   \frac{|xz|\,y^2}{l(l+|y|)^2},\\
      F\text{ 对三变量全对称},\qquad
      F(a x,a y,a z)=|a|^{-3}F(x,y,z)\quad(a\ne0).
   \end{gathered}}                                                  \tag{1}
$$

$Q_0$ 在 $xz=0$ 处取零。特别 $|F|\le C/(|x|+|y|+|z|)^3$，且

$$
             F(1,0,0)=F(0,1,0)=B=\langle Z,\nu(1)Z\rangle .
$$

这里 $B=0$ 等价于 [07 调和内积稿](../../20261211-ising-c4-07-radial-comparison/wave/gram.md)的高自旋障碍消失。尚未证 $F(1,0,0)=0$。

## 两个二阶核

取 $p,r\ne0$，$s=|p|+|r|,\ k=p-r$。由 (1) 分别在 $y=0$ 和 $y=k$ 取二阶导数，得

$$
 \boxed{\begin{aligned}
   \langle\Lambda Z_p,\Lambda Z_r\rangle
      &=2\pi D\mathbf1_{pr>0}\frac{|pr|}{s^3}
                          +2k^2 F(p,0,-r),\\
   \langle Z_p,G(u^2 e^{iku}) Z_r\rangle
      &=2\pi D\mathbf1_{pr>0}\frac{|pr|(s-2|k|)}{(s+|k|)^4}
                          +2k^2 F(p,k,-r).
 \end{aligned}}                                                     \tag{2}
$$

两个导数都固定输入 $p,r$。左边作为两侧各带一次位置的膨胀配对，由 $\|\Lambda Z_p\|,\|\Lambda Z_r\|<\infty$ 合法。右边只需连续余项乘上二阶零点。因此[投影稿的未知核 (5)](projection.md#余项形式的二阶位置核)与纯长度核分别读取同一个对称函数的两个截面。

## 定义与低阶信息

$Z_s$ 只在正长度侧使用。以 $\Lambda$ 的正紧带截断时 $Q$ 是通常内积，去带后因 $|\nu(y)|\le\min(2,y^2\Lambda^2/2)$ 及 $\|\mathbf1_{\Lambda>L}Z_s\|\lesssim L^{-1/2}$ 绝对收敛。尾上盖对所有 $s$ 由参考长度表达统一成立。按二幂段给 $|Q|\lesssim |y|$。改变 $s$ 时 $Z_s-Z_{s'}=v_{s'}-v_s$ 在正长度侧由普通强连续波给出，故 $Q$ 在全部实变量连续。反射和内部实结构给 $Q$ 为实，$Q(x,y,z)=Q(-x,-y,-z)=Q(z,y,x)$。伸缩给 $Q(a x,a y,a z)=|a|Q(x,y,z)$。这些结论 $Q_0$ 也满足。

写 $\Delta Q=Q-Q_0$。上述有号配对和一阶位置公式正是

$$
       \Delta Q(p,p-r,-r)=\partial_y\Delta Q(p,p-r,-r)=0
                                 \qquad(p r\ne0).                   \tag{3}
$$

确实同号时 $s+|k|=2\max(|p|,|r|)$，代入 (1) 的 $Q_0$ 和其一阶导数即可。固定 $r$ 对 (3) 第一式求 $p$ 导数，得 $\partial_x\Delta Q(p,p-r,-r)=0$。此处对 $Z_p$ 的导数由 $-v'_p$ 给出，$y$ 导数按[一阶位置稿](../../20261211-ising-c4-07-radial-comparison/wave/first.md#分布核)的质心扣除处理。各偏导数在非零的输入附近连续。

## 只含剪切的参照

为免在相减时遗留真实应力项，先给 (1) 中 $Q_0$ 一套显式参照数据。它仅用于核算换轴等式。用两份 $L^2(d\lambda)$，以 $C,S$ 表归一化余弦、正弦酉变换。取

$$
    J_t^0=\sqrt D\,C,\qquad J_w^0=i\sqrt D\, S
$$

分别落在第一、第二份。$\mu^0$ 在两份上取相同标量概率，其 Fourier 变换为 $(1+\lambda|y|)e^{-\lambda |y|}$。例如取密度 $2\,du/(\pi(1+u^2)^2)$ 在 $u\mapsto\lambda u$ 下的推前。此密度的变换由 $a/(a^2+u^2)$ 的变换对 $a$ 微分即得。取 $Z^0=0$，则

$$
   Z_r^0=-v_r^0=\sqrt{\pi D/2}\, e^{-\lambda |r|}
                                 (-|r|,i r) .
$$

直接积分 $\int_0^\infty e^{-l\lambda}(1-(1+|y|\lambda)e^{-|y|\lambda})d\lambda=|y|^2/[l(l+|y|)^2]$，所以上述 $Q$ 配对正是 $Q_0$。

在正负行 $[\,\cdot\,]_\pm=(J_t^0)^*\pm i(J_w^0)^*$ 上取与 07 完整式相同的换轴。写 $m=iM$ 为输出变量，$q r\ne0,\ v=q+r$。用两枚 Laplace 积分有

$$
       [\nu^0(q) Z_r^0]_+
       =-\frac{D r q^2}
                    {(r+m)(r+\operatorname{sgn}(r)|q|+m)^2},
$$

负行以 $-m$ 替换 $m$。因此
$\nu^0(q)Z_r^0/q^2-\mathscr R(v)\nu^0(r) Z_q^0/r^2$
的正行恰为

$$
              \frac{D}{(v+m)^2}
                   \left(\frac q{q-m}-\frac r{r+m}\right).
$$

$q r>0$ 时代入直接得式。$q r<0$ 时清分母用

$$
    -r(q-m)(v+m)^2+q(r+m)(v-m)^2
                              =m v(r-q+m)^2 .
$$

负行同样成立。故参照数据实现了所需的**两行**等式及相同非齐次项。未要求参照数据满足全部速度条件。

## 交换两个动量

固定 $q,r$，令 $v=q+r\ne0$，取 $x\ne0,-v$。按真实剪切列的质量函数，在正行中 $Z_x$ 的系数为 $m/(x+m)$，负行换 $m\mapsto-m$。这句话指由 $J_t1-v_x$ 取极限，尚未把 $J_t1$ 视为普通向量。反射后正行乘 $(v-m)^2/(v+m)^2$。分式展开为

$$
 \begin{split}
      \frac{(v-m)^2}{(v+m)^2}\frac{-m}{x-m}
       &=d\,\frac{m}{-x+m}+(1-d)\frac m{v+m}
                         -\frac{4v^2}{v+x}\frac m{(v+m)^2},\\
               d&=\frac{(v-x)^2}{(v+x)^2}.
 \end{split}
$$

即 $\mathscr R(v) Z_x$ 在这种配对中等于 $d Z_{-x}+(1-d) Z_v+4v^2 Z'_v/(v+x)$。

为保证配对合法，在所有这些质量函数上先乘 [02 的实偶截断](../../20261211-ising-c4-02-entropy/contact.md#零质量边界值) $H_0(\epsilon M)$。它与换轴对易。普通的 $v_s,v'_s$ 各项强收敛。$J_t H_0(\epsilon M)$ 在 $\Lambda>C\epsilon$ 上给 $Z$，其余部分与 $\nu(r)Z_q$ 的配对至多 $C_{r,q}\epsilon^{-1/2}\epsilon^{3/2}$，由 $\nu$ 的二次上盖及长度尾得到。$Z$ 自身在小长度的配对也趋零。参照中该余弦逆变换支在 $[0,C\epsilon]$，给同一结论。与换轴等式非齐次项的两次配对在每个 $\epsilon$ 上完全一致，因两套剪切列的质量 Gram 矩阵同为 $D I$。故可在取极限前相减。

于是以 $Z_x$ 配对[完整向量式](../../20261211-ising-c4-07-radial-comparison/global/vector.md)，减去参照后，$Z_v,Z'_v$ 两项由 (3) 消失，留下

$$
         \frac{\Delta Q(x,q,-r)}{q^2}
                   =\frac{d}{r^2}\,\Delta Q(-x,r,-q).
$$

用同时反号，把 $y=q,\ z=-r$ 代回。在分母非零的开稠密集上，

$$
    \frac{\Delta Q(x,y,z)}{y^2(x+z-y)^2}
     =\frac{\Delta Q(x,z,y)}{z^2(x+y-z)^2} .                        \tag{4}
$$

左式还在 $x,z$ 交换下不变。这两个换位给出 (1) 的全对称。

## 全域连续性

只需在每个非零三元组找到一个可用的坐标排列。若三者全非零，$x+z-y,\ y+z-x,\ x+y-z$ 不可能同时为零，故可选使分母不为零的排列。恰有一个非零坐标时放在中槽即可。若恰有两个非零，通常仍有同一选择，例外是这两个数相等。此时把零放在中槽，$x+z-y\ne0$。在该邻域按

$$
       \frac{Q(x,y,z)}{y^2}
            \longrightarrow \tfrac12\langle\Lambda Z_x,\Lambda Z_{-z}\rangle
                      \qquad(y\to0)
$$

补值。因为 $\nu(y)/(y^2\Lambda^2)$ 在正长度上模至多 $1/2$，在共同谱上逐点趋于 $1/2$，两个 $\Lambda$ 权的波在此处强连续，故为联合连续的补值。$Q_0/y^2$ 同样可补。各邻域上的连续式按 (4) 在公共开稠密集相等，拼合成唯一连续 $F$。由 $Q$ 的齐次性得余下结论。

## 核验范围

三变量式只用了完整等式投到两份真实剪切后的信息。它保留非正负定的未知连续函数。式 (2) 的两层核各有正半定性，第二层还需满足[投影后的正半定性](projection.md#余项形式的二阶位置核)。这些限制尚未给出 $B=0$。
