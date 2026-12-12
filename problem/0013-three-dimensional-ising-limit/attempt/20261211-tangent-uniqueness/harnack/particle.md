# 低动量的单粒子带与跨截面的真空压公式

取[任意长宽比的零动量分离](zero.md)及其输入。周期截面为 $C_a\times C_b$，$4\le a\le b$，动量写作 $(p,k)$，$p$ 沿长轴，$k$ 沿短轴，代表值在 $[-\pi,\pi)$。能量为归一传递本征值的负对数，记第一正能量为 $m=m_{a,b}$。$F(a,b)$ 为[平方腿稿](band.md)的柱真空过剩压，$g(a)$ 为单位面积膜过剩压，$q_a=G_{\mathbb Z^3}(0,ae_1)$，$g=\sqrt{q_a}$。以下常数与 $b/a$ 无关。

**结论。** 存在 $\epsilon,\delta,\delta_0>0$，使 $k=0,\ |p|\le\epsilon/a$ 的每个允许动量恰有一枚非常数能态 $E_{a,b}(p)\le m+\delta_0/(3a)$。它在该动量空间中为单根，该空间的其余非常数能量均大于 $m+\delta_0/a$。每个不在此动量区的能量均大于 $m+\delta/a$。每枚所选能态均翻号奇。存在连续色散 $E_a(p)$，$|p|\le\epsilon/a$，$E_a(0)=\kappa_a$，且
$$
       a|E_{a,b}(p)-E_a(p)|\le C e^{-c b/a}.                        \tag{1}
$$
于是对所有充分大的 $n/a$，
$$
       F(a,n)-n g(a)=\int_{-\epsilon/a}^{\epsilon/a}
                     e^{-n E_a(p)}\frac{dp}{2\pi}
                           + O(a^{-1}e^{-n(\kappa_a+c/a)}).         \tag{2}
$$
这是原格上不同截面之间的关系。首项并无待定磁化重叠系数。

在一条具备完整旋转不变性的实际切线上，定义 $\mathfrak m=\lim a\kappa_a$，$f(s)=\lim a F(a,\lfloor sa\rfloor)$，$p_0=\lim a^2g(a)$。这些极限沿给定切线存在。则
$$
   \boxed{\quad
      f(s)-s p_0=\frac{\mathfrak m}{\pi}K_1(s\mathfrak m)
                         + O(e^{-s(\mathfrak m+c)})\qquad(s\to\infty).
   \quad}                                                          \tag{3}
$$
其中 $K_1(x)=\int_0^\infty e^{-x\cosh u}\cosh u\,du$。误差和正隙对全部这样的切线统一。该式没有比较两条切线的 $\mathfrak m$ 或 $p_0$。

## 任意动量下的归一慢模态

沿用[零动量稿](zero.md)的 $M=\lfloor b/a\rfloor$、层块、$A(f),B(f)$ 和 $\|f\|_v=\|f\|_2/\sqrt M$，只考虑中心化的函数。设 $\psi$ 是复单位慢本征函数，按 $\|\psi\|_v=1$ 归一，并具有确定平移特征标。则
$$
  m'\le m+c_0/a\quad\Longrightarrow\quad
       c\le A(\psi)\le C,\quad B(\psi)\le C,\qquad
                      |\Delta_e\psi|\le C R_e .                    \tag{4}
$$
这里 $m'$ 为对应能量，$e$ 为单站增加，$R_e=\Delta_e P^a M_0$，$P$ 为 Markov 转移，$M_0=(a^2g)^{-1}\sum\sigma$。前一稿 (3)–(8) 的唯一修改在局部方差式 (6)。将每一份平移后的 $W_J$ 再乘单位复数，抵消 $\psi$ 的平移相位，使每一项与 $\psi$ 的内积仍为 $E|W_J|^2$。按绝对协方差求和的上盖不变。复函数的其它振荡上界可对实部和虚部分别用实估计。任意两个正交的这种慢本征函数的单位线性组合也有同样的界，常数改固定倍。下界用 $\|f\|_v\le C A(f)$，上界逐项相加。

令 $\phi$ 为递增主本征函数，按同一规范归一。由前一稿 (8)、(11) 有 $\Delta_e\phi\asymp R_e$。设 $w$ 是至多两份上述单位慢本征函数的单位线性组合。置
$$
            H=\max_e\frac{|\Delta_e w|}{\Delta_e\phi}.
$$
则 $c\le H\le C$。上界来自 (4)。任意只改一个整块的两个图样，可分别与它们的逐点上确界比较，沿有序路径对两段取和得 $A(w)\le2H A(\phi)$，故得下界。乘 $w$ 以统一相位，使达到最大值的某条边 $e_*$ 上 $\Delta_{e_*} w=H\Delta_{e_*}\phi$。于是
$$
                       h=H\phi-\operatorname{Re}w
$$
递增，且 $\Delta_{e_*}h=0$。若所用各能量均在 $[m,m+u/a]$，$u\le c_0$，则对任一固定 $K$，
$$
       0\le\Delta_{e_*}P^{(K+2)a} h\le C_K u R_{e_*}.              \tag{5}
$$
确实，先把所有指数因子都换成 $e^{-(K+2)am}$，此时精确消去。再用 (4) 估计误差。

## 用一枚平均磁窗排除额外能态

需要以下[分块报告 (10)–(11)](zero.md)的版本。设 $h$ 具有上面的递增性及 (4) 中两种振荡的上界。允许它没有确定动量。沿长轴分段，长在 $[l a,2l a]$，不足一段时用整层，$l\ge1$ 是固定整数。每段带全部短周期构成层块 $J$。若任意这样的块和 $a\le s\le2a$ 的整数时间上，平稳柱满足
$$
        \frac1{|J|}\sum_{x\in J}\operatorname{Cov}
                     (h(Z_s),\sigma_x(Z_0))\ge c_1 g,              \tag{6}
$$
则对某个只依固定参数的大整数 $K$，所有边都有
$$
                         \Delta_e P^{(K+2)a} h\ge c_2 R_e .        \tag{7}
$$
核实修改之处。前一稿的 (9) 之后用两块混合振荡局部化的论证只需要 $A(h),B(h)$ 上盖，给出每个单站协方差在远场下的绝对误差至多 $c_1 g/2$。于是 (6) 仍有一半。在报告主项中被相乘的是 $\operatorname{Cov}(Z,\sigma_i\mid\mathcal P)$ 和 $\operatorname{Cov}(h(Z_{(K+2)a}),\sigma_i\mid\mathcal P)$。第二项逐点非负且在每层块内有上述平均下界。第一项在一个报告体窗中各点两两可比，由[单根分歧簇比较 (4)](gap.md)在无场区域用固定数目小盒串联，先前的其它报告窗保持远离。故主项仍至少为 $c\tau C_j$。小剂量的二阶以上余项和逐站报告损失的求和只把常数改为依赖 $l$ 的常数，窗内平方泡界用固定数目原格图表即可。这样 (7) 不要求单站协方差处处有正下盖。

对确定动量的 $w$，写 $\langle\sigma_x,w\rangle=B e^{i(p y+k z)}$，其中层坐标 $x=(y,z)$，相位正负按同一平移约定。$|B|\le Cg$，因为把全层按该相位平均所得变量方差至多 $C a^2 q_a/(ab)$，用零模行和及 Cauchy。若由两枚同动量能态组合，$P^s w$ 的对应系数与 $e^{-ms}B$ 之差至多 $C u g$ 于 $s\le2a$，仍逐项使用该界。

先取 $l=1$。如果在一个动量下有两枚正交能态，能量都至多 $m+u/a$，作单位线性组合使 $B=0$。由[递增主方向 (9)](zero.md)，$H\phi$ 对 (6) 逐站有固定正下盖。若 $u$ 小，$\operatorname{Re}w$ 的误差至多该下盖的一半。因此 (7) 与 (5) 矛盾。相同论证也排除单一慢能态的 $|B|/g$ 过小。故存在固定 $\delta_0>0$ 使每个动量至多有一枚非常数能态在 $m+\delta_0/a$ 以下，取略小的 $\delta_0$ 可包含等号，并且
$$
                              |B|\ge c g .                          \tag{8}
$$
这也证明了该态为翻号奇。

其次，给定任意固定 $\epsilon>0$，可把 $k\ne0$ 或 $|p|\ge\epsilon/a$ 的所有能态排除到 $m+\delta_\epsilon/a$ 以上。确实对单一这类慢能态用上述 $h$。若 $k\ne0$，短周期平均相位为零。若 $|p|\ge\epsilon/a$，则在长为 $l a$ 以上的块内，平均相位绝对值至多 $C/(l\epsilon)$，整层平均则为零。固定足够大 $l$，(6) 保留固定正下盖。由 (7)、(5) 即得。

## 低动量存在性及柱膜的指数比较

令 $k=0$，取
$$
        L_{a,b}(n;p)=\frac1{a^2 q_a}
                    \sum_{y,z} e^{-ipy} G_{a,b}(n,y,z).
$$
$p$ 是允许动量，或 $b=\infty$ 时为任意实数。有限柱上它是该动量下的正谱矩，时间零总质量至多 $C$。由[平方腿稿 (3)](band.md)，
$$
                 |L_{a,b}(n;p)-L_{a,b}(n;0)|\le C a |p|.
$$
先取 $n=N a$，$N$ 足够大。$p=0$ 的下界为 $c e^{-mn}$，而 $m+\delta_0/(3a)$ 以上全部谱的贡献至多 $C e^{-mn}e^{-N\delta_0/3}$。再取足够小固定 $\epsilon>0$，所有 $|p|\le\epsilon/a$ 因而都有一枚所需能态。由 (8)，该原子的质量为 $(ab)/(a^2 q_a)\cdot |B|^2/M$，在两个固定正常数间。故有一致展开
$$
      L_{a,b}(n;p)=A_{a,b}(p)e^{-n E_{a,b}(p)}
                              \big(1+O(e^{-c n/a})\big).            \tag{9}
$$
在更大动量处用上一节的 $\delta_\epsilon$，取 $\delta\le\delta_\epsilon$ 即得结论的谱带隔离。

固定 $a$ 和 $p$，取允许动量逼近，始终保持在所定闭区间内。$L$ 按膜局部收敛及指数尾收敛。对 (9) 抽到原子和能量同时有极限，右边的量再由大时间指数及首系数唯一确定，所以得到膜上的同一式。对于有限柱允许的 $p$，它与膜在**相同** $p$ 处有
$$
          |L_{a,b}(n;p)-L_{a,\infty}(n;p)|\le C e^{-c b/a}
                                               \quad(n\le b/10).
$$
这是[平方腿稿 (5)](band.md)逐项取绝对值的证明。按[零动量稿末节](zero.md)取 $n,2n$ 为 $b$ 的足够小正比例，(9) 给 (1)，原子也有指数比较。

$u\mapsto a E_a(u/a)$ 在 $[-\epsilon,\epsilon]$ 一致 Hölder 连续。事实上时间 $n=N a$ 和 $2n$ 的 $L$ 对 $u$ 的 Lipschitz 常数至多 $C$，由指数尾。这两值的下界至少为 $c e^{-C N}$。用其对数差除以 $N$ 逼近 $a E_a(u/a)$，误差至多 $C e^{-cN}$。在两点距离 $h$ 时取 $N$ 为 $\log(1/h)$ 的小固定倍即得。

## 交换两个长周期

记 $r=n/a$，取 $b$ 为 $a e^{\theta r}$ 附近的偶整数，$\theta>0$ 足够小。以 $H_{a,b}(s)=\log\operatorname{Tr}T_{a,b}^s$ 表热迹对数。由[平方腿比较 (1)、(2)](band.md)和非负的块磁腿，
$$
         H_{a,b}(s)\le C(b/a)e^{-m s}\quad(s\ge C_*a).
$$
确实先取偶数 $s$，块腿的平方和至多 $M$ 乘最大行和的平方，行和由 (1) 上盖。奇数用前一偶数。选 $\theta$ 小到 $H_{a,b}(n/2)$ 指数小。能量至少 $m+\delta'/a$ 的态对热迹贡献至多
$$
      e^{-(m+\delta'/a)n/2}
               (\operatorname{Tr}T_{a,b}^{n/2}-1)
                                      \le C(b/a)e^{-n(m+\delta'/(2a))},
$$
其中 $\delta'=\min(\delta,\delta_0)$。因此用 (1) 和 $m\ge\kappa_a$，
$$
          \frac{H_{a,b}(n)}b
           =\frac1b\sum_{p\in(2\pi/b)\mathbb Z,\ |p|\le\epsilon/a}
                         e^{-n E_a(p)}
                                 + O(a^{-1}e^{-n(\kappa_a+c/a)}).
$$
从热迹减一换成对数的误差至多 $C(b/a)^2 e^{-2mn}/b$，也有此阶。由 $a E_a$ 对 $ap$ 的统一 Hölder 界，和式改为 (2) 的积分误差至多 $C a^{-1}e^{-n\kappa_a}(1+r)(a/b)^\zeta$，$\zeta>0$ 固定。

最后按三周期配分的两种传递次序，
$$
      F(a,n)-n g(a)=\frac{H_{a,b}(n)}{b}
              +\frac{n}{b}\big(F(a,b)-b g(a)\big)
              -\frac{H_{a,n}(b)}b .
$$
后两项按[真空压差 (10)](band.md)和热迹上盖均为所需的更小阶。于是 (2) 成立。

## 旋转不变磁切线上的色散

沿给定磁切线以 $a$ 定标。$\mathfrak m,f,p_0$ 的存在见[平方腿稿末段](band.md)。以 $q_a$ 为二点单位，$G_a$ 在离开重合点后有唯一的局部连续极限 $G_*$，并在两个非紧方向上旋转不变。具体先放在另外两周期均为 $La$ 的环面中，使用[周期图表定理](../entropy/chart.md)和[旋转后的图表](flat.md)。在离开对角处，局部内点相对 Hölder 界和分离点的 $O(q_a)$ 上界将场矩识别提升到点核识别。两长周期改为开方向时，取半宽 $La/3$ 的截断壁，按[膜柱比较 (5)](band.md)在膜侧估算截断壁任意图样的影响，转回环面时给定该壁内核相同。故 $L\to\infty$ 时误差在每个固定紧部分离区一致消失。为比较任一旋转，可将两个长周期组成的方形一同旋转，短周期保持不动，或在两份越来越大的图表中比较同一内区条件核。若使用参考窗定标，到 $q_a$ 定标的比值由全格极限在单位轴向的正二点确定。

令 $B(t,y)=\int_0^1G_*(t,y,z)\,dz$。这是平面上的可积径向核，近处用全格局部可积上界，远处用膜的指数尾。对固定 $t>0$，$L_{a,\infty}(\lfloor at\rfloor;u/a)$ 趋于 $\widehat B_t(u)=\int_{\mathbb R}e^{-iuy} B(t,y)\,dy$。取 $u=0$，(9) 及正谱矩给有限正测度 $\nu$ 使
$$
    \widehat B_t(0)=\int_{\mathfrak m}^\infty e^{-t E}\nu(dE),
               \qquad \nu(\{\mathfrak m\})\ge c .
$$
确实可对缩放能量的质量在 $[0,\infty]$ 抽列，时间正时忽略无穷远原子。底原子和其后固定正隙由 (9) 给出。对 $t$ 再作 Fourier 变换，径向性使联合变换为 $\int 2E/(E^2+u^2+\omega^2)\,\nu(dE)$。逆变换回 $t$ 得
$$
      \widehat B_t(u)=\int_{\mathfrak m}^\infty
               \frac{E}{\sqrt{E^2+u^2}}
                             e^{-t\sqrt{E^2+u^2}}\nu(dE).
$$
因此按 (9) 读出慢指数，
$$
               \lim_a a E_a(u/a)=\sqrt{\mathfrak m^2+u^2}
                                         \qquad(|u|\le\epsilon).
$$
先取任一能量、原子同时收敛的进一步子列，在每个固定 $t$ 比较上述两式，最后令 $t\to\infty$。一致 Hölder 界还给闭区间上一致收敛。将 (2) 乘 $a$，固定 $s=n/a$ 的极限，再将 $u$ 的积分延拓到全实轴。所加尾部至多 $C e^{-s(\mathfrak m+c)}$，用 $\mathfrak m$ 的统一上下盖。换元 $u=\mathfrak m\sinh v$ 即证 (3)。
