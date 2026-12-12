# 任意远楔实向量与全部远面记录

本端 ising-07，Lacia。采用本端[软原子消去 (3)](../pole/soft.md)、[局部型核第一项](../review-heat/patch.md)，t16x [楔的模半圈](../../20261211-ising-kac-fold/modular/wedge.md)，t16v [标记传播 (2)](../../20261211-tangent-uniqueness/harnack/rotation/propagation.md)、[位置恢复 (2)](../../20261211-tangent-uniqueness/shell/ground/tail.md)，以及[远角壳 (2)](sector.md)的上游候选输入。固定一枚实际切线，记 $A$ 为物理正能量，$P_t=e^{-tA}$，$U_s=e^{isK}$ 为纵推进，$K$ 仅在第一节指推进，$D$ 为真面梯度。采用 $E=1+A$。

## 一枚远楔

设 $\|v_j\|\le C$，且
$$
     \lim_{\delta\downarrow0}\limsup_j
                  \|\mathbf1_{\{A\le\delta\}}v_j\|=0,\qquad
     \lim_{\sigma\downarrow0}\limsup_j
          \sup_{|s|\le\sigma}\|(U_s-1)v_j\|=0 .
$$
以 $V(W)$ 表自伴楔算子的真空像的实闭包，$W_+=\{x>|t|\}$。则
$$
   \boxed{\qquad
      \lim_{L\to\infty}\limsup_j
       \sup_{\substack{w\in V(W_++L e_x)\\ \|w\|\le1}}
                           |\langle w,v_j\rangle|=0 .
       \qquad}                                                      \tag{1}
$$
负楔亦然。这里没有假设准备 $w$ 的算子范数有界，也没有要求 $w$ 自身在固定能带。

具体而言，任意 $w_0\in V(W_+)$ 有
$$
       e^{-\pi K/2}\tau_{L e_x}w_0
                       =e^{-L A} e^{-\pi K/2} w_0,
            \qquad \|e^{-\pi K/2}w_0\|\le\|w_0\| .
$$
第二项由模半圈的两边界插值。对首项，在 $z=s+i\theta$ 的闭上条带中，将实推进后的位移 $L(\sinh z,\cosh z,0)$ 作用于 $U_z w_0$。虚部 $L\sin\theta(\cosh s,\sinh s,0)$ 在前向锥，故平移给收缩，内部全纯，底边就是 $U_s\tau_{Le_x}w_0$。模半圈和边值唯一给所求中线式。

以实归一 Gaussian $p_\sigma$ 固定宽度作 $v_{j,\sigma}=\int p_\sigma(s)U_s v_j\,ds$。则 $e^{\pi K/2}v_{j,\sigma}$ 是将该核作固定纯虚位移后的同类积分，核的一次范数只依赖 $\sigma$。每个固定 $s$ 有
$\|\mathbf1_{\{A\le\delta\}} U_s v_j\|\le\|\mathbf1_{\{A\le e^{|s|}\delta\}}v_j\|$。所以先将积分按大 $|s|$ 截尾，即得
$$
        \lim_{L\to\infty}\limsup_j
               \|e^{-L A}e^{\pi K/2} v_{j,\sigma}\|=0 .
$$
将 $w=\tau_{Le_x}w_0$ 代入配对，在两槽分别加负、正半圈，便得 (1) 的磨光版本。再用共同推进连续模撤去磨光。

取 $v_R=C Z_R-\langle\Omega,C Z_R\rangle\Omega$，当 $Z_R$ 为[软原子稿](../pole/soft.md)的时空测试列且有该稿末节的统一 Lorentz 连续模、$C$ 为固定群光滑紧局域元时，两项前提均满足。若第一项沿某序列不成立，可取违反子列和自由超滤，在该次序的平移连续空间得到非真空零能投影，与该稿 (3) 矛盾。特别 (1) 直接控制任意一份远半平面记录在 $v_R$ 上的条件二次投影，因实乘法截断即可进入相应楔，复数拆两份。

## 外面任意二次记录的梯度

在真面上取 $\mathcal O_L$ 为 $|y|>L$ 的全部记录。本节 $y$ 表二维标记位置，$K$ 改指自伴标记生成元，$S_t=e^{-tK}$。有
$$
    \boxed{\qquad
      \|\mathbf1_{\{|y|\le H\}}D P_t F\|
                       \le C_{H,t} L^{-1}\|F\| ,
       \qquad F\in L^2(\mathcal O_L),\quad L\ge2,\quad H,t>0 .
     \qquad}                                                        \tag{2}
$$
不要求 $F$ 有上确界或型能量。常数对紧正 $t$ 段一致。

先在 $L^2(\mathcal O_L)$ 中取梯度支撑在 $|y|>L$ 的有界型域向量。由[局部型核](../review-heat/patch.md)，这族二次稠密。确实外部开集用有理矩形穷尽，片乘法以有界局部型域向量平方逼近并作有界截断，有限积保留梯度支撑。设 $b$ 是标记空间单位向量，支在 $|y|\le H$。令 $w=(1+|y|^2)^{1/2}$，$\chi_L(y)$ 为在 $|y|\ge L$ 取一、在 $|y|\le L/2$ 取零的固定形状截断。有
$$
     \langle b,D P_t F\rangle
           =\langle\chi_L S_t b, D F\rangle
           =\langle D^*(\chi_L S_t b),F\rangle .
$$
按标记传播 (2) 的点位置一次幂，$\|w S_t b\|+\|w K S_t b\|\le C_{H,t}$。取 $\mathfrak h(u)=\|\sqrt K u\|^2$。对 $v=S_t b$，由实乘子在联合型中的乘积展开，
$$
    \mathfrak h(\chi_L v)
      =\Re\langle \chi_L v,\chi_L K v\rangle
           + E_\pi\iint k(y,z)(\chi_L(y)-\chi_L(z))^2
                        \Re(\overline{v_y}v_z) M(dy) M(dz) .
$$
为估第二项，使用[位置恢复 (2)](../../20261211-tangent-uniqueness/shell/ground/tail.md#正时间恢复位置矩)中一次位置权的跳项估计，具体如下。


以 $w_N=(1+\min(|y|,N)^2)^{1/2}$ 作截断。按[二次位置稿 (3) 后](../../20261211-tangent-uniqueness/harnack/rotation/radial.md#由整排交线改成单个中心)，跳项以 $w_N v$ 计时的乘子为
$(w_N(y)-w_N(z))^2/(w_N(y)w_N(z))$，故可吸收到半份 $\mathfrak h(w_N v)$ 及 $C\|w_N v\|^2$。于是
$$
     \mathfrak h(w_N v)
          \le 2\|w v\|\,\|w K v\|+C\|wv\|^2\le C_{H,t}.
$$
这里用的是该稿证明中适用于任意标记向量的乘积展开，不要求 $v$ 是梯度。令 $N\to\infty$ 以闭型下半连续得同一上盖。现在 $\psi_L=\chi_L/w$ 有上确界 $C/L$ 和 Lipschitz 常数 $C/L^2$，故由[交线乘法 (3)](../../20261211-tangent-uniqueness/harnack/rotation/axis.md#对全部标记向量的乘法)即得 $\mathfrak h(\psi_L wv)\le C_{H,t} L^{-2}$。最后 $\|D^*a\|\le\sqrt{\mathfrak h(a)}$，故得 (2)，按稠密性延拓。

## 固定局部操作后的全远端

设 $Z_R$ 既满足软原子稿 (3) 又有共同的一切固定阶能量图上盖，另设
$$
      \lim_{L\to\infty}\limsup_R
                  \|\mathbf1_{|y|>L} D Z_R\|=0 .                    \tag{3}
$$
例如以[远角壳 (2)](sector.md)并加真实空间有限角频率条件即可。对任意固定有界紧局域平移光滑元 $C$，记 $v_R=C Z_R-\langle\Omega,CZ_R\rangle\Omega$。则
$$
        \boxed{\qquad
       \lim_{L\to\infty}\limsup_R
                 \|E_\pi[v_R\mid\mathcal O_L]\|=0 .
              \qquad}                                               \tag{4}
$$
相比 (1)，这里的二次测试可共同使用全部远端面记录，不要求落在一侧楔。

先说明 $v_R$ 保持 (3)。选 $0\le f_L\le1$ 在 $|y|\ge L$ 为一、$|y|\le L/2$ 为零，由固定形状窗缩放得到。写 $T_L=A-T_{00}(1-f_L,0)$，由[条带稿 (2)](strip.md#型界与真空图)与 $L_1=A$，
$$
        \|E^{-1/2}(T_L-L_{f_L})E^{-1/2}\|\le C L^{-1/2}.
$$
$T_L$ 与 $C$ 在能量光滑槽上按型交换。可先用大圆盘半径 $N$ 处的同型截断代替 $A$，两截断相减的应力支撑严格类空于 $C$，按实时间从属和平移光滑性撤时间磨光。令 $N\to\infty$，两槽梯度按支配收敛，势花费 $O(N^{-1/2})$。因而
$$
 \begin{aligned}
  \|\sqrt{f_L}D v_R\|^2
      &=\langle Z_R,T_L C^* C Z_R\rangle+O(L^{-1/2})\\
      &\le \|\sqrt{f_L}D Z_R\|\,\|D C^* C Z_R\|+O(L^{-1/2}) .
 \end{aligned}
$$
右端第二因子有共同界，故结论成立。若较远角锥输入另满足 $Z_R=Z_R^{(J)}+o_{E^{1/2}}(1)$，其中 $Z_R^{(J)}$ 只有固定的 $2J+1$ 份空间角频率，则 (3) 的验证只需选非负角窗 $g_0$ 正于一个开弧，支于远角区。对任意径向远环 $a$，函数
$$
    t\longmapsto\langle U_{\rm rot}(t)Z_R^{(J)},
           L_{a g_0} U_{\rm rot}(t)Z_R^{(J)}\rangle
$$
为非负有限阶三角多项式。更直接地，在 $L_{a}$ 的位置测度中取角边际，其 Fourier 系数在 $|n|>2J$ 消失，由旋转协变性即可；故它有次数至多 $2J$ 的非负三角多项式密度。该密度的总积分由对 $g_0$ 的积分乘固定常数上盖，这是有限维非负单位积分集的紧性和非零多项式在开弧不能恒零。对全部远环先合并再作角比较，最后恢复 $o_{E^{1/2}}(1)$ 项。这里 $U_{\rm rot}$ 表真实空间转动。

最后对任意 $F\in L^2(\mathcal O_L)$，$\|F\|\le1$，有
$$
       \langle v_R,F\rangle
          =\langle P_T v_R,F\rangle
                 +\int_0^T\langle D v_R,D P_t F\rangle\,dt .
$$
一切 $T>0$ 固定时，积分在 $0<t<\delta$ 由 $C t^{-1/2}$ 控制，可一致做小。在 $[\delta,T]$ 将标记位置分成 $|y|\le H$ 与其余，内段用 (2)、外段用 $v_R$ 的 (3)。故先在 $R$ 取上极限、再让 $L,H$ 依次增大及 $\delta\downarrow0$，整份积分可去。由软原子稿 (3)，$\lim_{T\to\infty}\limsup_R\|P_Tv_R\|=0$，得到 (4)。

**边界**　(4) 中的 $C$ 固定。未对与 $L$ 同步增长的内片或其全部算子单位球取上确界。[稀疏环](../../20261211-tangent-uniqueness/shell/ground/infrared.md)的相位串表明，只用普通能量尾和固定局部操作后的软原子消去仍不足以推出强收敛。这里的远楔零式还使用推进连续模。
