# 分开两个法向频率后的混合余项

Lacia。题定三维最近邻临界零场无限自由态，一条实际切线。采用[两点波与两个位移 (1)–(4)](../marginal/axis.md)、[双楔代表 (4)–(8)](../shellflux/twin.md)、[移过的双磁软输出 (1)](displaced.md)、08 [两次分部 (2)–(4)][part]、[法向壳 (1)][shell]和所列候选前提。按 06 [逐切线壳的读法 (2)][jet]使用各纤维一致的上盖。以下只对指定的测试作弱估计。

## 结论

记 $a_y,a_z$ 为只移动横窗 $I<J$ 各自磁点的非负法向荷，强对易且 $a_y+a_z=a$。$b$ 为另一条零轴的动量，$H_f=bG_f$ 为该轴的光面位移荷。两点波 $\Psi_\eta$ 取 $\eta\in C_c^\infty(I\times J)$，去真空。$\xi$ 取 [双楔稿 (1)](../shellflux/twin.md) 的右楔或左楔测试，即 Poincaré 光滑有界紧局域算子作用真空，绕原点纵向推进 Gaussian 卷积。可先翻号偶化、中心化，允许核乘固定指数和多项式并作有限复线性组合。令 $f\in C_c^\infty(\mathbb R)$。有某个 $\gamma>0$ 使
$$
  \boxed{\quad
   \left|\left\langle H_f\xi,
          (1-e^{-\epsilon a_y})(1-e^{-\epsilon a_z})\Psi_\eta
                                           \right\rangle\right|
                 \le C_{\xi,f,\eta}\epsilon^{1+\gamma},
                             \qquad 0<\epsilon\le1 .
       \quad}                                                       \tag{1}
$$
允许在 $H_f$ 槽再作用固定次的 Poincaré 导数于 $\xi$，因其仍为同类有限和。也可以把 $bG_f$ 换成 $b$ 或 $bY$，后两者在 $\xi$ 上有任意阶能量图。这里不允许直接乘任意锐横质心窗。

## 两频率壳

令 $E=1+a+b$，取 $2\beta-1<s<1/2$。$\Psi_\eta$ 在 $\mathcal E_{-s}$。在 $a_y,a_z$ 分别取光滑二幂壳，最底片含零。记较高尺度 $N$、较低尺度 $U$，$1\le U\le N$。每个乘子在自己的尺度有共同光滑上盖。以 $\Psi_{U,N}$ 记两份乘子作用后的波，不指定哪一腿频率更高。在非底片，支在固定倍率紧环。下面证明
$$
 \boxed{\quad
       |\langle H_f\xi,\Psi_{U,N}\rangle|
                        \le C U^{-1}N^{-\gamma_0}
                   \quad\text{某个 }\gamma_0>0 .
       \quad}                                                       \tag{2}
$$
这些乘子可用实位移的 Schwartz 平均实现。波在 $\mathcal E_{-s}$ 中一致有界，因位移群保持此图且费用至多多项式，见共同纵坐标稿 (3) 前。$N$ 大时 $a\asymp N$。由法向壳 (1) 对 $b^l\xi$ 的版本，左边至多 $C N^{-5/6+s}$。故 $U\le N^{1/4}$ 已够。实际这一段只需略高于 $3/4$ 的壳指数。

以下 $N^{1/4}\le U\le N$，$N$ 充分大。记 $\delta=N^{-1}$。在联合谱上可以再乘一枚 $a/N$ 的光滑紧环窗，仍表示为两点法向坐标 $t_1,t_2$ 的平移平均，其密度在各自的频率单位中一致 Schwartz。取实、偶、紧支的 Gevrey 窗 $\rho$，阶在一与二之间，令 $\lambda=\rho''$。支撑取在 $(-1,1)$ 中充分小，$\widehat\lambda$ 在所需固定环上离零。以 $\widetilde\Psi$ 表另乘 $1/\widehat\lambda(\delta a)$ 的波。令
$$
        F_\delta=\int\lambda_\delta(w)e^{iwa}H_f e^{-iwa}\,dw ,
        \qquad \lambda_\delta(w)=\delta^{-1}\lambda(w/\delta).
$$
则
$$
     \langle H_f\xi,\Psi_{U,N}\rangle
         =\langle F_\delta \xi,\widetilde\Psi\rangle+
                                       O(N^{-1-(1/2-s)}).           \tag{3}
$$
事实上 $e^{-iwa}\xi-\xi=O(|w|)$ 于任意固定能量图，$H_f$ 后在 $\mathcal E_{1/2}$ 仍如此。配对时用 $a\asymp N$。改为双楔稿 (5) 中顶点移动 $O(\delta)$、推进截尾的测试 $x_{0,\delta}$，同一误差足够。

## 把纵窗缩到较低法向频率

这一节只在 $T_{yy}$ 项缩窗。对 $T_{vv}$ 直接缩窗，尾波的 $b$ 因子会多付一次 $N/U$。

先按双楔稿 (5) 用 $\zeta(v/N)$ 截出紧流，$\zeta$ 在 $[-1,1]$ 取一，支在 $[-2,2]$。相差的是两份楔代表作用在 $T_{vv}$ 的两侧真空尾，另有任意次小的 $\mathcal E_s$ 误差。保留紧流原来的 $x_{0,\delta}$。两次守恒分部，如 08 稿 (2)，给出
$$
 \delta^2\int\left(
       \rho_\delta\zeta(v/N) f'' T_{yy}
        -\rho_\delta N^{-1}\zeta'(v/N) f' T_{yu}
        -\rho_\delta' N^{-1}\zeta'(v/N) f T_{uv}\right)du\,dv\,dy .
                                                                    \tag{4}
$$
这里 $\rho_\delta(u)=\delta^{-1}\rho(u/\delta)$，导数对 $u$。取小的 $\theta>0$，令
$$
                   L=U N^{-\theta}.
$$
在 (4) 首项中加减 $\zeta(v/L)$。留下的近处算子记作 $S$。其余三项分正负片，用 [02 双代表 (13a)][double] 的紧流交换。具体，支持 $v\ge L$ 的片与移动到反楔的代表交换，$v\le-L$ 的片与原楔紧截断代表交换（右楔输入时）。代表的置换误差在 $\mathcal E_s$ 中任意次快降，因为紧涂抹的固定阶导数及支撑只有多项式费用。于是除 $Sx_{0,\delta}$ 外，只需估计有限个
$$
                    C_\delta w,\qquad
      w\text{ 是上述远片或原始 }T_{vv}\text{ 尾的真空波}.
$$
$C_\delta$ 为原侧或反侧的有界代表，保持任意固定平移图。无需在 $S$ 和 $x_{0,\delta}$ 之间交换。

### 远片代价

这些真空波满足
$$
    \|w\|\le C N^{-1}(N/L)^{1/4}.                                   \tag{5}
$$
在任意固定能量图上，$a>N^{1+\theta}$ 或 $b>N^\theta/L$ 的部分有关于 $N$ 的任意次快降。原始 $T_{vv}$ 尾及支在 $|v|\asymp N$ 的两个边项，已有双楔稿 (4) 和两次分部稿 (3) 前后的 $O(N^{-1})$ 及相应图尾，注意恢复该稿的 $N^{-3/4}$ 因子。对剩下的 $T_{yy}$ 波，把 $L\le |v|\le 2N$ 分成 $|v|\asymp l$ 的二幂片。真空偏振的绝对值至多 $C ab$，故振幅至多
$$
         C_n N^{-2}l\,a b(1+a/N)^{-n}(1+lb)^{-n}
                                                  |\widehat{f''}(k)| .
$$
用 $db\,dk/b$ 与各偏振质量的累积上盖 $\rho_j([0,M])\le CM$，先保留任意大幂的两份快降。对质量的有效长度至多 $C\sqrt{Nb}$。对 $k$ 用二次范数，$b$ 积分换成 $lb$，得到每片普通范数至多 $C N^{-1}(N/l)^{1/4}$。几何求和给 (5)，同算带能量权的尾。这里 $T_{yy}$ 两片均未在 $v=0$ 处切阶跃。

### 移过两个磁点

取 $\theta$ 充分小，使
$$
       U'=U N^{-2\theta}\ge N^{1/8},\qquad
       D=N^{1+\theta}/U'\le N^2 .
$$
对 $\widetilde\Psi$ 的实位移平均，只留 $|t_1|+|t_2|\le N^{\theta/2}/U$，在 $\mathcal E_{-s}$ 中丢掉的误差任意次快降。由[真实位移 (1)](../shellflux/shift.md)，每项正是这两个法向位置、共同 $v=0$ 的中心化两点波。对 $C_\delta$ 及其伴随，截取推进参数 $|\ell|\le c_1\log N$，其中 $c_1>0$ 小于 $1/8$。Gaussian 截尾在所需的能量图上任意快降。每一保留的紧代表均与这两点严格类空，因为原始的两个楔余量在推进后至少为 $c_2N^{-c_1}$，而移动顶点及移动磁点的费用远小于此。各紧代表关于 Poincaré 作用的固定半范数与支撑费用至多 $C e^{C|\ell|}$。每项均中心化并翻号偶，因原测试可以如此取，模反射、顶点平移及虚移的 Gaussian 系数保留这两条性质。

因此 $C_\delta^*$ 可以穿到两个磁点右边。用移过的双磁软输出 (1)，再对推进参数按 Gaussian 积分，得
$$
    \left\|\mathbf1_{\{a\le N^{1+\theta},\ 0<b\le N^\theta/L\}}
                          C_\delta^*\widetilde\Psi\right\|
                      \le C D^\beta (U')^{-\nu}+O_n(N^{-n}).         \tag{6}
$$
这里 $\nu$ 取该稿 $c=1/8,C_0=2$ 的值，先定再取 $\theta$。在任意次小量上取谱窗时只需为负阶图支付固定幂。各尾波无真空，且采用非真空零壳排除。结合 (5)、(6)，远片的总费用至多
$$
     C N^{-1}(N/U)^{1/4+\beta} U^{-\nu} N^{C_3\theta}
                                                 +O_n(N^{-n}).
$$
$C_3$ 是不依赖 $\theta$ 的固定数。因 $1/4+\beta<1$ 且 $U\ge N^{1/4}$，取小 $\theta$ 即有 (2)。

## 近片的频率符号

把 $f$ 固定分成两份，每份支撑远离至少一枚横窗。设远离 $I$，则在所取的两法向位置上，左磁点与 $S$ 严格类空，因
$$
          2(|t_1|+\delta)\cdot 2L
                      \le C N^{-\theta/2}.
$$
在 $\langle Sx_{0,\delta},\widetilde\Psi\rangle$ 中将这一点移到最左，先对有时空磨光的磁点使用局域性。此时左磁点的法向转移仍严格为正，且至少 $c_3 U$，因为**两个**法向滤波均为正频紧环。这样一来，左槽的 $a$ 至少为 $c_3 U$，而 $x_{0,\delta}$ 有共同的任意阶能量上盖，故为任意次小量。

给出取极限细节。取各磁点的 $u,v$ 方向另有宽 $N^{-B}$ 的实光滑紧支近似单位，$B$ 可按所需误差增大。先将实位移平均作上述截取。在留存域，两磁点在固定的类空紧集，故其乘积配 $Sx_{0,\delta}$ 时去磨光误差至多 $C N^{-B+C_4}$，其中 $C_4$ 固定。确实其一阶导数在紧能带的多项式界由双磁输出稿首节给出，$Sx_{0,\delta}$ 在任意指定能量图有固定的多项式费用。换序后恢复**全部**实位移平均，仍为任意次小量误差，因两枚另作磨光的磁窗和紧流的平移图只付依赖 $B$ 的有限幂。此时用实位移平均的精确谱支撑，按逐槽谱或时空分布的 Fourier 支撑，最左磁点之前的 $a$ 必非负，故可先在 $x_{0,\delta}$ 上投 $a\ge c_3 U$。各磨光窗同前只付多项式，用 $x_{0,\delta}$ 的高能尾即可。所扣真空乘子在 $v=0$ 时不随 $t_1,t_2$ 改变，整个平均中为零。换另一支撑时先在截取区交换两个磁点。由此完成 (2)。

## 合并

在两个二幂片上补上两份热差。除去
$\min(1,N\epsilon)\min(1,U\epsilon)$ 后，乘子仍有一致的光滑上盖，底片同样如此。由 (2) 各项的上界可用
$C\epsilon N^{-\gamma_0}\min(1,N\epsilon)$。按 $U\le N$ 再按 $N$ 求和得到 (1)。$b$ 或 $bY$ 的版本只需任意阶能量上盖。故按弱配对，先前[一次端点消去末节](../marginal/one.md#插入负转移)指出的共同法向混合余项在本页测试上可以消去。

[part]: ../../20261211-ising-c4-08-even-spectrum/pencil/modulation.md
[shell]: ../../20261211-ising-c4-08-even-spectrum/pencil/shell.md
[jet]: ../../20261211-c4-06-exterior-response/jet/shell.md
[double]: ../../20261211-ising-c4-02-entropy/audit/disjoint.md
