# 一枚事件的端点费用达到同一量级

沿用[单轴试验 (1)–(3)](coin-clock.md)的候选输入。记
$$
           N=m b(R)^2,\qquad s=t/\sqrt N .
$$
$N$ 是正实数。下文只逼近最终一枚事件的**无条件**概率。给定每个固定 $T>0$，有保参考律程序，所有门均与 $s$ 无关，只用第一轴的真实时间变化 $e^s,e^{-s}$，使
$$
 \boxed{\qquad
           D_{\rm init}\le C N,\qquad
            \sup_{|t|\le T}|\widehat q_R(t/\sqrt N)-
                                  q_R(t/\sqrt N)|\longrightarrow0 .
       \qquad}                                                       \tag{1}
$$
程序可预用固定零时律、$l$ 及校准读数 $P$。没有输入待测的速度、$d_f$ 或变速概率。若 $d_f\ne0$，(1) 结合[必要费用 (3)](coin-clock.md)给 $D_{\rm init}\asymp N$ 的最优阶。故仅按保参考律初始熵计费，不能因输出仅为一枚符号便把上盖降到 $o(N)$。更严格的逐路径实现问题未在本页处理。

## 只需要估计两个偶均值

为避免与同形版本混用，在这里记
$$
       M(s)=E P(\widetilde T_s U),\qquad
       \overline P_R^+(s)=\int w(u)P(\widetilde T_s X)(Ru)\,du
$$
及 $\overline P_R^-(s)$ 为另一层的同式，时间倍率 $e^{-s}$。在初始记忆中独立抽取
$$
         B\ \overset{\rm law}=
           \kappa l\,\frac{U_2(R\,\cdot)(w)-U_1(R\,\cdot)(w)}{b(R)} ,
$$
$U_i$ 是按零时律另抽的两份样本。只要此**一维**固定先验，作为独立随机数亦放在参考律中。$E B^2=2\kappa^2 l^2$，还有统一四阶矩。

由[单轴试验 (2)](coin-clock.md)的同一论证，若 $R\to\infty$ 并取 $t\to t_*\in[-T,T]$，则
$$
        q_R(s)
          =E\left[\frac1{\sqrt3}
                   \exp\left(-\frac{B^2 t_*^2 d_f^2}3\right)\right]+o(1).
                                                                    \tag{2}
$$
$B$ 的律仍可依赖 $R$。确实按每个收敛子列取 $W$，位移只多乘 $t_*$，再用紧性。另有
$$
     \|\overline P_R^\pm(s)-M(\pm s)\|_2\le C b(R)^2 .
                                                                    \tag{3}
$$
对两个中心化偶量各给出半径可比于间距的小盒，条件预测由 t16v [偶混合 (4)](../../20261211-tangent-uniqueness/fk/even.md)至多 $C b(r)^2$，远对相乘给 $C b(r)^4$，近对直接有界。在归一距离上按 $(r/R)^{-4\beta}$ 积分，$4\beta<3$。小的单轴改动只改变常数。故
$$
             \sqrt N\,b(R)^2=\sqrt m\, b(R)^3\to0
$$
由 $6\alpha>3$ 和 $m=o(R^3)$。这样 (3) 的随机误差即使按 $\sqrt N$ 放大也消失。

## 有偏圆环

给定 $B$，每层各用
$$
                n=\lceil 4N(1+B^2)\rceil
$$
枚圆环，所有位置与谐波选择独立。每一枚用来无偏估计一个 $P$。具体地，[校准读数 (1)](coin-clock.md)是有限余弦和，按其写法各项系数的绝对值之和为一，允许相同项保留各自系数。按绝对值取一项，符号记为 $\sigma$，窗为 $f_j$。另取 $u\sim w(u)\,du$。圆环初始相位 $y$ 对 Haar 概率的密度为 $1+\cos y$。沿物理层逐步把所选位置和窗的线性体积分加到该相位，终值记为 $y'$。每次加法给定当前层及所选窗位置后均保 Haar。终端按
$$
              \Pr\{J=2\mid y',\sigma\}=(1+\sigma\cos y')/2,
                        \qquad J\in\{-2,2\}
$$
输出。因 $E_y\cos(y+h)=\cos h/2$，给定物理场和 $B$ 时，每层各自得到 $n$ 个条件独立同分布的数，条件均值恰为 $\overline P_R^\pm(s)$。两层的估计记为 $\widehat M_\pm$。

参考律先照常抽 $B$、位置和谐波，再令各圆环独立 Haar，给定 $B$ 后其数目在初态已确定。实际初态只改圆环密度，故
$$
               D_{\rm init}=2 E n\int(1+\cos y)\log(1+\cos y)
                                                    \frac{dy}{2\pi}
                              \le C N .
$$
可以先在 $|B|>R$ 时直接用固定输出，不分配任何圆环，代价只会更小，输出误差趋零。固定 $R$ 时所有窗均为紧支，取公共时间段，用 t179 [反自伴势与圆环记忆](../../20261211-scale-information/band/memory.md#圆环与一般保体积记忆)的实轴逼近。亦可直接以时间 Riemann 和逼近各积分。固定 $R$ 时由面迹均方连续性与有界倍率的一致性，这些有限加法程序能将整个紧 $t$ 区间的概率误差做至任意小。位置及零时先验作为独立随机数，无需转移中再读取以前的物理层。

## 末端去除随机化偏差

置
$$
       J_*=\frac{B\sqrt N}2(\widehat M_+-\widehat M_-),\qquad
       v(B)=\frac{B^2(4-M(0)^2)}{8(1+B^2)}\le\tfrac12 .
$$
令最终事件的条件概率为
$$
                 \frac{\exp[-J_*^2/(3-2v(B))]}{\sqrt{3-2v(B)}} .
                                                                    \tag{4}
$$
其值在 $[0,1]$。给定 $B$ 和两份场，$J_*$ 的条件均值为 $B\sqrt N(\overline P_R^+-\overline P_R^-)/2$，由 (3) 及 $M'(0)=d_f$，与 $B t_* d_f$ 的差趋零于概率。条件方差为
$$
       \frac{B^2 N}{4 n}
                   (8-(\overline P_R^+)^2-(\overline P_R^-)^2)
                         =v(B)+o_{\Pr}(1).
$$
每个中心化被加项至多 $C |B|\sqrt N/n\le C/\sqrt N$，条件方差和有界。按任意 $B$ 的弱收敛子列，条件特征函数二阶展开即得与 $B$ 的联合极限，余噪为独立标准正态乘 $\sqrt{v(B)}$。此式也在 $B=0$ 处连续。对标准正态 $\mathcal N$，
$$
      E\frac{\exp[-(x+\sqrt v\,\mathcal N)^2/(3-2v)]}{\sqrt{3-2v}}
                         =\frac{e^{-x^2/3}}{\sqrt3}.
$$
据此对 (4) 取均值得 (2) 的同一极限。因适用于任意 $t\to t_*$ 的子列，证明 (1)。这个读法在初始只付每枚圆环固定的偏置费用，没有给定精确初相位。
